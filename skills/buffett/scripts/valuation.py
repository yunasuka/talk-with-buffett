"""巴菲特式内在价值计算器（只用 Python 标准库）。

两阶段折现：前 N 年所有者收益按 growth 增长，之后按 terminal 永续增长，
全部按 discount 折现到今天，加上净现金，除以股本。

用法：
  python valuation.py dcf --oe 100e9 --growth 0.08 --discount 0.09 --shares 15e9 --price 230
  python valuation.py reverse --oe 100e9 --discount 0.09 --shares 15e9 --price 230
  python valuation.py dcf ... --scenarios 0.03,0.08,0.12   # 一次算悲观/中性/乐观三档
"""

import argparse
import sys


def intrinsic_value(oe, growth, years, discount, terminal, net_cash, shares):
    if discount <= terminal:
        raise ValueError("折现率必须大于永续增长率")
    pv = 0.0
    cash = oe
    for year in range(1, years + 1):
        cash *= 1 + growth
        pv += cash / (1 + discount) ** year
    terminal_value = cash * (1 + terminal) / (discount - terminal)
    pv_terminal = terminal_value / (1 + discount) ** years
    equity = pv + pv_terminal + net_cash
    return {
        "per_share": equity / shares,
        "equity": equity,
        "pv_growth_years": pv,
        "pv_terminal": pv_terminal,
        "terminal_share": pv_terminal / (pv + pv_terminal) if pv + pv_terminal else 0,
    }


def implied_growth(oe, years, discount, terminal, net_cash, shares, price):
    """二分法反推：当前股价对应的前 N 年增长率。"""
    lo, hi = -0.5, 1.0
    value_at = lambda g: intrinsic_value(oe, g, years, discount, terminal, net_cash, shares)["per_share"]
    if value_at(hi) < price:
        return None  # 增长 100%/年都撑不起这个价格
    if value_at(lo) > price:
        return lo
    for _ in range(100):
        mid = (lo + hi) / 2
        if value_at(mid) < price:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def fmt_money(x):
    for unit, size in (("万亿", 1e12), ("亿", 1e8), ("万", 1e4)):
        if abs(x) >= size:
            return f"{x / size:,.2f}{unit}"
    return f"{x:,.2f}"


def main():
    parser = argparse.ArgumentParser(description="巴菲特式内在价值计算器")
    parser.add_argument("mode", choices=["dcf", "reverse"], help="dcf=算内在价值，reverse=反推市场隐含增长率")
    parser.add_argument("--oe", type=float, required=True, help="当前正常年景的所有者收益（全年、总额）")
    parser.add_argument("--growth", type=float, default=0.05, help="前 N 年年增长率，0.08 表示 8%%")
    parser.add_argument("--scenarios", help="逗号分隔的多档增长率，如 0.03,0.08,0.12（覆盖 --growth）")
    parser.add_argument("--years", type=int, default=10, help="高增长年数，默认 10")
    parser.add_argument("--discount", type=float, default=0.09, help="折现率，默认 9%%")
    parser.add_argument("--terminal", type=float, default=0.03, help="永续增长率，默认 3%%")
    parser.add_argument("--net-cash", type=float, default=0.0, help="现金减有息负债，负债多填负数")
    parser.add_argument("--shares", type=float, required=True, help="稀释后总股本")
    parser.add_argument("--price", type=float, help="当前股价，用于对比和反推")
    parser.add_argument("--margin", type=float, default=0.3, help="安全边际，默认 30%%")
    args = parser.parse_args()

    if sys.stdout.encoding and sys.stdout.encoding.lower() not in ("utf-8", "utf8"):
        sys.stdout.reconfigure(encoding="utf-8")

    print(f"所有者收益 {fmt_money(args.oe)}  折现率 {args.discount:.1%}  永续增长 {args.terminal:.1%}  "
          f"高增长 {args.years} 年  净现金 {fmt_money(args.net_cash)}  股本 {fmt_money(args.shares)}")

    if args.mode == "reverse":
        if args.price is None:
            parser.error("reverse 需要 --price")
        g = implied_growth(args.oe, args.years, args.discount, args.terminal, args.net_cash, args.shares, args.price)
        if g is None:
            print(f"股价 {args.price:,.2f}：就算每年增长 100% 也撑不起，价格脱离了现金流")
        else:
            print(f"股价 {args.price:,.2f} 隐含未来 {args.years} 年所有者收益每年增长 {g:.1%}")
        return

    growths = [float(s) for s in args.scenarios.split(",")] if args.scenarios else [args.growth]
    print()
    print(f"{'增长率':>8} {'每股内在价值':>14} {'买入价':>12} {'终值占比':>8}" + (f" {'相对现价':>10}" if args.price else ""))
    for g in growths:
        r = intrinsic_value(args.oe, g, args.years, args.discount, args.terminal, args.net_cash, args.shares)
        v = r["per_share"]
        line = f"{g:>8.1%} {v:>14,.2f} {v * (1 - args.margin):>12,.2f} {r['terminal_share']:>8.0%}"
        if args.price:
            line += f" {v / args.price - 1:>+10.0%}"
        print(line)
    print(f"\n买入价 = 内在价值 × (1 − 安全边际 {args.margin:.0%})。终值占比过高（>70%）说明估值主要押在远期，要更保守。")


if __name__ == "__main__":
    main()
