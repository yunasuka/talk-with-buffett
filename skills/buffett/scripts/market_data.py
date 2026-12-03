"""行情、财务、公告数据（只用 Python 标准库，无需 API Key）。

股票代码写法：
  A 股  600519 / 002594 / 300750（也可写 sh600519、sz002594、bj830799）
  港股  00700 / hk00700
  美股  AAPL / usAAPL

命令：
  python market_data.py quote 600519 00700 AAPL      实时行情（腾讯行情）
  python market_data.py fin 600519 [--years 10]      历年财务（A 股：东方财富；美股：SEC XBRL）
  python market_data.py filings 600519 [--all]       定期报告 / 公告列表（A 股：巨潮资讯；美股：SEC EDGAR）
  python market_data.py read <网址> [--grep 关键词] [--page N]
                                                    读公告 / 年报正文，--grep 只看包含关键词的段落

港股的财务和公告暂不支持，用联网搜索（港交所披露易 hkexnews.hk）。
"""

import argparse
import gzip
import html
import io
import json
import logging
import os
import re
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

UA_BROWSER = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
# SEC 要求 User-Agent 带联系邮箱，可用环境变量 SEC_USER_AGENT 换成你自己的（格式：名字 邮箱）
UA_SEC = os.environ.get("SEC_USER_AGENT", "talk-with-buffett research@example.com")


# ---------- 通用 ----------

# 国内行情 / 公告接口直连更稳，不走系统代理；SEC 等境外站点照常用代理
DIRECT_HOSTS = ("eastmoney.com", "gtimg.cn", "cninfo.com.cn")
_direct = urllib.request.build_opener(urllib.request.ProxyHandler({}))
_default = urllib.request.build_opener()


def get(url, ua=UA_BROWSER, encoding="utf-8", referer=None):
    headers = {"User-Agent": ua, "Accept-Encoding": "gzip"}
    if referer:
        headers["Referer"] = referer
    host = urllib.parse.urlparse(url).hostname or ""
    opener = _direct if host.endswith(DIRECT_HOSTS) else _default
    for attempt in range(3):
        try:
            with opener.open(urllib.request.Request(url, headers=headers), timeout=30) as resp:
                raw = resp.read()
                if resp.headers.get("Content-Encoding") == "gzip":
                    raw = gzip.decompress(raw)
            return raw.decode(encoding, errors="replace")
        except urllib.error.HTTPError:
            raise
        except (urllib.error.URLError, ConnectionError, TimeoutError):
            if attempt == 2:
                raise
            time.sleep(1.5 * (attempt + 1))


def get_json(url, **kw):
    return json.loads(get(url, **kw))


def parse_code(code):
    """返回 (市场, 代码)：市场为 sh / sz / bj / hk / us。"""
    c = code.strip()
    low = c.lower()
    for prefix in ("sh", "sz", "bj", "hk", "us"):
        if low.startswith(prefix) and len(c) > 2 and (prefix == "us" or c[2:].isdigit()):
            return prefix, c[2:].upper() if prefix == "us" else c[2:]
    if c.isdigit() and len(c) == 6:
        if c[0] in "69":
            return "sh", c
        if c[0] in "48":
            return "bj", c
        return "sz", c
    if c.isdigit() and len(c) <= 5:
        return "hk", c.zfill(5)
    return "us", c.upper()


def yi(x, digits=2):
    """数字转成「亿」显示。"""
    if x is None:
        return "-"
    return f"{x / 1e8:,.{digits}f}"


def pct(x):
    return "-" if x is None else f"{x:.1f}%"


def print_table(headers, rows):
    widths = [max(len(str(h)), *(len(str(r[i])) for r in rows)) if rows else len(str(h)) for i, h in enumerate(headers)]
    print(" | ".join(str(h).ljust(w) for h, w in zip(headers, widths)))
    print("-|-".join("-" * w for w in widths))
    for r in rows:
        print(" | ".join(str(v).ljust(w) for v, w in zip(r, widths)))


