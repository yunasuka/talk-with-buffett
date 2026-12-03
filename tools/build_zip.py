"""把 skills/buffett 打成可直接上传的技能包 dist/buffett.zip（SKILL.md 在压缩包根目录）。

WorkBuddy、豆包、Trae、Qoder、扣子、Kimi Work 等「上传技能」都用这个包。
改了 skills/buffett 里的内容后重新运行：python tools/build_zip.py
"""

import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "skills" / "buffett"
OUT = ROOT / "dist" / "buffett.zip"


def main():
    OUT.parent.mkdir(exist_ok=True)
    files = sorted(p for p in SRC.rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc")
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        for p in files:
            info = zipfile.ZipInfo(p.relative_to(SRC).as_posix(), date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, p.read_bytes())
    print(f"{OUT.relative_to(ROOT)}：{len(files)} 个文件，{OUT.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
