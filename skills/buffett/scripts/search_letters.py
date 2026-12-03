"""在本地股东信里按关键词找段落（先运行 fetch_letters.py 下载）。

多个关键词须在同一段里同时出现，不分大小写；词里可以用 * 当通配符。

用法：
  python search_letters.py float insurance
  python search_letters.py "Coca-Cola" --year 1988-1993
  python search_letters.py "moat*" --limit 5
  python search_letters.py --list          # 看已下载哪些年份
"""

import argparse
import os
import re
import sys
from pathlib import Path


def letters_dir():
    return Path(os.environ.get("BUFFETT_LETTERS_DIR", Path.home() / ".buffett-letters"))


def parse_years(spec):
    if not spec:
        return None
    a, _, b = spec.partition("-")
    return int(a), int(b or a)


def main():
    if sys.stdout.encoding and sys.stdout.encoding.lower() not in ("utf-8", "utf8"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="搜索巴菲特股东信")
    parser.add_argument("terms", nargs="*", help="英文关键词，全部命中才算")
    parser.add_argument("--year", help="年份或范围，如 2008 或 1988-1993")
    parser.add_argument("--limit", type=int, default=8, help="最多返回几段，默认 8")
    parser.add_argument("--list", action="store_true", help="列出已下载的文件")
    args = parser.parse_args()

    d = letters_dir()
    files = sorted(d.glob("*.txt")) if d.exists() else []
    if not files:
        sys.exit(f"{d} 里没有股东信，先运行 fetch_letters.py")
    if args.list:
        print(" ".join(f.stem for f in files))
        return
    if not args.terms:
        parser.error("请给出关键词")

    patterns = [re.compile(r"\b" + re.escape(t).replace(r"\*", r"\w*") + r"\b", re.I) for t in args.terms]
    years = parse_years(args.year)
    hits = 0
    for f in files:
        if years and not (f.stem.isdigit() and years[0] <= int(f.stem) <= years[1]):
            continue
        text = f.read_text(encoding="utf-8")
        source = text.splitlines()[0].removeprefix("SOURCE: ")
        for para in text.split("\n\n")[1:]:
            if all(p.search(para) for p in patterns):
                hits += 1
                label = f"{f.stem} 年股东信" if f.stem.isdigit() else "股东手册"
                print(f"【{label}】{source}\n{para.strip()}\n")
                if hits >= args.limit:
                    print(f"（已达 {args.limit} 段上限，可加 --limit 或 --year 缩小范围）")
                    return
    if not hits:
        print("没找到。换个说法、少用几个词，或去掉年份限制再试。")


if __name__ == "__main__":
    main()