# ---------- 行情 ----------

def cmd_quote(codes):
    symbols = []
    for code in codes:
        m, c = parse_code(code)
        symbols.append(f"{m}{c}")
    text = get("https://qt.gtimg.cn/q=" + ",".join(symbols), encoding="gbk")
    rows = []
    for line in text.strip().split(";"):
        if "=" not in line or '""' in line:
            continue
        f = line.split('="', 1)[1].rstrip('"').split("~")
        if len(f) < 46:
            continue
        cur = "USD" if line.strip().startswith("v_us") else ("HKD" if line.strip().startswith("v_hk") else "CNY")
        rows.append([f[1], f[2], f"{f[3]} {cur}", f"{f[32]}%", f[39] or "-", f[45] or "-", f[30]])
    if not rows:
        print("没查到，检查代码是否正确")
        return
    print_table(["名称", "代码", "现价", "涨跌", "市盈率", "总市值(亿)", "时间"], rows)


# ---------- A 股（财务：东方财富；公告：巨潮资讯） ----------

EM_DC = "https://datacenter.eastmoney.com/securities/api/data/v1/get"
EM_F10 = "https://emweb.securities.eastmoney.com/PC_HSF10/NewFinanceAnalysis/"


def a_secucode(m, c):
    return f"{c}.{m.upper()}"


def a_main_indicators(m, c, years):
    params = {
        "reportName": "RPT_F10_FINANCE_MAINFINADATA",
        "columns": "ALL",
        "filter": f'(SECUCODE="{a_secucode(m, c)}")(REPORT_TYPE="年报")',
        "pageNumber": 1, "pageSize": years, "sortColumns": "REPORT_DATE", "sortTypes": -1,
    }
    d = get_json(EM_DC + "?" + urllib.parse.urlencode(params))
    return (d.get("result") or {}).get("data") or []


def a_statement(m, c, kind, dates):
    """kind: zcfzb 资产负债表 / xjllb 现金流量表。不同类型公司（银行、保险、券商）companyType 不同，挨个试。"""
    for ctype in (4, 3, 2, 1):
        url = (f"{EM_F10}{kind}AjaxNew?companyType={ctype}&reportDateType=1&reportType=1"
               f"&dates={','.join(dates)}&code={m.upper()}{c}")
        try:
            d = get_json(url)
        except Exception:  # noqa: BLE001
            continue
        if d.get("data"):
            return {r["REPORT_DATE"][:10]: r for r in d["data"]}
    return {}


def a_fin(m, c, years):
    main = a_main_indicators(m, c, years)
    if not main:
        print("没查到财务数据（新股、退市或代码有误）")
        return
    name = main[0]["SECURITY_NAME_ABBR"]
    dates = [r["REPORT_DATE"][:10] for r in main]
    bal, cf = {}, {}
    for i in range(0, len(dates), 5):  # 接口一次最多 5 个报告期
        bal.update(a_statement(m, c, "zcfzb", dates[i:i + 5]))
        cf.update(a_statement(m, c, "xjllb", dates[i:i + 5]))

    def debt(b):
        keys = ("SHORT_LOAN", "LONG_LOAN", "BOND_PAYABLE", "NONCURRENT_LIAB_1YEAR", "LEASE_LIAB")
        vals = [b.get(k) for k in keys]
        return sum(v for v in vals if v) if b else None

    rows = []
    for r in main:
        d = r["REPORT_DATE"][:10]
        b, f = bal.get(d, {}), cf.get(d, {})
        ocf = f.get("NETCASH_OPERATE") or r.get("NETCASH_OPERATE_PK")
        capex = f.get("CONSTRUCT_LONG_ASSET")
        dep = sum(v for v in (f.get("FA_IR_DEPR"), f.get("IA_AMORTIZE"), f.get("LPE_AMORTIZE"), f.get("USERIGHT_ASSET_AMORTIZE")) if v) or None
        rows.append([
            r["REPORT_YEAR"], yi(r.get("TOTALOPERATEREVE")), pct(r.get("TOTALOPERATEREVETZ")),
            yi(r.get("PARENTNETPROFIT")), yi(r.get("KCFJCXSYJLR")), yi(ocf), yi(capex),
            yi(ocf - capex) if ocf is not None and capex is not None else "-", yi(dep),
            pct(r.get("ROEJQ")), pct(r.get("XSMLL")), pct(r.get("XSJLL")), pct(r.get("ZCFZL")),
            yi(b.get("MONETARYFUNDS")), yi(debt(b)), f"{r['TOTAL_SHARE'] / 1e8:,.2f}" if r.get("TOTAL_SHARE") else "-",
        ])
    print(f"{name}（{c}）年报数据，金额单位：亿元人民币；来源：东方财富 F10\n")
    print_table(["年份", "营收", "营收增速", "归母净利", "扣非净利", "经营现金流", "资本开支", "自由现金流",
                 "折旧摊销", "ROE", "毛利率", "净利率", "负债率", "货币资金", "有息负债", "总股本(亿股)"], rows)
    latest = main[0]
    print(f"\n最新年报公告日：{latest['NOTICE_DATE'][:10]}。季度数据和最新公告用 filings 命令查。")


