"""从伯克希尔官网下载巴菲特的股东信（1977–2024）和《股东手册》，转成纯文本存到本机。

存放位置：~/.buffett-letters/（可用环境变量 BUFFETT_LETTERS_DIR 改）
依赖：PDF 年份需要 pypdf（pip install pypdf）；HTML 年份只用标准库。
已下载的年份会跳过，中途失败重跑即可。

用法：
  python fetch_letters.py              # 全部
  python fetch_letters.py 2008 2024    # 只下这几年
  python fetch_letters.py --force      # 重新下载
"""

import html
import io
import logging
import os
import re
import sys
import time
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

BASE = "https://www.berkshirehathaway.com/letters/"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
# 1998–2003 的文件名不规律；FY2025 起股东信由 Greg Abel 执笔，不收
SPECIAL = {1998: "1998pdf.pdf", 1999: "final1999pdf.pdf", 2000: "2000pdf.pdf",
           2001: "2001pdf.pdf", 2002: "2002pdf.pdf", 2003: "2003ltr.pdf"}
YEARS = range(1977, 2025)
EXTRAS = {"owners": "https://www.berkshirehathaway.com/owners.html"}


def out_dir():
    d = Path(os.environ.get("BUFFETT_LETTERS_DIR", Path.home() / ".buffett-letters"))
    d.mkdir(parents=True, exist_ok=True)
    return d


def url_for(year):
    if year <= 1997:
        return f"{BASE}{year}.html"
    return BASE + SPECIAL.get(year, f"{year}ltr.pdf")


def download(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read()


class _Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.skip += 1
        elif tag in ("p", "br", "div", "tr", "h1", "h2", "h3", "li"):
            self.parts.append("\n\n" if tag != "br" else "\n")

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def paragraphs_from_html(raw):
    parser = _Text()
    parser.feed(html.unescape(raw.decode("latin-1")))
    text = "".join(parser.parts).replace("\r", "")
    paras = []
    for block in re.split(r"\n\s*\n", text):
        block = re.sub(r"(\w-)[ \t]*\n\s*(\w)", r"\1\2", block)  # 行尾连字符：直接接上
        p = re.sub(r"\s+", " ", block).strip()
        if p:
            paras.append(p)
    return paras


def paragraphs_from_pdf(raw):
    try:
        import pypdf
    except ImportError:
        sys.exit("PDF 年份需要 pypdf：pip install pypdf")
    logging.getLogger("pypdf").setLevel(logging.ERROR)
    reader = pypdf.PdfReader(io.BytesIO(raw))
    paras, cur = [], []
    for page in reader.pages:
        lines = [l.rstrip() for l in (page.extract_text() or "").splitlines()]
        width = max((len(l) for l in lines), default=0)
        for line in lines:
            s = line.strip()
            if not s or set(s) <= set("* "):
                if cur:
                    paras.append(" ".join(cur))
                    cur = []
                continue
            if cur and cur[-1].endswith("-"):
                cur[-1] += s  # 行尾连字符：直接接上
            else:
                cur.append(s)
            # 明显短于整行宽度、且以句末标点结尾 → 段落结束
            if len(s) < width * 0.75 and s[-1] in ".!?:\"”)":
                paras.append(" ".join(cur))
                cur = []
    if cur:
        paras.append(" ".join(cur))
    return [re.sub(r"\s+", " ", p) for p in paras]


def save(name, url, force):
    path = out_dir() / f"{name}.txt"
    if path.exists() and not force:
        return "已有"
    raw = download(url)
    paras = paragraphs_from_pdf(raw) if url.endswith(".pdf") else paragraphs_from_html(raw)
    if sum(len(p) for p in paras) < 2000:
        raise RuntimeError("内容太短，可能下载到了跳转页")
    path.write_text(f"SOURCE: {url}\n\n" + "\n\n".join(paras) + "\n", encoding="utf-8")
    return f"{len(paras)} 段"


def main():
    if sys.stdout.encoding and sys.stdout.encoding.lower() not in ("utf-8", "utf8"):
        sys.stdout.reconfigure(encoding="utf-8")
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    force = "--force" in sys.argv
    targets = [(str(y), url_for(y)) for y in (map(int, args) if args else YEARS)]
    if not args:
        targets += list(EXTRAS.items())
    failed = []
    for name, url in targets:
        try:
            print(f"{name}: {save(name, url, force)}")
        except Exception as e:  # noqa: BLE001
            print(f"{name}: 失败 {e}")
            failed.append(name)
        time.sleep(0.5)
    print(f"\n保存在 {out_dir()}" + (f"，失败：{' '.join(failed)}（重跑即可）" if failed else ""))


if __name__ == "__main__":
    main()
