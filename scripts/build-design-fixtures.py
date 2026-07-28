#!/usr/bin/env python3
"""Generate `docs/design/fixtures.md` — the real data the design prompts embed.

A high-fidelity prototype built on lorem ipsum is a mood board, not a design.
The prompts in `docs/design/` are meant to be pasted into a fresh session with
no repository access, so the data has to travel with them — and hand-copied
numbers go stale the first time the roster changes, after which the prototype
quietly shows figures that were never true.

This regenerates the fixture file from `roster/roster.json` and a live run of
`demos/fusion-chamber-demo.sh`, so what the designer sees is what the engine
actually produces.

Usage:
  build-design-fixtures.py            regenerate docs/design/fixtures.md
  build-design-fixtures.py --check    verify the committed file is current
"""
from __future__ import annotations

import argparse
import collections
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
ROSTER = ROOT / "roster" / "roster.json"
DEMO = ROOT / "demos" / "fusion-chamber-demo.sh"
OUT = ROOT / "docs" / "design" / "fixtures.md"

# The three seats that make the fusion legible in one glance: an analytical
# lens, an operations practitioner, and a regulatory one — arguing the same
# decision from three incompatible bases.
SHOWCASE = ("council-taleb", "engineering-sre", "compliance-auditor")

AMBIENT_STATES = [
    ("nod", "对对对", "可发言", "跟随显式正式多数", "低置信 · 权重 0.5"),
    ("reserve", "保留意见", "可发言", "弃权", "计入 W_total"),
    ("thinking", "再想想", "可发言", "弃权", "计入 W_total"),
    ("phone", "看手机", "不发言", "弃权", "计入 W_total"),
    ("zzz", "睡觉中", "不发言", "弃权", "计入 W_total"),
]

EVIDENCE_LABELS = [
    ("empirical", "实证", "#34d399"),
    ("mechanistic", "机理", "#7dd3fc"),
    ("strategic", "战略", "#fcd34d"),
    ("ethical", "伦理", "#f9a8d4"),
    ("heuristic", "经验", "#cbd5e1"),
]


def run_demo() -> dict[str, Any]:
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "fixture-meeting.json"
        result = subprocess.run([str(DEMO), str(target)], capture_output=True, text=True)
        if result.returncode != 0 or not target.exists():
            sys.exit(f"demo run failed:\n{result.stdout}\n{result.stderr}")
        return json.loads(target.read_text(encoding="utf-8"))


def fence(payload: Any) -> str:
    return "```json\n" + json.dumps(payload, ensure_ascii=False, indent=2) + "\n```"


