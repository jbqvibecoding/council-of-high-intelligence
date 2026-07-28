#!/usr/bin/env python3
"""Generate `docs/design/ALL-IN-ONE.md` by concatenating the design prompts.

The per-screen files are the source of truth — each is written to be pasted on
its own. This produces the one-shot variant for handing over all eight screens
at once. Generating it rather than maintaining it by hand is the point: an
all-in-one that drifts from the screens it was built from is worse than none,
because it looks authoritative while quoting a spec nobody kept.

Usage:
  build-design-allinone.py            regenerate docs/design/ALL-IN-ONE.md
  build-design-allinone.py --check    verify the committed file is current
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DESIGN = ROOT / "docs" / "design"
BRIEF = DESIGN / "00-master-brief.md"
OUT = DESIGN / "ALL-IN-ONE.md"

SCREENS = ["01-convene.md", "02-stage.md", "03-feed.md", "04-tally.md",
           "05-jury.md", "06-verdict.md", "07-roster.md", "08-ledger.md"]

# The per-screen note about pasting standalone is noise once they are combined.
STANDALONE_NOTES = (
    "> 可独立粘贴。需要更完整的设计系统时，一并附上 `00-master-brief.md`。\n\n---\n\n",
    "> 可独立粘贴。需要更完整的设计系统时，一并附上 `00-master-brief.md` 与 `04-tally.md`。\n\n---\n\n",
)

HEADER = """# Council Chamber · 高保真界面设计 prompt（合集）

> 由 `scripts/build-design-allinone.py` 从 `00-master-brief.md` 与 8 份分屏 prompt 拼接生成，请勿手改。
> 想单独设计某一屏时，用对应的分屏文件即可；这份合集用于一次性下发全部八屏。

**给接收方的一句话说明**：下面是一套审议工具的八个界面。视觉风格参考 Instagram（配色、字体、间距、圆角、头像与图标语言、布局密度），
**功能与信息架构完全是本项目自己的，不要引入任何 Instagram 的产品概念或社交功能**。
每屏都可以单独产出一个单文件 HTML 高保真原型；也可以一次做完八屏。数据全部是真实的，不要用占位内容。

---

"""

PART_TWO = "# 第二部分 · 八屏\n\n以下每一节都是一屏的完整需求，可独立执行。\n\n---\n\n"


def build() -> str:
    parts = [HEADER]
    parts.append(BRIEF.read_text(encoding="utf-8").replace(
        "# 总纲 · Council Chamber 高保真界面设计", "# 第一部分 · 总纲（设计系统）"))
    parts.append("\n\n---\n\n")
    parts.append(PART_TWO)

    for index, name in enumerate(SCREENS, 1):
        text = (DESIGN / name).read_text(encoding="utf-8")
        for note in STANDALONE_NOTES:
            text = text.replace(note, "")
        parts.append(text.rstrip("\n"))
        if index < len(SCREENS):
            parts.append("\n\n---\n\n")
    return "".join(parts) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true",
                        help="verify the committed file is current")
    args = parser.parse_args()

    missing = [n for n in [BRIEF.name] + SCREENS if not (DESIGN / n).exists()]
    if missing:
        print(f"[FAIL] missing design prompts: {', '.join(missing)}")
        return 1

    content = build()
    if args.check:
        if not OUT.exists():
            print(f"[FAIL] {OUT.relative_to(ROOT)} is missing — run build-design-allinone.py")
            return 1
        if OUT.read_text(encoding="utf-8") != content:
            print(f"[FAIL] {OUT.relative_to(ROOT)} is stale — run build-design-allinone.py")
            return 1
        print("[PASS] design all-in-one is current")
        return 0

    OUT.write_text(content, encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} ({len(content.splitlines())} lines, "
          f"{len(SCREENS)} screens + master brief)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