CNINFO = "http://www.cninfo.com.cn/new/"
CNINFO_PERIODIC = "category_ndbg_szsh;category_bndbg_szsh;category_yjdbg_szsh;category_sjdbg_szsh"


def cninfo_post(path, data):
    req = urllib.request.Request(CNINFO + path, data=urllib.parse.urlencode(data).encode(),
                                 headers={"User-Agent": UA_BROWSER, "Content-Type": "application/x-www-form-urlencoded"})
    with _direct.open(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def a_filings(m, c, show_all, limit):
    """巨潮资讯（证监会指定信息披露网站）的公告列表。"""
    hits = cninfo_post("information/topSearch/query", {"keyWord": c, "maxNum": 5})
    org = next((h["orgId"] for h in hits if h["code"] == c), None)
    if not org:
        print("巨潮资讯里找不到这只股票")
        return
    d = cninfo_post("hisAnnouncement/query", {
        "stock": f"{c},{org}", "tabName": "fulltext", "pageSize": limit, "pageNum": 1,
        "column": "sse" if m == "sh" else "szse", "category": "" if show_all else CNINFO_PERIODIC, "isHLtitle": "true",
    })
    items = d.get("announcements") or []
    if not items:
        print("没有公告")
        return
    for a in items:
        day = date.fromtimestamp(a["announcementTime"] / 1000).isoformat()
        title = re.sub(r"</?em>", "", a["announcementTitle"])
        print(f"{day}  {title}\n            http://static.cninfo.com.cn/{a['adjunctUrl']}")
    print("\n读正文：python market_data.py read <网址> --grep 关键词（PDF 需要 pip install pypdf）")


def read_pdf(url):
    """下载 PDF 并提取文字，结果缓存在临时目录。"""
    cache = Path(tempfile.gettempdir()) / "talk-with-buffett" / (re.sub(r"\W+", "_", url)[-120:] + ".txt")
    if cache.exists():
        return cache.read_text(encoding="utf-8")
    try:
        import pypdf
    except ImportError:
        sys.exit("读 PDF 需要 pypdf：pip install pypdf")
    logging.getLogger("pypdf").setLevel(logging.ERROR)
    host = urllib.parse.urlparse(url).hostname or ""
    opener = _direct if host.endswith(DIRECT_HOSTS) else _default
    with opener.open(urllib.request.Request(url, headers={"User-Agent": UA_BROWSER}), timeout=180) as resp:
        reader = pypdf.PdfReader(io.BytesIO(resp.read()))
    text = "\n".join(page.extract_text() or "" for page in reader.pages)
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(text, encoding="utf-8")
    return text


# ---------- 美股（SEC EDGAR） ----------

def us_cik(ticker):
    d = get_json("https://www.sec.gov/files/company_tickers.json", ua=UA_SEC)
    for v in d.values():
        if v["ticker"].upper() == ticker.upper().replace(".", "-"):
            return v["cik_str"], v["title"]
    raise SystemExit(f"SEC 里找不到 {ticker}（只收在美国上市、向 SEC 报送的公司）")


US_TAGS = {
    "营收": ["RevenueFromContractWithCustomerExcludingAssessedTax", "Revenues", "SalesRevenueNet", "Revenue"],
    "净利润": ["NetIncomeLoss", "ProfitLossAttributableToOwnersOfParent", "ProfitLoss"],
    "经营现金流": ["NetCashProvidedByUsedInOperatingActivities", "CashFlowsFromUsedInOperatingActivities"],
    "资本开支": ["PaymentsToAcquirePropertyPlantAndEquipment", "PaymentsToAcquireProductiveAssets",
             "PurchaseOfPropertyPlantAndEquipmentClassifiedAsInvestingActivities"],
    "折旧摊销": ["DepreciationDepletionAndAmortization", "DepreciationAmortizationAndAccretionNet", "DepreciationAndAmortization",
             "Depreciation", "DepreciationAndAmortisationExpense"],
    "股权激励": ["ShareBasedCompensation", "AllocatedShareBasedCompensationExpense"],
    "回购": ["PaymentsForRepurchaseOfCommonStock", "PaymentsToAcquireOrRedeemEntitysShares"],
    "分红": ["PaymentsOfDividends", "PaymentsOfDividendsCommonStock", "DividendsPaidClassifiedAsFinancingActivities"],
    "股东权益": ["StockholdersEquity", "EquityAttributableToOwnersOfParent"],
    "稀释股数": ["WeightedAverageNumberOfDilutedSharesOutstanding", "WeightedAverageNumberOfSharesOutstandingDiluted"],
}
# 资产负债表上要相加的几项，每项内部是「按顺序取第一个有数的科目」
CASH_PARTS = [["CashAndCashEquivalentsAtCarryingValue", "CashAndCashEquivalents", "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents"],
              ["MarketableSecuritiesCurrent", "ShortTermInvestments", "AvailableForSaleSecuritiesDebtSecuritiesCurrent", "CurrentFinancialAssetsAtFairValueThroughProfitOrLoss"]]
DEBT_PARTS = [["LongTermDebtNoncurrent", "LongTermDebtAndCapitalLeaseObligations", "LongTermDebtAndFinanceLeaseObligationsNoncurrent", "NoncurrentBorrowings"],
              ["LongTermDebtCurrent", "LongTermDebtAndCapitalLeaseObligationsCurrent", "CurrentBorrowings"],
              ["CommercialPaper"], ["ShortTermBorrowings", "OtherShortTermBorrowings"]]
INSTANT_LABELS = {"股东权益"}
ANNUAL_FORMS = {"10-K", "10-K/A", "20-F", "20-F/A", "40-F", "10-KT"}


def us_series(facts, tags, instant, unit_pref=None):
    """按财年截止日取年度值。多个科目按优先级合并；外国公司会同时报本币和美元，只取一种货币。"""
    by_unit = {}
    for tag in tags:
        for taxonomy in ("us-gaap", "ifrs-full"):
            node = facts.get(taxonomy, {}).get(tag)
            if not node:
                continue
            for unit, entries in node["units"].items():
                found = {}
                for e in entries:
                    if e.get("form") not in ANNUAL_FORMS:
                        continue
                    if not instant:
                        if not e.get("start"):
                            continue
                        days = (date.fromisoformat(e["end"]) - date.fromisoformat(e["start"])).days
                        if not 350 <= days <= 380:
                            continue
                    prev = found.get(e["end"])
                    if prev is None or e["filed"] >= prev[1]:
                        found[e["end"]] = (e["val"], e["filed"])
                merged = by_unit.setdefault(unit, {})
                for k, v in found.items():
                    merged.setdefault(k, v)  # 优先级高的科目先占位
    if not by_unit:
        return {}, None
    unit = unit_pref if unit_pref in by_unit else max(by_unit, key=lambda u: len(by_unit[u]))
    return {k: v[0] for k, v in by_unit[unit].items()}, unit


def sum_parts(facts, parts, unit, end):
    total, any_value = 0, False
    for tags in parts:
        v = us_series(facts, tags, True, unit)[0].get(end)
        if v is not None:
            total += v
            any_value = True
    return total if any_value else None


def us_fin(ticker, years):
    cik, title = us_cik(ticker)
    facts = get_json(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json", ua=UA_SEC)["facts"]
    revenue, currency = us_series(facts, US_TAGS["营收"], False)
    if not revenue:
        revenue, currency = us_series(facts, US_TAGS["净利润"], False)
    ends = sorted(revenue, reverse=True)[:years]
    if not ends:
        print("SEC 里没有这家公司的年度 XBRL 数据")
        return
    series = {k: us_series(facts, tags, k in INSTANT_LABELS, "shares" if k == "稀释股数" else currency)[0]
              for k, tags in US_TAGS.items()}
    rows = []
    for end in ends:
        v = {k: s.get(end) for k, s in series.items()}
        ocf, capex = v["经营现金流"], v["资本开支"]
        cash = sum_parts(facts, CASH_PARTS, currency, end)
        if us_series(facts, DEBT_PARTS[0], True, currency)[0].get(end) is not None:
            debt = sum_parts(facts, DEBT_PARTS, currency, end)
        else:  # 没拆长短期的公司，用总的 LongTermDebt
            debt = sum_parts(facts, [["LongTermDebt"], ["CommercialPaper"], ["ShortTermBorrowings"]], currency, end)
        roe = v["净利润"] / v["股东权益"] * 100 if v["净利润"] and v["股东权益"] and v["股东权益"] > 0 else None
        rows.append([end, yi(v["营收"]), yi(v["净利润"]), yi(ocf), yi(capex),
                     yi(ocf - capex) if ocf is not None and capex is not None else "-",
                     yi(v["折旧摊销"]), yi(v["股权激励"]), yi(v["回购"]), yi(v["分红"]), yi(cash), yi(debt),
                     pct(roe), f"{v['稀释股数'] / 1e8:,.2f}" if v["稀释股数"] else "-"])
    print(f"{title}（{ticker.upper()}）年报数据，金额单位：亿 {currency}；来源：SEC XBRL（10-K / 20-F）\n")
    print_table(["财年截止", "营收", "净利润", "经营现金流", "资本开支", "自由现金流", "折旧摊销", "股权激励",
                 "回购", "分红", "现金+短投", "有息负债", "ROE", "稀释股数(亿)"], rows)
    print("\n「-」表示公司没用标准科目申报；有息负债、现金是按标准科目加总的近似值。要精确数去年报原文里看（filings + read）。")


def us_filings(ticker, show_all, limit):
    cik, title = us_cik(ticker)
    d = get_json(f"https://data.sec.gov/submissions/CIK{cik:010d}.json", ua=UA_SEC)["filings"]["recent"]
    wanted = None if show_all else {"10-K", "10-Q", "8-K", "20-F", "6-K", "DEF 14A", "40-F"}
    print(f"{title}（{ticker.upper()}）SEC 文件\n")
    n = 0
    for form, filed, acc, doc, desc in zip(d["form"], d["filingDate"], d["accessionNumber"], d["primaryDocument"], d["primaryDocDescription"]):
        if wanted and form not in wanted:
            continue
        url = f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace('-', '')}/{doc}"
        print(f"{filed}  {form:8} {desc}\n            {url}")
        n += 1
        if n >= limit:
            break
    print("\n10-K 年报、10-Q 季报、8-K 重大事项（财报新闻稿常在 8-K 附件 EX-99.1）、DEF 14A 股东大会委托书（管理层薪酬）。"
          "\n读正文：python market_data.py read <网址> --grep 关键词")


# ---------- 读正文 ----------

def html_to_text(raw):
    raw = re.sub(r"(?is)<(script|style|ix:header).*?</\1>", " ", raw)
    raw = re.sub(r"(?i)<br\s*/?>|</(p|div|tr|li|h\d|table)>", "\n", raw)
    text = html.unescape(re.sub(r"<[^>]+>", " ", raw))
    lines = [re.sub(r"[ \t\xa0]+", " ", l).strip() for l in text.splitlines()]
    return "\n".join(l for l in lines if l)


def cmd_read(target, grep, page, max_chars):
    if target.lower().endswith(".pdf"):
        text = read_pdf(target)
    else:
        ua = UA_SEC if "sec.gov" in target else UA_BROWSER
        text = html_to_text(get(target, ua=ua))
    print(target + "\n")
    if grep:
        words = grep.split()
        paras = [p.strip() for p in text.splitlines() if p.strip()]
        hits = [i for i, p in enumerate(paras) if all(w.lower() in p.lower() for w in words)]
        if not hits:
            print("没有找到包含这些关键词的行，换个说法试试")
            return
        shown, out = set(), []
        for i in hits:
            for j in range(max(0, i - 2), min(len(paras), i + 8)):  # 带上下文：前 2 行、后 7 行
                if j not in shown:
                    shown.add(j)
                    out.append(paras[j])
            out.append("……")
        text = "\n".join(out)
    pages = max(1, -(-len(text) // max_chars))
    chunk = text[(page - 1) * max_chars: page * max_chars]
    print(chunk)
    if pages > 1:
        print(f"\n（第 {page}/{pages} 页，共 {len(text)} 字。--page {page + 1} 看下一页，或用 --grep 找具体章节）")


def main():
    if sys.stdout.encoding and sys.stdout.encoding.lower() not in ("utf-8", "utf8"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="行情、财务、公告数据")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("quote", help="实时行情")
    p.add_argument("codes", nargs="+")
    p = sub.add_parser("fin", help="历年财务")
    p.add_argument("code")
    p.add_argument("--years", type=int, default=10)
    p = sub.add_parser("filings", help="定期报告 / 公告列表")
    p.add_argument("code")
    p.add_argument("--all", action="store_true", help="A 股：全部公告；美股：全部表格类型")
    p.add_argument("--limit", type=int, default=15)
    p = sub.add_parser("read", help="读公告 / 年报正文")
    p.add_argument("target", help="公告 / 年报网址（巨潮 PDF、SEC 网页等）")
    p.add_argument("--grep", help="只看包含这些词的段落（空格分隔，须全部包含）")
    p.add_argument("--page", type=int, default=1)
    p.add_argument("--max-chars", type=int, default=12000)
    args = parser.parse_args()

    try:
        if args.cmd == "quote":
            cmd_quote(args.codes)
        elif args.cmd == "read":
            cmd_read(args.target, args.grep, args.page, args.max_chars)
        else:
            m, c = parse_code(args.code)
            if m == "hk":
                print("港股的财务和公告暂不支持，请联网搜索，或去港交所披露易 https://www.hkexnews.hk 查")
            elif args.cmd == "fin":
                a_fin(m, c, args.years) if m != "us" else us_fin(c, args.years)
            else:
                a_filings(m, c, args.all, args.limit) if m != "us" else us_filings(c, args.all, args.limit)
    except urllib.error.URLError as e:
        sys.exit(f"网络请求失败：{e}。检查网络；在中国大陆访问 SEC 偶尔需要代理（设置 HTTPS_PROXY）")


if __name__ == "__main__":
    main()