def build() -> str:
    roster = json.loads(ROSTER.read_text(encoding="utf-8"))
    seats = roster["seats"]
    by_id = {s["id"]: s for s in seats}
    meeting = run_demo()

    axes = collections.Counter(s["tensionAxis"] for s in seats)
    divisions = collections.Counter(s["division"] for s in seats if s["seatClass"] == "domain")
    methods = roster["reasoningMethods"]
    cross = [[a, b] for a, b in roster["polarityPairs"]
             if a.startswith("council-") != b.startswith("council-")]

    lines: list[str] = [
        "# 设计 fixtures — 真实数据",
        "",
        "> 由 `scripts/build-design-fixtures.py` 生成，请勿手改。",
        "> 数据源：`roster/roster.json` 与 `demos/fusion-chamber-demo.sh` 的实际运行结果。",
        "",
        "所有界面 prompt 里的数字、姓名、发言、票数都取自这里。**不要用占位数据**——",
        "高保真原型的价值在于用真实密度暴露真实的布局问题：260 个领域席的筛选器和",
        "12 个假数据的筛选器，是两个完全不同的设计题。",
        "",
        "---",
        "",
        "## 1. 规模",
        "",
        "| 指标 | 值 |",
        "| :--- | ---: |",
        f"| 总席位 | **{roster['counts']['total']}** |",
        f"| 认知透镜席（lens） | {roster['counts']['lens']} |",
        f"| 领域专家席（domain） | {roster['counts']['domain']} |",
        f"| 推理方法种类 | {len(methods)} |",
        f"| 极性对 | {len(roster['polarityPairs'])} |",
        f"| 其中跨库（透镜 ↔ 领域） | {len(cross)} |",
        f"| 张力轴 | {len(axes)} |",
        f"| 领域 division | {len(divisions)} |",
        "",
        "## 2. 张力轴分布（花名册筛选器的真实比例）",
        "",
        "分布极不均匀，这是**设计约束不是缺陷**：筛选器不能假设各项等宽。",
        f"`certainty-vs-tail` 只有 1 席（塔勒布），`expressive-vs-systematic` 有 {axes['expressive-vs-systematic']} 席。",
        "",
        "| 张力轴 | 席位数 |",
        "| :--- | ---: |",
    ]
    for axis, count in axes.most_common():
        lines.append(f"| `{axis}` | {count} |")

    lines += [
        "",
        "## 3. 领域 division 分布",
        "",
        "| division | 席位数 |",
        "| :--- | ---: |",
    ]
    for division, count in sorted(divisions.items()):
        lines.append(f"| `{division}` | {count} |")

    top_methods = sorted(methods.items(), key=lambda kv: -len(kv[1]))[:10]
    lines += [
        "",
        f"## 4. 推理方法（共 {len(methods)} 种，前 10 大）",
        "",
        "方法是席位的**认知指纹**：同一场会议里两个席位不允许共用同一种方法。",
        "分布同样不均匀，组盘界面必须能显示「这个方法已被占用」。",
        "",
        "| reasoningMethod | 占用席位数 |",
        "| :--- | ---: |",
    ]
    for method, holders in top_methods:
        lines.append(f"| `{method}` | {len(holders)} |")

    lines += [
        "",
        "## 5. 三个验收席位（完整记录）",
        "",
        "这三席同席就是整个融合的验收标准：一个尾部风险透镜、一个错误预算实践者、",
        "一个许可边界审计者，从三个互不兼容的基础上论证同一个决定。",
        "",
        fence([by_id[i] for i in SHOWCASE]),
        "",
        "## 6. 跨库极性对（透镜 ↔ 领域）",
        "",
        "这 " + str(len(cross)) + " 对是合并后才存在的对立关系。极性对是路由的硬约束：",
        "一对席位不能落在同一个 provider 上，否则同一个模型家族会同时扮演正反两方。",
        "",
        fence(cross),
        "",
        "## 7. 一整场真实会议",
        "",
        f"议题：**{meeting['topic']}**　模式：`{meeting['mode']}`　"
        f"{len(meeting['turns'])} 条发言　{len(meeting['participants'])} 个席位",
        "",
        "### 7.1 席位表（roleMeta）",
        "",
        "含 lane（左右分坐）、seatClass、以及氛围席的状态字段。",
        "",
        fence(meeting["roleMeta"]),
        "",
        "### 7.2 发言（turns）",
        "",
        "注意 `turn-005` / `turn-006`：交叉质询轮的 `anonymizedAs` 是 `Member B` / `Member C`。"
        "**UI 在这一轮必须显示遮罩名而不是真名**——泄露真名会让整轮协议失效。",
        "",
        fence(meeting["turns"]),
        "",
        "### 7.3 投票轮（voteRounds）",
        "",
        "每个可见非主持席位都归一到一个可见立场，未投票的落成显式弃权而不是空缺。",
        "",
        fence(meeting["deliberation"]["voteRounds"]),
        "",
        "### 7.4 加权计票（tally）",
        "",
        "`wTotal` 用的是**基础权重**之和（每席 1.0，领域权重席 1.5），"
        "`options` 用的是基础权重 × 置信系数（high 1.0 / med 0.75 / low 0.5）。"
        "弃权不计入任何选项但计入 `wTotal`——所以半心半意的会议是抬高自己的共识门槛，"
        "而不是让共识更容易达成。",
        "",
        fence(meeting["tally"]),
        "",
        "### 7.5 结论（summary）",
        "",
        fence(meeting["summary"]),
        "",
        "## 8. 氛围席状态与投票语义",
        "",
        "氛围席不是哑占位。状态决定它能否发言、以及它在计票里落到哪一侧。",
        "",
        "| state | 中文 | 发言 | 投票归一 | 权重 |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for state, zh, speak, vote, weight in AMBIENT_STATES:
        lines.append(f"| `{state}` | {zh} | {speak} | {vote} | {weight} |")

    lines += [
        "",
        "## 9. 证据标签",
        "",
        "| label | 中文 | 建议色 |",
        "| :--- | :--- | :--- |",
    ]
    for label, zh, color in EVIDENCE_LABELS:
        lines.append(f"| `{label}` | {zh} | `{color}` |")

    lines += [
        "",
        "一个十席领域专家的会议如果一条 `strategic` 或 `ethical` 都没产出，"
        "它告诉你的是这个 panel 的问题，不是议题的问题。UI 需要让这件事看得见。",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true",
                        help="verify the committed fixtures file is current")
    args = parser.parse_args()

    content = build()
    if args.check:
        if not OUT.exists():
            print(f"[FAIL] {OUT.relative_to(ROOT)} is missing — run build-design-fixtures.py")
            return 1
        # The meeting id and timestamps change on every demo run, so compare the
        # substantive lines only. A drifting roster still fails; a fresh clock
        # does not.
        volatile = ("meeting-2", '"startedAt"', '"endedAt"', '"updatedAt"', '"Opened"')
        def stable(text: str) -> list[str]:
            return [ln for ln in text.splitlines() if not any(v in ln for v in volatile)]
        if stable(OUT.read_text(encoding="utf-8")) != stable(content):
            print(f"[FAIL] {OUT.relative_to(ROOT)} is stale — run build-design-fixtures.py")
            return 1
        print("[PASS] design fixtures are current")
        return 0

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(content, encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} ({len(content.splitlines())} lines)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
