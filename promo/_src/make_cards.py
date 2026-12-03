"""把 cards.json 里的真实对话摘录排成聊天卡片 HTML（再用浏览器截图成 PNG）。

用法：python make_cards.py  → 在 promo/_src/html/ 生成每张卡片的 HTML
"""

import html
import json
import re
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE / "html"

GLASSES = """<svg viewBox="0 0 64 64" width="44" height="44"><circle cx="32" cy="32" r="31" fill="#2f4f3a"/>
<g fill="none" stroke="#f4ead8" stroke-width="3.2"><rect x="11" y="25" width="17" height="13" rx="4"/>
<rect x="36" y="25" width="17" height="13" rx="4"/><path d="M28 30 q4 -3 8 0"/><path d="M11 28 l-4 -2"/><path d="M53 28 l4 -2"/></g></svg>"""

CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
body { background: #e9dcc3; }
.card { width: 1080px; min-height: 1440px; padding: 56px 60px 48px; background: #f4ead8;
  background-image: radial-gradient(circle at 20% 0%, #fbf4e6 0, transparent 55%), radial-gradient(circle at 100% 100%, #ead9b9 0, transparent 50%);
  font-family: "Noto Sans SC", "Microsoft YaHei", sans-serif; color: #3a2a1c; display: flex; flex-direction: column; }
.head { display: flex; align-items: center; gap: 16px; padding-bottom: 26px; border-bottom: 2px solid #c9b28a; }
.head .title { font-family: "Noto Serif SC", serif; font-weight: 900; font-size: 40px; letter-spacing: 2px; }
.head .tag { margin-left: auto; font-size: 22px; color: #7a6248; }
.chip { align-self: flex-start; margin: 30px 0 22px; padding: 6px 18px; border-radius: 999px; background: #8f2d22; color: #fbf4e6; font-size: 24px; font-weight: 700; letter-spacing: 1px; }
.user { align-self: flex-end; max-width: 82%; background: #2f4f3a; color: #f7f0e1; padding: 22px 28px; border-radius: 26px 26px 6px 26px; font-size: 31px; line-height: 1.55; margin-bottom: 30px; }
.bot { display: flex; gap: 16px; align-items: flex-start; }
.bot > svg { flex-shrink: 0; width: 60px; height: 60px; margin-top: 4px; }
.head > svg { flex-shrink: 0; width: 56px; height: 56px; }
.bot .who { font-size: 22px; color: #7a6248; margin-bottom: 8px; }
.bubble { background: #fffaf0; border: 2px solid #d9c49d; border-radius: 6px 26px 26px 26px; padding: 26px 30px; font-size: 29px; line-height: 1.62; box-shadow: 0 6px 18px rgba(80,50,20,.08); }
.bubble p { margin: 0 0 16px; } .bubble p:last-child { margin-bottom: 0; }
.bubble b { color: #8f2d22; }
.bubble ul { margin: 0 0 16px 1.1em; } .bubble li { margin-bottom: 6px; }
.bubble table { border-collapse: collapse; width: 100%; margin: 6px 0 18px; font-size: 26px; }
.bubble td { border-bottom: 1px solid #e3d2b0; padding: 9px 8px; } .bubble td:last-child { text-align: right; font-weight: 700; }
.bubble .more { color: #9a8366; }
.foot { margin-top: auto; padding-top: 30px; display: flex; justify-content: space-between; font-size: 21px; color: #8a7255; }
"""


def inline(text):
    text = html.escape(text)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)


def render_body(md):
    out, rows, items = [], [], []

    def flush():
        if rows:
            out.append("<table>" + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows) + "</table>")
            rows.clear()
        if items:
            out.append("<ul>" + "".join(f"<li>{inline(i)}</li>" for i in items) + "</ul>")
            items.clear()

    for line in md.strip().splitlines():
        s = line.strip()
        if s.startswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if not all(set(c) <= set("-: ") for c in cells):
                rows.append(cells)
            continue
        if s.startswith("- "):
            items.append(s[2:])
            continue
        flush()
        if s == "……":
            out.append('<p class="more">……</p>')
        elif s:
            out.append(f"<p>{inline(s)}</p>")
    flush()
    return "\n".join(out)


def main():
    cards = json.loads((HERE / "cards.json").read_text(encoding="utf-8"))
    OUT.mkdir(exist_ok=True)
    for c in cards:
        page = f"""<!doctype html><html lang="zh"><meta charset="utf-8"><style>{CSS}</style>
<div class="card" id="card">
  <div class="head">{GLASSES}<div class="title">与巴菲特对话</div><div class="tag">开源 AI 技能包 · 真实对话</div></div>
  <div class="chip">{html.escape(c['chip'])}</div>
  <div class="user">{inline(c['q'])}</div>
  <div class="bot">{GLASSES}<div><div class="who">沃伦·巴菲特</div><div class="bubble">{render_body(c['a'])}</div></div></div>
  <div class="foot"><span>{html.escape(c.get('note', '2026-12-03 实测 · 实时抓取股价、财报和新闻'))}</span><span>github.com/yunasuka/talk-with-buffett</span></div>
</div></html>"""
        (OUT / f"{c['id']}.html").write_text(page, encoding="utf-8")
        print(c["id"])


if __name__ == "__main__":
    main()
