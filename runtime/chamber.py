#!/usr/bin/env python3
"""chamber — the deliberation runtime shared by the council and the meeting room.

One CLI over the live-meeting transcript (`viewer/art/meeting-runtime.json`) and
the persona memory layer (`memory/personas/`). It replaces the seven PowerShell
scripts now kept under `runtime/legacy-powershell/`, which hardcoded Windows
path separators and could not run on macOS or Linux.

Subcommands:
  init       create an empty live meeting shell (formal seats + ambient fill)
  context    select seats and emit their role prompts, persona stores, wrapper
  thinking   open the generation window for the next speaker
  append     append one turn (the only user-facing write path)
  import     load a finished text meeting back into the transcript
  memory     append one entry to a persona's memory.md
  compact    enforce the bounded-memory policy across persona stores
  ledger     record a verdict and mark its outcome at the review date
  validate   validate transcripts against runtime/transcript.schema.json
  serve      serve the viewer and verify it is serving THIS meeting

The transcript stays on schema 1.4.0 so the existing viewer and the legacy
PowerShell scripts keep reading what this writes. Protocol fields added by the
council engine (seat classes, evidence labels, weighted tallies) are additive:
readers that do not know them ignore them.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SCHEMA_VERSION = "1.4.0"
RUNTIME_BLOCK_VERSION = "1.2.0"

MEMORY_START = "<!-- memory_entries:start -->"
MEMORY_END = "<!-- memory_entries:end -->"
SUMMARY_START = "<!-- compacted_memory:start -->"
SUMMARY_END = "<!-- compacted_memory:end -->"

SEAT_CLASSES = ("lens", "domain", "ambient", "host", "chairman")
TURN_TYPES = ("speak", "challenge", "vote", "control", "consensus", "decision", "conclusion")
EVIDENCE_LABELS = ("empirical", "mechanistic", "strategic", "ethical", "heuristic")

# Ambient seats are not mute placeholders — their state defines both whether they
# may speak and how they land in a vote. `nod` follows the explicit formal
# majority; everything else abstains unless promoted.
AMBIENT_PROFILES: dict[str, dict[str, Any]] = {
    "nod": {
        "label": "对对对",
        "canSpeak": True,
        "speechStyle": "agree",
        "defaultUtterance": "对对对，这句有道理。",
        "vote": "agree",
    },
    "reserve": {
        "label": "保留意见",
        "canSpeak": True,
        "speechStyle": "reserve",
        "defaultUtterance": "我保留意见，验收口径再清楚一点我再落边。",
        "vote": "z",
    },
    "thinking": {
        "label": "再想想",
        "canSpeak": True,
        "speechStyle": "thinking",
        "defaultUtterance": "我再想想，这里还差一个更具体的落地口径。",
        "vote": "z",
    },
    "phone": {
        "label": "看手机",
        "canSpeak": False,
        "speechStyle": "visual",
        "defaultUtterance": "",
        "vote": "z",
    },
    "zzz": {
        "label": "睡觉中",
        "canSpeak": False,
        "speechStyle": "visual",
        "defaultUtterance": "",
        "vote": "z",
    },
}

AMBIENT_ROTATION = ["zzz", "nod", "thinking", "reserve", "phone",
                    "zzz", "nod", "thinking", "reserve", "phone"]

VOTE_SIDE_A = {"a", "side_a", "方案a", "支持a", "green"}
VOTE_SIDE_B = {"b", "side_b", "方案b", "支持b", "red"}
VOTE_AGREE = {"agree", "follow", "nod", "yes", "same", "对对对", "同意", "赞同", "跟随"}
VOTE_ABSTAIN = {"z", "abstain", "reserve", "reserved", "弃权", "保留"}


# --------------------------------------------------------------------------- #
# paths and IO
# --------------------------------------------------------------------------- #

def repo_root(override: str | None = None) -> Path:
    if override:
        return Path(override).resolve()
    env = os.environ.get("CHAMBER_ROOT")
    if env:
        return Path(env).resolve()
    return Path(__file__).resolve().parent.parent


class Layout:
    """Resolved locations of every asset the runtime touches."""

    def __init__(self, root: Path):
        self.root = root
        self.manifest = root / "roster" / "roles_manifest.json"
        self.roster = root / "roster" / "roster.json"
        self.specialists = root / "roster" / "specialists"
        self.names_zh = root / "roster" / "names.zh.md"
        self.personas = root / "memory" / "personas"
        self.ledger = root / "memory" / "ledger"
        self.viewer = root / "viewer"
        self.art = root / "viewer" / "art"
        self.transcript = root / "viewer" / "art" / "meeting-runtime.json"
        self.context = root / "viewer" / "art" / "meeting-runtime.context.json"


def read_json(path: Path) -> Any:
    # Several inherited manifests were written by PowerShell with a UTF-8 BOM.
    return json.loads(path.read_text(encoding="utf-8-sig"))


def write_json(path: Path, value: Any) -> None:
    """Atomic UTF-8 (no BOM) write, so a reader never sees a half-written file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(value, ensure_ascii=False, indent=2) + "\n"
    tmp = path.with_suffix(path.suffix + f".{uuid.uuid4().hex}.tmp")
    tmp.write_text(payload, encoding="utf-8")
    tmp.replace(path)


def read_text(path: Path) -> str:
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8-sig")


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def local_stamp(fmt: str) -> str:
    return datetime.now().strftime(fmt)


def emit(payload: dict[str, Any]) -> None:
    print(json.dumps(payload, ensure_ascii=False, indent=2))


class ChamberError(RuntimeError):
    """A contract violation the caller must fix — never a silent fallback."""


# --------------------------------------------------------------------------- #
# roster access
# --------------------------------------------------------------------------- #

def load_roles(layout: Layout) -> list[dict[str, Any]]:
    if not layout.manifest.exists():
        raise ChamberError(f"role manifest not found: {layout.manifest}")
    return list(read_json(layout.manifest)["roles"])


def load_zh_names(layout: Layout) -> dict[str, str]:
    """Parse the `| division | English name | 中文展示名 |` mapping table."""
    mapping: dict[str, str] = {}
    row = re.compile(r"^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|$")
    for line in read_text(layout.names_zh).splitlines():
        match = row.match(line.strip())
        if not match:
            continue
        division, name, zh = (g.strip() for g in match.groups())
        if division in (":---", "分组") or name in (":---", "原名"):
            continue
        mapping[f"{division}|{name}"] = zh
    return mapping


def display_name(role: dict[str, Any], zh_names: dict[str, str]) -> str:
    return zh_names.get(f"{role.get('division')}|{role.get('name')}", str(role.get("name", "")))


def role_card_path(layout: Layout, role: dict[str, Any]) -> Path:
    candidates = [layout.specialists / str(role["division"]) / f"{role['slug']}.md"]
    if role.get("source_path"):
        candidates.append(layout.specialists / str(role["source_path"]))
    if role.get("reference_path"):
        relative = re.sub(r"^(references|roster)[\\/]+(roles|specialists)[\\/]+", "",
                          str(role["reference_path"]))
        candidates.append(layout.specialists / relative)
    for candidate in candidates:
        if candidate.exists():
            return candidate
    return candidates[0]


def persona_dir(layout: Layout, slug: str, division: str | None = None) -> Path | None:
    if division:
        candidate = layout.personas / division / slug
        if candidate.exists():
            return candidate
    if not layout.personas.exists():
        return None
    for division_dir in sorted(layout.personas.iterdir()):
        if not division_dir.is_dir():
            continue
        candidate = division_dir / slug
        if candidate.exists():
            return candidate
    return None


# --------------------------------------------------------------------------- #
# seat selection (chamber context)
# --------------------------------------------------------------------------- #

TOPIC_STOPWORDS = {"我们", "这个", "那个", "现在", "然后", "就是", "需要", "可以",
                   "不是", "什么", "问题", "一下", "专家", "专家团", "会议室"}

# Topic-shape boosts that generalise across projects. The inherited script also
# carried two blocks tuned to one author's past sessions (a "mimo/免费额度"
# pricing thread and a "深度/轻度模式" runtime thread); those are dropped rather
# than ported, because they skewed every unrelated topic toward the same seats.
TOPIC_BOOSTS: list[tuple[str, dict[str, int]]] = [
    (r"会议|讨论|发言|对话|主持|流程|轮流|反驳|补充|陪审|投票|12怒汉|deliberat|debate",
     {"specialized-workflow-architect": 20, "agents-orchestrator": 20,
      "product-manager": 12, "academic-psychologist": 12, "academic-narratologist": 12,
      "design-ux-researcher": 10, "testing-reality-checker": 9,
      "testing-evidence-collector": 9, "engineering-ai-engineer": 8}),
    (r"agent|runtime|实时|主进程|人格|记忆|知识|检索|路由|prompt|提示词|模型",
     {"agents-orchestrator": 32, "specialized-workflow-architect": 32,
      "product-manager": 26, "product-sprint-prioritizer": 26,
      "engineering-ai-engineer": 24, "engineering-backend-architect": 24,
      "engineering-senior-developer": 24, "testing-reality-checker": 22,
      "specialized-model-qa": 22, "design-ux-architect": 16,
      "project-management-project-shepherd": 16, "prompt-pack-designer": 14}),
    (r"网页|动画|viewer|react|前端|界面|ui|视觉|播放|屏幕|frontend|design",
     {"engineering-frontend-developer": 14, "design-ux-architect": 14,
      "motion-graphics-director": 14, "visual-qa-inspector": 14}),
]

FALLBACK_SLUGS = ["product-manager", "specialized-workflow-architect", "agents-orchestrator",
                  "engineering-ai-engineer", "academic-psychologist", "academic-narratologist",
                  "design-ux-researcher", "specialized-model-qa", "prompt-pack-designer",
                  "testing-workflow-optimizer"]


def topic_terms(text: str) -> list[str]:
    terms: set[str] = set()
    for match in re.finditer(r"[a-z0-9][a-z0-9_-]{2,}", text.lower()):
        terms.add(match.group(0))
    for match in re.finditer(r"[一-鿿]{2,}", text):
        segment = match.group(0)
        for size in (2, 3, 4):
            for i in range(len(segment) - size + 1):
                term = segment[i:i + size]
                if term not in TOPIC_STOPWORDS:
                    terms.add(term)
    return sorted(terms)


def boost_score(slug: str, division: str, topic: str) -> int:
    score = 0
    for pattern, table in TOPIC_BOOSTS:
        if re.search(pattern, topic, re.IGNORECASE):
            score += table.get(slug, 0)
            if pattern is TOPIC_BOOSTS[2][0] and division == "design":
                score += 5
    return score


def compact_evidence(text: str, max_chars: int) -> str:
    """Strip boilerplate sections and tables so a persona store fits in a prompt."""
    lines: list[str] = []
    skipping = False
    for raw in text.splitlines():
        line = raw.rstrip()
        if re.match(r"^## Change Logs", line):
            break
        if re.match(r"^## (收录规则|使用边界)", line):
            skipping = True
            continue
        if skipping and re.match(r"^##\s+", line):
            skipping = False
        if skipping or not line.strip() or line.startswith("|"):
            continue
        lines.append(line)
    joined = "\n".join(lines).strip()
    if len(joined) > max_chars:
        joined = joined[:max_chars].rstrip() + "\n..."
    return joined


def meeting_wrapper(topic: str, display: str, role_name: str) -> str:
    return f"""你以稳定角色 prompt 中定义的【{display} / {role_name}】身份参加本场会议。

会议主题：
{topic}

发言规则：
1. 先遵守 baseRolePrompt，也就是该人格的原始角色 prompt；不要临时改写人格。
2. 再参考 personaStoreContext 中的 profile、knowledge、memory_summary，作为长期经验和专业资料。
3. 每次发言都要根据已发生的会议内容、当前议题、以及自己的人格 prompt 自由判断。
4. 发言要像这个岗位的人在现场判断：讲清专业上的担心、取舍、验收、失败路径或可执行建议。
5. 可以同意、反驳、追问、修正自己，也可以点名回应某个人；这些动作必须由上下文自然触发。
6. 禁止用固定模板，禁止"观点一/观点二/我赞同/我反对"排队式发言。
7. 禁止把资料里的句子直接搬进台词。资料只能改变你的判断方式。
8. 换铭牌测试：如果把你的铭牌换成别的角色，这句话仍然成立，就说明你发言失败，必须重写。
9. 除非用户明确要求简版，否则正式参会角色单次发言默认要有充分展开，通常至少 2 句。
10. 要压短的是会议最后的统一摘要，不是中间专家发言；中间发言应保留推理细节。
"""


def load_roster(layout: Layout) -> dict[str, Any]:
    if not layout.roster.exists():
        raise ChamberError(f"roster not found: {layout.roster} — run scripts/build-roster.py")
    return read_json(layout.roster)


def lens_role_context(layout: Layout, topic: str, seat_id: str) -> dict[str, Any]:
    """Build a seating context for a lens seat.

    A lens seat and a domain seat must look identical to the rest of the
    runtime — same keys, same wrapper — otherwise "one engine, two seat classes"
    is just two code paths wearing one name.
    """
    roster = load_roster(layout)
    seat = next((s for s in roster["seats"] if s["id"] == seat_id and s["seatClass"] == "lens"), None)
    if seat is None:
        raise ChamberError(f"unknown lens seat: {seat_id}")

    store = layout.personas / "lens" / seat_id
    display = seat.get("displayNameZh") or seat["figure"]
    return {
        "slug": seat_id,
        "displayName": display,
        "roleName": seat["domain"],
        "division": "lens",
        "description": seat["description"],
        "seatClass": "lens",
        "reasoningMethod": seat["reasoningMethod"],
        "sourceFiles": {
            "roleCard": str(layout.root / seat["promptPath"]),
            "profile": str(store / "profile.md"),
            "knowledge": str(store / "knowledge.md"),
            "memorySummary": str(store / "memory_summary.md"),
        },
        "baseRolePrompt": read_text(layout.root / seat["promptPath"]),
        "personaStoreContext": {
            "profile": compact_evidence(read_text(store / "profile.md"), 1400),
            "knowledge": compact_evidence(read_text(store / "knowledge.md"), 2600),
            "memorySummary": compact_evidence(read_text(store / "memory_summary.md"), 900),
        },
        "meetingRuntimeContext": meeting_wrapper(topic, display, seat["figure"]),
    }


def build_context(layout: Layout, topic: str, participant_count: int) -> dict[str, Any]:
    roles = load_roles(layout)
    zh_names = load_zh_names(layout)
    terms = topic_terms(topic)
    wanted = max(3, min(12, participant_count))

    scored: list[dict[str, Any]] = []
    for role in roles:
        slug, division = str(role["slug"]), str(role["division"])
        store = persona_dir(layout, slug, division)
        card_path = role_card_path(layout, role)
        profile_path = (store / "profile.md") if store else Path()
        knowledge_path = (store / "knowledge.md") if store else Path()
        summary_path = (store / "memory_summary.md") if store else Path()

        card = read_text(card_path)
        profile = read_text(profile_path)
        knowledge = read_text(knowledge_path)
        memory_summary = read_text(summary_path)
        display = display_name(role, zh_names)

        corpus = " ".join([display, str(role["name"]), slug, division,
                           str(role.get("description", "")), card, profile,
                           knowledge, memory_summary]).lower()
        score = boost_score(slug, division, topic)
        for term in terms:
            if term.lower() in corpus:
                score += min(8, max(2, len(term)))

        scored.append({"score": score, "slug": slug, "role": role, "displayName": display,
                       "card": card, "profile": profile, "knowledge": knowledge,
                       "memorySummary": memory_summary, "cardPath": card_path,
                       "profilePath": profile_path, "knowledgePath": knowledge_path,
                       "summaryPath": summary_path})

    ranked = sorted(scored, key=lambda item: (-item["score"], item["slug"]))
    selected = [item for item in ranked if item["score"] > 0][:wanted]

    chosen = {item["slug"] for item in selected}
    for slug in FALLBACK_SLUGS:
        if len(selected) >= wanted:
            break
        if slug in chosen:
            continue
        match = next((item for item in scored if item["slug"] == slug), None)
        if match:
            selected.append(match)
            chosen.add(slug)

    role_contexts = []
    for item in selected[:wanted]:
        role = item["role"]
        role_contexts.append({
            "slug": item["slug"],
            "displayName": item["displayName"],
            "roleName": str(role["name"]),
            "division": str(role["division"]),
            "description": str(role.get("description", "")),
            "seatClass": "domain",
            "sourceFiles": {
                "roleCard": str(item["cardPath"]),
                "profile": str(item["profilePath"]),
                "knowledge": str(item["knowledgePath"]),
                "memorySummary": str(item["summaryPath"]),
            },
            "baseRolePrompt": item["card"],
            "personaStoreContext": {
                "profile": compact_evidence(item["profile"], 1400),
                "knowledge": compact_evidence(item["knowledge"], 2600),
                "memorySummary": compact_evidence(item["memorySummary"], 900),
            },
            "meetingRuntimeContext": meeting_wrapper(topic, item["displayName"], str(role["name"])),
        })

    return {
        "ok": True,
        "version": "2.0.0",
        "kind": "chamber-authoring-context",
        "topic": topic,
        "participantCount": len(role_contexts),
        "participants": [ctx["slug"] for ctx in role_contexts],
        "authoringInstructions": [
            "Use baseRolePrompt as the stable identity prompt for each seat.",
            "Use personaStoreContext as long-term professional memory, not as a phrase bank.",
            "Use meetingRuntimeContext only as this meeting's temporary wrapper.",
            "Do not generate or rewrite a persona prompt per meeting.",
            "Do not generate dialogue by extracting keywords from persona files.",
            "Choose each next speaker from conversation need, not from a fixed rhetorical slot.",
            "Every non-host line must pass the nameplate-swap test before it is appended.",
        ],
        "outputSessionPath": str(layout.transcript),
        "roleContexts": role_contexts,
    }


# --------------------------------------------------------------------------- #
# transcript helpers
# --------------------------------------------------------------------------- #

def load_transcript(path: Path) -> dict[str, Any]:
    if not path.exists():
        raise ChamberError(f"transcript does not exist: {path}")
    return read_json(path)


def formal_role_ids(session: dict[str, Any]) -> list[str]:
    runtime = session.get("runtime") or {}
    if runtime.get("formalParticipants"):
        return [str(p["roleId"]) for p in runtime["formalParticipants"]]
    role_meta = session.get("roleMeta") or {}
    return [str(p) for p in session.get("participants", [])
            if p != "host" and not (role_meta.get(str(p)) or {}).get("ambientState")]


def speaking_ambient_ids(session: dict[str, Any]) -> list[str]:
    runtime = session.get("runtime") or {}
    if runtime.get("ambientParticipants"):
        return [str(p["roleId"]) for p in runtime["ambientParticipants"] if p.get("canSpeak")]
    role_meta = session.get("roleMeta") or {}
    result = []
    for participant in session.get("participants", []):
        meta = role_meta.get(str(participant)) or {}
        if participant != "host" and meta.get("ambientState") and meta.get("canSpeak"):
            result.append(str(participant))
    return result


def voter_role_ids(session: dict[str, Any]) -> list[str]:
    ids: list[str] = []
    seen: set[str] = set()

    def add(role_id: str) -> None:
        if not role_id or role_id == "host" or role_id in seen:
            return
        seen.add(role_id)
        ids.append(role_id)

    runtime = session.get("runtime") or {}
    for group in ("formalParticipants", "ambientParticipants"):
        for participant in runtime.get(group) or []:
            add(str(participant.get("roleId", "")))
    if not ids:
        for participant in session.get("participants", []):
            add(str(participant))
    return ids


def normalize_vote(value: str) -> str:
    vote = str(value).strip().lower()
    if vote in VOTE_SIDE_A:
        return "a"
    if vote in VOTE_SIDE_B:
        return "b"
    if vote in VOTE_AGREE:
        return "agree"
    if vote in VOTE_ABSTAIN:
        return "z"
    return "z"


def dominant_formal_side(session: dict[str, Any], raw_votes: dict[str, str]) -> str:
    counts = {"a": 0, "b": 0}
    for role_id in formal_role_ids(session):
        vote = raw_votes.get(role_id)
        if vote in ("a", "b"):
            counts[vote] += 1
    if counts["a"] > counts["b"]:
        return "a"
    if counts["b"] > counts["a"]:
        return "b"
    return "z"


def resolve_vote(session: dict[str, Any], role_id: str, raw_votes: dict[str, str],
                 dominant: str) -> str:
    if role_id in raw_votes:
        explicit = raw_votes[role_id]
        return dominant if explicit == "agree" else explicit
    meta = (session.get("roleMeta") or {}).get(role_id) or {}
    if meta.get("ambientState"):
        if str(meta["ambientState"]).lower() == "nod":
            return dominant
        ambient = normalize_vote(str(meta.get("ambientVote", "")))
        return dominant if ambient == "agree" else ambient
    return "z"


def votes_to_round(votes: dict[str, Any], session: dict[str, Any], number: int,
                   after_turn_id: str) -> dict[str, Any]:
    """Normalize every visible non-host seat into one visible side.

    The big screen and the per-seat buttons must agree, so a seat that did not
    vote explicitly still resolves to a side (follow the majority) or to an
    explicit abstention — never to "missing".
    """
    voters = voter_role_ids(session)
    voter_set = set(voters)
    raw = {str(k): normalize_vote(str(v)) for k, v in votes.items() if str(k) in voter_set}
    dominant = dominant_formal_side(session, raw)

    counts = {"a": 0, "b": 0, "z": 0}
    vote_map: dict[str, str] = {}
    for role_id in voters:
        vote = resolve_vote(session, role_id, raw, dominant)
        if vote not in ("a", "b", "z"):
            vote = "z"
        vote_map[role_id] = vote
        counts[vote] += 1

    return {"id": f"vote-{number}", "label": f"第{number}轮投票", "afterTurnId": after_turn_id,
            "counts": counts, "votes": vote_map, "voterCount": len(voters)}


def recent_key_turns(turns: list[dict[str, Any]], limit: int = 5) -> list[dict[str, Any]]:
    return [{"id": str(t.get("id", "")), "speakerId": str(t.get("speakerId", "")),
             "phase": str(t.get("phase", "")), "type": str(t.get("type", "")),
             "text": str(t.get("text", ""))[:180]}
            for t in turns[-limit:]]


# --------------------------------------------------------------------------- #
# persona memory
# --------------------------------------------------------------------------- #

def replace_marked_block(text: str, start: str, end: str, block: str) -> str:
    start_index = text.find(start)
    end_index = text.find(end)
    if start_index < 0 or end_index <= start_index:
        raise ChamberError("required marker block not found")
    return text[:start_index + len(start)] + "\n" + block.strip() + "\n" + text[end_index:]


def memory_entries(text: str) -> list[str]:
    start_index = text.find(MEMORY_START)
    end_index = text.find(MEMORY_END)
    if start_index < 0 or end_index <= start_index:
        raise ChamberError("memory.md marker block not found")
    block = text[start_index + len(MEMORY_START):end_index].strip()
    if not block:
        return []
    return [m.group(0).strip() for m in re.finditer(r"(?ms)^## .+?(?=^## |\Z)", block)]


def append_persona_memory(layout: Layout, slug: str, topic: str, *, vote: str = "",
                          stance: str = "", basis: str = "", risk: str = "",
                          apply: bool = True) -> dict[str, Any]:
    store = persona_dir(layout, slug)
    if store is None:
        raise ChamberError(f"persona store not found for slug: {slug}")
    memory_path = store / "memory.md"
    if not memory_path.exists():
        raise ChamberError(f"memory.md not found: {memory_path}")

    unrecorded = "未记录"
    entry = "\n".join([
        f"## {local_stamp('%Y-%m-%d %H:%M')} | {topic}",
        f"- 会议投票：{vote.upper() if vote else unrecorded}",
        f"- 本轮观点：{stance or unrecorded}",
        f"- 发言依据：{basis or unrecorded}",
        f"- 风险提醒：{risk or unrecorded}",
        "- 下次复用价值：后续若主进程追问该人格刚才的判断依据，可直接从本条会议记忆回捞。",
    ])

    text = read_text(memory_path)
    updated = replace_marked_block(text, MEMORY_START, MEMORY_END,
                                   "\n\n".join([entry] + memory_entries(text)))
    if apply:
        write_text(memory_path, updated)
    return {"ok": True, "roleSlug": slug, "memoryPath": str(memory_path), "apply": apply}


def summary_bullets(entries: list[str], limit: int) -> list[str]:
    bullets: list[str] = []
    seen: set[str] = set()
    for match in re.finditer(r"(?m)^\s*-\s+(.+)$", "\n".join(entries)):
        clean = match.group(1).strip()
        if len(clean) > 180:
            clean = clean[:180] + "..."
        if clean and clean not in seen:
            seen.add(clean)
            bullets.append(f"- {clean}")
        if len(bullets) >= limit:
            break
    if not bullets:
        for entry in entries:
            first = entry.splitlines()[0].strip().lstrip("#").strip()
            if first:
                bullets.append(f"- {first}")
            if len(bullets) >= limit:
                break
    return bullets


def compact_persona(store: Path, keep: int, max_bullets: int, apply: bool) -> bool:
    memory_path, summary_path = store / "memory.md", store / "memory_summary.md"
    if not memory_path.exists() or not summary_path.exists():
        return False

    memory_text = read_text(memory_path)
    summary_text = read_text(summary_path)
    entries = memory_entries(memory_text)
    if len(entries) <= keep:
        return False

    old_count = len(entries) - keep
    block = "\n".join([
        "## 当前压缩摘要", "",
        f"- 更新时间：{local_stamp('%Y-%m-%d %H:%M')} - v1.0.0",
        f"- 压缩来源：{old_count} 条旧 memory 原始记录；memory.md 保留最近 {keep} 条 - v1.0.0",
        "", "### 可复用记忆",
        "\n".join(summary_bullets(entries[:old_count], max_bullets)),
    ])

    if apply:
        write_text(summary_path, replace_marked_block(summary_text, SUMMARY_START, SUMMARY_END, block))
        write_text(memory_path, replace_marked_block(memory_text, MEMORY_START, MEMORY_END,
                                                     "\n\n".join(entries[old_count:])))
    return True


# --------------------------------------------------------------------------- #
# subcommands
# --------------------------------------------------------------------------- #

def default_options(topic: str) -> dict[str, str]:
    return {"labelA": "路线 A", "labelB": "路线 B",
            "detailA": "保留或推进第一候选路径", "detailB": "收缩或推进第二候选路径"}


def cmd_init(args: argparse.Namespace) -> int:
    layout = Layout(repo_root(args.root))
    out_file = Path(args.out).resolve() if args.out else layout.transcript

    formal_count = max(3, min(10, args.participants))
    lens_ids = [s.strip() for s in (args.lens or "").split(",") if s.strip()]
    lens_contexts = [lens_role_context(layout, args.topic, seat_id) for seat_id in lens_ids]
    if len(lens_contexts) > formal_count:
        raise ChamberError(f"{len(lens_contexts)} lens seats requested but only "
                           f"{formal_count} formal seats are available")

    # Lens seats are named explicitly; domain seats fill the rest by topic match.
    # Seating both from one list is what makes a tail-risk instrument and an SRE
    # able to question each other in the same round.
    context = build_context(layout, args.topic, max(10, formal_count))
    domain_contexts = context["roleContexts"]

    pinned = [s.strip() for s in (args.seats or "").split(",") if s.strip()]
    if pinned:
        by_slug = {c["slug"]: c for c in domain_contexts}
        missing = [slug for slug in pinned if slug not in by_slug]
        if missing:
            # Pin a seat the topic scorer did not surface by building its
            # context directly, so an explicit request is never silently ignored.
            extra = build_context(layout, " ".join(missing), max(10, len(missing) * 2))
            by_slug.update({c["slug"]: c for c in extra["roleContexts"]})
        still_missing = [slug for slug in pinned if slug not in by_slug]
        if still_missing:
            raise ChamberError(f"unknown domain seat(s): {', '.join(still_missing)}")
        domain_contexts = ([by_slug[slug] for slug in pinned] +
                           [c for c in domain_contexts if c["slug"] not in pinned])

    contexts = lens_contexts + domain_contexts
    context["roleContexts"] = contexts
    context["participants"] = [c["slug"] for c in contexts]
    context["participantCount"] = len(contexts)
    formal = contexts[:formal_count]
    ambient = contexts[formal_count:formal_count + max(0, 10 - formal_count)]

    role_meta: dict[str, Any] = {
        "host": {"name": "主持人", "title": "会议主持", "lane": "center",
                 "department": "会议主持", "seatClass": "host"}
    }
    formal_participants, ambient_participants = [], []
    seat_index = 0

    for entry in formal:
        lane = "left" if seat_index % 2 == 0 else "right"
        role_meta[entry["slug"]] = {"name": entry["displayName"], "title": entry["roleName"],
                                    "lane": lane, "department": entry["division"],
                                    "seatClass": entry.get("seatClass", "domain")}
        formal_participants.append({"roleId": entry["slug"], "name": entry["displayName"],
                                    "title": entry["roleName"], "lane": lane, "status": "ready",
                                    "seatClass": entry.get("seatClass", "domain")})
        seat_index += 1

    for i, entry in enumerate(ambient):
        state = AMBIENT_ROTATION[i % len(AMBIENT_ROTATION)]
        profile = AMBIENT_PROFILES[state]
        lane = "left" if seat_index % 2 == 0 else "right"
        role_meta[entry["slug"]] = {
            "name": entry["displayName"], "title": entry["roleName"], "lane": lane,
            "department": entry["division"], "seatClass": "ambient", "ambientState": state,
            "ambientLabel": profile["label"], "ambientVote": profile["vote"],
            "canSpeak": profile["canSpeak"], "speechStyle": profile["speechStyle"],
            "defaultUtterance": profile["defaultUtterance"],
        }
        ambient_participants.append({
            "roleId": entry["slug"], "name": entry["displayName"], "title": entry["roleName"],
            "lane": lane, "state": state, "stateLabel": profile["label"], "vote": profile["vote"],
            "canSpeak": profile["canSpeak"], "speechStyle": profile["speechStyle"],
            "defaultUtterance": profile["defaultUtterance"], "seatClass": "ambient",
        })
        seat_index += 1

    options = default_options(args.topic)
    for key, value in (("labelA", args.label_a), ("labelB", args.label_b),
                       ("detailA", args.detail_a), ("detailB", args.detail_b)):
        if value:
            options[key] = value

    # The context sidecar always lands next to the transcript it describes.
    context_file = out_file.parent / "meeting-runtime.context.json"
    write_json(context_file, context)
    now = utc_now()
    formal_ids = [p["roleId"] for p in formal_participants]
    ambient_ids = [p["roleId"] for p in ambient_participants]

    session = {
        "version": SCHEMA_VERSION,
        "id": f"meeting-{local_stamp('%Y%m%d-%H%M%S')}-live",
        "startedAt": now,
        "layout": "vertical-long-table",
        "title": args.topic,
        "topic": args.topic,
        "generator": "runtime/chamber.py init",
        "mode": args.mode,
        "participants": ["host"] + formal_ids + ambient_ids,
        "roleMeta": role_meta,
        "protocol": {
            "mode": args.protocol_mode or args.mode,
            "rounds": 0,
            "anonymizedRounds": [],
            "enforcement": {},
        },
        "deliberation": {
            "enabled": args.mode == "jury_deliberation",
            "labelA": options["labelA"], "labelB": options["labelB"], "labelZ": "弃权",
            "detailA": options["detailA"], "detailB": options["detailB"], "detailZ": "暂不表态",
            "voteRounds": [],
        },
        "runtime": {
            "version": RUNTIME_BLOCK_VERSION,
            "kind": "main-process-live-meeting-runtime",
            "status": "live_waiting",
            "topic": args.topic,
            "currentOptions": {
                "a": {"label": options["labelA"], "detail": options["detailA"]},
                "b": {"label": options["labelB"], "detail": options["detailB"]},
                "z": {"label": "弃权", "detail": "暂不表态"},
            },
            "hostStage": "prepare",
            "round": 0,
            "host": "main-process",
            "mode": args.mode,
            "participantTarget": 10,
            "formalTarget": len(formal_ids),
            "ambientTarget": len(ambient_ids),
            "participantMin": 5,
            "participantDefault": 10,
            "participantMax": 10,
            "formalParticipants": formal_participants,
            "ambientParticipants": ambient_participants,
            "thinking": [{"roleId": rid, "status": "thinking"} for rid in formal_ids],
            "queue": [],
            "recentKeyTurns": [],
            "unresolvedDisagreements": [],
            "voteSnapshot": {"roundId": "", "counts": {}, "votes": {}},
            "consensusDraft": [],
            "nextQuestions": ["主进程读取人格与会议记录后追加下一条发言"],
            "lastSpeakerId": "",
            "pendingSpeaker": None,
            "turnCount": 0,
            "note": "main-process-live-runtime",
            "contextFile": str(context_file),
            "updatedAt": now,
        },
        "turns": [],
        "summary": {},
    }

    write_json(out_file, session)
    emit({"ok": True, "topic": args.topic, "meetingId": session["id"],
          "participant_count": len(formal_ids), "participants": formal_ids,
          "ambient_count": len(ambient_ids), "ambient_participants": ambient_ids,
          "out_file": str(out_file), "context_file": str(context_file),
          "session_url": "meeting-runtime.json", "source": "main_process_live",
          "liveContract": "main-process-append-only"})
    return 0


def cmd_context(args: argparse.Namespace) -> int:
    layout = Layout(repo_root(args.root))
    context = build_context(layout, args.topic, args.participants)
    if args.out:
        write_json(Path(args.out), context)
    emit(context)
    return 0


def cmd_thinking(args: argparse.Namespace) -> int:
    layout = Layout(repo_root(args.root))
    path = Path(args.file).resolve() if args.file else layout.transcript
    session = load_transcript(path)

    if args.speaker == "host":
        raise ChamberError("host control turns are fixed-flow turns and must be appended "
                           "directly, not routed through the thinking window")
    if args.speaker not in (session.get("roleMeta") or {}):
        raise ChamberError(f"speaker is not in the current meeting roleMeta: {args.speaker}")

    turn_id = args.turn_id or f"turn-{len(session.get('turns', [])) + 1:03d}"
    pending = {"roleId": args.speaker, "turnId": turn_id, "phase": args.phase or "正在思考",
               "type": args.type, "screenTitle": args.screen_title or "实时讨论",
               "screenStatus": args.screen_status or "THINK", "status": "thinking",
               "requiresPersonaRead": True, "requiresRuntimeRead": True, "startedAt": utc_now()}

    runtime = session["runtime"]
    runtime["pendingSpeaker"] = pending
    runtime["status"] = "speaker_thinking"
    runtime["hostStage"] = "listen"
    runtime["turnCount"] = len(session.get("turns", []))
    runtime["thinking"] = [{"roleId": rid, "status": "thinking"}
                           for rid in formal_role_ids(session) if rid != args.speaker]
    runtime["nextQuestions"] = ["当前发言人正在读取人格信息和会议实时内容，生成完成后再提交发言"]
    runtime["updatedAt"] = utc_now()

    write_json(path, session)
    emit({"ok": True, "runtimeFile": str(path), "speakerId": args.speaker, "turnId": turn_id,
          "status": "speaker_thinking"})
    return 0


def cmd_append(args: argparse.Namespace) -> int:
    layout = Layout(repo_root(args.root))
    path = Path(args.file).resolve() if args.file else layout.transcript
    session = load_transcript(path)

    turns = list(session.get("turns") or [])
    vote_rounds = list((session.get("deliberation") or {}).get("voteRounds") or [])
    turn_id = args.turn_id

    pending = (session.get("runtime") or {}).get("pendingSpeaker")
    if pending:
        if str(pending.get("roleId")) != args.speaker:
            raise ChamberError(f"cannot append speaker '{args.speaker}' while pending speaker "
                               f"'{pending.get('roleId')}' is waiting to commit")
        if turn_id and pending.get("turnId") and turn_id != pending["turnId"]:
            raise ChamberError(f"cannot append turn '{turn_id}' while pending turn "
                               f"'{pending['turnId']}' is waiting to commit")
        turn_id = turn_id or str(pending.get("turnId") or "")

    if not turn_id:
        if args.speaker == "host" and args.type == "vote":
            number = args.round if args.round > 0 else len(vote_rounds) + 1
            turn_id = f"host-vote-{number}"
        elif args.speaker == "host" and args.type == "conclusion":
            turn_id = "host-final"
        else:
            turn_id = f"turn-{len(turns) + 1:03d}"

    defaults = {
        "vote": ("投票", "投票", "VOTE"),
        "control": ("控场", "轮次引导", "ROUND"),
        "conclusion": ("总结", "会议结论", "DONE"),
    }.get(args.type, ("实时发言", "实时讨论", "LIVE"))

    turn: dict[str, Any] = {
        "id": turn_id,
        "speakerId": args.speaker,
        "phase": args.phase or defaults[0],
        "type": args.type,
        "screenTitle": args.screen_title or defaults[1],
        "screenStatus": args.screen_status or defaults[2],
        "text": args.text,
    }
    # Protocol fields are additive — only written when the caller supplies them,
    # so a plain meeting-room transcript stays byte-for-byte what it always was.
    for key, value in (("seatClass", args.seat_class), ("evidenceLabel", args.evidence_label),
                       ("anonymizedAs", args.anonymized_as), ("provider", args.provider),
                       ("reasoningMethod", args.reasoning_method)):
        if value:
            turn[key] = value
    turns.append(turn)

    if args.type == "vote" and args.votes:
        number = args.round if args.round > 0 else len(vote_rounds) + 1
        vote_rounds.append(votes_to_round(json.loads(args.votes), session, number, turn_id))

    if args.summary:
        session["summary"] = json.loads(args.summary)
    if args.tally:
        session["tally"] = json.loads(args.tally)

    latest = vote_rounds[-1] if vote_rounds else None
    vote_snapshot = ({"roundId": latest["id"], "label": latest["label"],
                      "afterTurnId": latest["afterTurnId"], "counts": latest["counts"],
                      "votes": latest["votes"]}
                     if latest else {"roundId": "", "counts": {}, "votes": {}})

    unresolved: list[str] = []
    if latest and len({v for v in latest["votes"].values() if v in ("a", "b")}) > 1:
        unresolved = ["可见投票尚未统一"]

    if args.finish:
        status, host_stage = "done", "done"
    elif args.type == "vote":
        status = f"vote_round_{args.round if args.round > 0 else len(vote_rounds)}"
        host_stage = "vote"
    elif args.type == "control":
        status, host_stage = "host_control", "moderate"
    elif args.type == "conclusion":
        status = "host_control" if args.speaker == "host" else "discussion"
        host_stage = "conclusion"
    elif args.speaker == "host":
        status, host_stage = "host_control", "moderate"
    else:
        status, host_stage = "discussion", "listen"

    session["turns"] = turns
    session.setdefault("deliberation", {})["voteRounds"] = vote_rounds

    runtime = session["runtime"]
    runtime["status"] = status
    runtime["hostStage"] = host_stage
    runtime["round"] = args.round if args.round > 0 else len(vote_rounds)
    runtime["lastSpeakerId"] = args.speaker
    runtime["turnCount"] = len(turns)
    runtime["thinking"] = ([] if args.finish else
                           [{"roleId": rid, "status": "thinking"}
                            for rid in formal_role_ids(session) if rid != args.speaker])
    runtime["queue"] = [{"roleId": rid, "status": "ambient_ready"}
                        for rid in speaking_ambient_ids(session) if rid != args.speaker]
    runtime["recentKeyTurns"] = recent_key_turns(turns)
    runtime["voteSnapshot"] = vote_snapshot
    runtime["unresolvedDisagreements"] = unresolved
    runtime["nextQuestions"] = ([] if args.finish else
                                ["主进程读取人格、可发言氛围状态与最新会议记录后追加下一条"])
    runtime["consensusDraft"] = list((session.get("summary") or {}).get("consensus") or [])
    runtime["pendingSpeaker"] = None
    runtime["updatedAt"] = utc_now()
    if args.finish:
        session["endedAt"] = utc_now()

    memory_written = False
    if not args.skip_persona_memory and args.speaker != "host":
        try:
            snippet = re.sub(r"[\r\n]+", " ", args.text).strip()
            append_persona_memory(
                layout, args.speaker, str(session.get("topic", "")),
                vote=str(vote_snapshot.get("votes", {}).get(args.speaker, "")),
                stance=snippet[:180],
                basis=f"{args.type}: {snippet[:260]}",
                risk="本轮会议发言已自动记入人格记忆，供后续同角色继续判断时复用。")
            memory_written = True
        except ChamberError:
            # A seat without a persona store is legitimate (lens seats, ad-hoc
            # imports). The transcript write must not fail because of it.
            memory_written = False

    write_json(path, session)
    emit({"ok": True, "runtimeFile": str(path), "turnId": turn_id, "speakerId": args.speaker,
          "type": args.type, "turnCount": len(turns), "voteRounds": len(vote_rounds),
          "status": status, "personaMemoryAppended": memory_written})
    return 0


LEGACY_VOTE_FIELDS = ("activationIndex", "afterTurnIndex", "beforeTurnIndex",
                      "beforeTurnId", "turnIndex")


def cmd_import(args: argparse.Namespace) -> int:
    layout = Layout(repo_root(args.root))
    path = Path(args.file).resolve() if args.file else layout.transcript
    session = load_transcript(path)

    def read_input(inline: str | None, file: str | None, label: str, required: bool) -> Any:
        if file:
            source = Path(file)
            if not source.exists():
                raise ChamberError(f"{label} file does not exist: {source}")
            return read_json(source)
        if inline:
            return json.loads(inline)
        if required:
            raise ChamberError(f"{label} is required")
        return None

    imported_turns = read_input(args.turns, args.turns_file, "Turns", True)
    imported_summary = read_input(args.summary, args.summary_file, "Summary", True)
    vote_rounds = read_input(args.vote_rounds, args.vote_rounds_file, "VoteRounds", False)
    deliberation = read_input(args.deliberation, args.deliberation_file, "Deliberation", False)

    normalized = []
    for index, turn in enumerate(imported_turns):
        speaker = str(turn.get("speakerId", ""))
        if not speaker:
            raise ChamberError(f"imported turn at index {index} is missing speakerId")
        text = str(turn.get("text", ""))
        if not text.strip():
            raise ChamberError(f"imported turn at index {index} is missing text")
        turn_type = str(turn.get("type") or ("control" if speaker == "host" and index == 0 else "speak"))
        phase = str(turn.get("phase") or ("总结" if speaker == "host" and turn_type == "conclusion" else "讨论"))
        entry = {
            "id": str(turn.get("id") or f"import-turn-{index + 1:03d}"),
            "speakerId": speaker, "phase": phase, "type": turn_type,
            "screenTitle": str(turn.get("screenTitle") or phase),
            "screenStatus": str(turn.get("screenStatus") or ("DONE" if turn_type == "conclusion" else "TEXT")),
            "text": text,
        }
        for key in ("seatClass", "evidenceLabel", "anonymizedAs", "provider", "reasoningMethod"):
            if turn.get(key):
                entry[key] = turn[key]
        normalized.append(entry)

    role_meta = session.setdefault("roleMeta", {})
    for turn in normalized:
        speaker = turn["speakerId"]
        meta = role_meta.get(speaker)
        if not meta or str(meta.get("name")) == speaker:
            role_meta[speaker] = {"name": "临时专家", "title": "临时参会角色",
                                  "lane": "left", "department": "未分组"}

    if vote_rounds is not None:
        turn_ids = {t["id"] for t in normalized}
        for index, entry in enumerate(vote_rounds):
            after = str(entry.get("afterTurnId", ""))
            if not after:
                raise ChamberError(f"vote round {index} is missing afterTurnId")
            if after not in turn_ids:
                raise ChamberError(f"vote round {index} points to missing turn id: {after}")
            for field in LEGACY_VOTE_FIELDS:
                if field in entry:
                    raise ChamberError(f"vote round {index} uses legacy field {field}; "
                                       "use afterTurnId only")
            if not entry.get("votes"):
                raise ChamberError(f"vote round {index} is missing votes")

    session["turns"] = normalized
    session["summary"] = imported_summary
    if deliberation:
        session.setdefault("deliberation", {}).update(deliberation)
    if vote_rounds is not None:
        session.setdefault("deliberation", {})["voteRounds"] = vote_rounds
        session["deliberation"]["enabled"] = True

    latest = (session.get("deliberation") or {}).get("voteRounds") or []
    runtime = session["runtime"]
    runtime["status"] = "done"
    runtime["hostStage"] = "done"
    runtime["turnCount"] = len(normalized)
    runtime["thinking"] = []
    runtime["queue"] = []
    runtime["recentKeyTurns"] = recent_key_turns(normalized)
    runtime["consensusDraft"] = list((imported_summary or {}).get("consensus") or [])
    runtime["pendingSpeaker"] = None
    runtime["nextQuestions"] = []
    runtime["round"] = len(latest)
    runtime["updatedAt"] = utc_now()
    if latest:
        last = latest[-1]
        runtime["voteSnapshot"] = {"roundId": last.get("id", ""), "label": last.get("label", ""),
                                   "afterTurnId": last.get("afterTurnId", ""),
                                   "counts": last.get("counts", {}), "votes": last.get("votes", {})}
    session["endedAt"] = utc_now()

    write_json(path, session)
    emit({"ok": True, "runtimeFile": str(path), "turnCount": len(normalized),
          "voteRounds": len(latest), "viewerUrl": args.viewer_url, "source": "text_import"})
    return 0


def cmd_memory(args: argparse.Namespace) -> int:
    layout = Layout(repo_root(args.root))
    emit(append_persona_memory(layout, args.slug, args.topic, vote=args.vote,
                               stance=args.stance, basis=args.basis, risk=args.risk,
                               apply=args.apply))
    return 0


def cmd_compact(args: argparse.Namespace) -> int:
    layout = Layout(repo_root(args.root))
    if not layout.personas.exists():
        raise ChamberError(f"persona root not found: {layout.personas}")

    if args.slug:
        store = persona_dir(layout, args.slug)
        if store is None:
            raise ChamberError(f"role slug not found under personas: {args.slug}")
        stores = [store]
    else:
        stores = sorted(store for division in layout.personas.iterdir() if division.is_dir()
                        for store in division.iterdir() if store.is_dir())

    changed = [store.name for store in stores
               if compact_persona(store, args.keep, args.max_bullets, args.apply)]
    emit({"ok": True, "checked": len(stores), "changed": len(changed), "roles": changed,
          "apply": args.apply, "keep": args.keep, "maxSummaryBullets": args.max_bullets})
    return 0


LEDGER_RESULTS = ("pending", "confirmed", "revised", "reversed", "inconclusive")


def ledger_path(layout: Layout, session_id: str) -> Path:
    safe = re.sub(r"[^A-Za-z0-9._-]", "-", session_id)
    return layout.ledger / f"{safe}.md"


def cmd_ledger(args: argparse.Namespace) -> int:
    """Record a verdict so it can be checked later, and check it when due.

    A verdict nobody revisits is a story, not a decision. The ledger writes the
    prediction, the owner, the review date and the evidence that would flip it
    at the moment of deciding — before hindsight can quietly rewrite any of
    them — and on review pushes the outcome back into each seat's memory so the
    same seats carry it into the next session.
    """
    layout = Layout(repo_root(args.root))

    if args.action == "list":
        entries = []
        for path in sorted(layout.ledger.glob("*.md")):
            text = read_text(path)
            field = lambda key: (re.search(rf"^- \*\*{key}\*\*: (.+)$", text, re.M) or [None, ""])[1]
            entries.append({"session": path.stem, "reviewDate": field("Review date"),
                            "result": field("Result"), "file": str(path)})
        emit({"ok": True, "count": len(entries), "entries": entries})
        return 0

    path = ledger_path(layout, args.session)

    if args.action == "open":
        if path.exists() and not args.force:
            raise ChamberError(f"ledger entry already exists: {path} (pass --force to replace)")
        panel = [s for s in (args.panel or "").split(",") if s]
        body = "\n".join([
            f"# Outcome ledger — {args.session}",
            "",
            f"- **Opened**: {utc_now()}",
            f"- **Problem**: {args.problem}",
            f"- **Recommendation**: {args.recommendation}",
            f"- **Prediction**: {args.prediction}",
            f"- **Owner**: {args.owner}",
            f"- **Review date**: {args.review_date}",
            f"- **Flip evidence**: {args.flip_evidence}",
            f"- **Panel**: {', '.join(panel) if panel else '~unknown'}",
            "- **Result**: pending",
            "",
            "## Review log",
            "",
            "<!-- ledger_review:start -->",
            "_Not yet reviewed._",
            "<!-- ledger_review:end -->",
            "",
            "> At the checkpoint, mark the result confirmed, revised, reversed or",
            "> inconclusive. Do not rewrite the original prediction or rationale —",
            "> a ledger that gets edited to match the outcome measures nothing.",
            "",
        ])
        write_text(path, body)
        emit({"ok": True, "action": "open", "session": args.session, "file": str(path),
              "reviewDate": args.review_date, "panel": panel})
        return 0

    # review
    if not path.exists():
        raise ChamberError(f"no ledger entry for session: {args.session}")
    text = read_text(path)
    if args.result not in LEDGER_RESULTS:
        raise ChamberError(f"result must be one of {', '.join(LEDGER_RESULTS)}")

    text = re.sub(r"^- \*\*Result\*\*: .+$", f"- **Result**: {args.result}", text, count=1, flags=re.M)
    entry = f"### {utc_now()} — {args.result}\n\n{args.note or '_No note supplied._'}"
    existing = re.search(r"<!-- ledger_review:start -->\n(.*?)\n<!-- ledger_review:end -->",
                         text, re.S)
    previous = (existing.group(1).strip() if existing else "")
    if previous == "_Not yet reviewed._":
        previous = ""
    text = replace_marked_block(text, "<!-- ledger_review:start -->", "<!-- ledger_review:end -->",
                                "\n\n".join(filter(None, [entry, previous])))
    write_text(path, text)

    # Push the outcome into each seat's memory. Appending to memory.md rather
    # than rewriting memory_summary.md means the existing compaction policy
    # folds it in on its own schedule — no second memory model to keep honest.
    panel_match = re.search(r"^- \*\*Panel\*\*: (.+)$", text, re.M)
    problem_match = re.search(r"^- \*\*Problem\*\*: (.+)$", text, re.M)
    seats = [s.strip() for s in (panel_match.group(1) if panel_match else "").split(",")
             if s.strip() and s.strip() != "~unknown"]
    written, skipped = [], []
    for seat in seats:
        try:
            append_persona_memory(
                layout, seat, f"裁决复查：{problem_match.group(1) if problem_match else args.session}",
                stance=f"{args.result}", basis=args.note or "",
                risk="本条来自 outcome ledger 复查，下次同类判断时应先回看这次预测是否成立。",
                apply=True)
            written.append(seat)
        except ChamberError:
            skipped.append(seat)

    emit({"ok": True, "action": "review", "session": args.session, "result": args.result,
          "file": str(path), "memoryWritten": written, "memorySkipped": skipped})
    return 0


JSON_TYPES: dict[str, Any] = {
    "object": dict, "array": list, "string": str, "boolean": bool,
    "number": (int, float), "integer": int, "null": type(None),
}


def validate_against(value: Any, schema: dict[str, Any], root: dict[str, Any],
                     path: str = "$") -> list[str]:
    """Validate against the JSON Schema subset this repo's contracts actually use.

    Deliberately dependency-free: the checklist must run on a clean checkout with
    nothing but python3, exactly like `detect-providers.sh` runs on bash alone.
    Supported: $ref (local), type, const, enum, required, properties,
    additionalProperties, items, minimum, minLength, not, anyOf.
    """
    if "$ref" in schema:
        target = root
        for part in schema["$ref"].lstrip("#/").split("/"):
            target = target[part]
        return validate_against(value, target, root, path)

    errors: list[str] = []
    declared = schema.get("type")
    if declared:
        allowed = declared if isinstance(declared, list) else [declared]
        # bool is a subclass of int in Python; JSON Schema keeps them distinct.
        matched = any(
            isinstance(value, JSON_TYPES[name]) and
            not (name in ("integer", "number") and isinstance(value, bool))
            for name in allowed if name in JSON_TYPES
        )
        if not matched:
            return [f"{path}: expected {'|'.join(allowed)}, got {type(value).__name__}"]

    if "const" in schema and value != schema["const"]:
        errors.append(f"{path}: expected const {schema['const']!r}, got {value!r}")
    if "enum" in schema and value not in schema["enum"]:
        errors.append(f"{path}: {value!r} is not one of {schema['enum']}")
    if "minimum" in schema and isinstance(value, (int, float)) and value < schema["minimum"]:
        errors.append(f"{path}: {value} is below minimum {schema['minimum']}")
    if "minLength" in schema and isinstance(value, str) and len(value) < schema["minLength"]:
        errors.append(f"{path}: string is shorter than {schema['minLength']}")

    if isinstance(value, dict):
        for key in schema.get("required", []):
            if key not in value:
                errors.append(f"{path}: missing required property '{key}'")
        properties = schema.get("properties", {})
        for key, item in value.items():
            if key in properties:
                errors.extend(validate_against(item, properties[key], root, f"{path}.{key}"))
            elif isinstance(schema.get("additionalProperties"), dict):
                errors.extend(validate_against(item, schema["additionalProperties"],
                                               root, f"{path}.{key}"))
    if isinstance(value, list) and isinstance(schema.get("items"), dict):
        for index, item in enumerate(value):
            errors.extend(validate_against(item, schema["items"], root, f"{path}[{index}]"))

    if "not" in schema and not validate_against(value, schema["not"], root, path):
        errors.append(f"{path}: matched a forbidden schema")
    if "anyOf" in schema and not any(
            not validate_against(value, option, root, path) for option in schema["anyOf"]):
        errors.append(f"{path}: matched none of the allowed schemas")

    return errors


def cmd_validate(args: argparse.Namespace) -> int:
    layout = Layout(repo_root(args.root))
    schema_path = layout.root / "runtime" / "transcript.schema.json"
    if not schema_path.exists():
        raise ChamberError(f"transcript schema not found: {schema_path}")
    schema = read_json(schema_path)

    targets = [Path(p) for p in args.files] or sorted(layout.art.glob("*.json"))
    results, failed = [], 0
    for target in targets:
        try:
            document = read_json(target)
        except (json.JSONDecodeError, UnicodeDecodeError) as error:
            results.append({"file": str(target), "ok": False, "errors": [f"unreadable: {error}"]})
            failed += 1
            continue
        # The art directory also holds manifests and authoring contexts, which
        # are not transcripts. Identify transcripts by their schema marker.
        if not (isinstance(document, dict) and "turns" in document and "roleMeta" in document):
            results.append({"file": str(target), "ok": True, "skipped": "not a transcript"})
            continue
        # Developer smoke fixtures predating 1.4.0 are reported, not enforced —
        # the current contract is what regressions must be caught against, and
        # silently passing an old file would hide exactly that.
        version = str(document.get("version", ""))
        if version != SCHEMA_VERSION and not args.strict:
            results.append({"file": str(target), "ok": True, "legacy": version or "unversioned"})
            continue
        errors = validate_against(document, schema, schema)
        results.append({"file": str(target), "ok": not errors, "version": version,
                        "errors": errors[:10]})
        failed += bool(errors)

    legacy = sum(1 for r in results if "legacy" in r)
    emit({"ok": failed == 0, "checked": len(results), "failed": failed,
          "legacyFixtures": legacy, "results": results})
    return 0 if failed == 0 else 1


def cmd_serve(args: argparse.Namespace) -> int:
    """Serve the viewer and confirm it is serving THIS meeting, never a stale one.

    The React app's vite config maps `viewer/art` to the server root, so the
    transcript lives at `/meeting-runtime.json` and the bundle at `/index.html`.
    Requests resolve art-first: the build snapshots art at build time, and a
    live meeting rewrites the transcript after every turn, so serving the built
    copy would freeze the meeting at whenever the bundle was last built.
    """
    import http.server
    import socketserver
    import threading
    import urllib.request

    layout = Layout(repo_root(args.root))
    dist = layout.viewer / "react-viewer" / "dist"
    if not dist.exists():
        emit({"ok": False, "server": "viewer_not_built", "distPath": str(dist),
              "message": "The viewer bundle is not built. Run "
                         "`npm --prefix viewer/react-viewer install && "
                         "npm --prefix viewer/react-viewer run build`, or omit the viewer "
                         "link and continue the text meeting."})
        return 1

    expected_id = ""
    if layout.transcript.exists():
        expected_id = str(load_transcript(layout.transcript).get("id", ""))

    art_root, dist_root = layout.art, dist

    class ViewerHandler(http.server.SimpleHTTPRequestHandler):
        def translate_path(self, path: str) -> str:  # noqa: D102
            relative = path.split("?", 1)[0].split("#", 1)[0].lstrip("/") or "index.html"
            # Reject traversal before it reaches the filesystem.
            resolved_relative = Path(relative)
            if resolved_relative.is_absolute() or ".." in resolved_relative.parts:
                return str(dist_root / "index.html")
            live = art_root / resolved_relative
            if live.is_file():
                return str(live)
            return str(dist_root / resolved_relative)

        def end_headers(self) -> None:  # noqa: D102
            # The viewer polls the transcript; a cached response would show a
            # stale meeting, which the launch contract forbids outright.
            self.send_header("Cache-Control", "no-store")
            super().end_headers()

        def log_message(self, *args_: Any) -> None:  # noqa: D102
            pass

    socketserver.TCPServer.allow_reuse_address = True
    try:
        server = socketserver.TCPServer(("127.0.0.1", args.port), ViewerHandler)
    except OSError as error:
        emit({"ok": False, "server": "port_unavailable", "port": args.port,
              "message": f"cannot bind 127.0.0.1:{args.port}: {error}. "
                         "Try another port, or continue the text meeting without the viewer."})
        return 1

    threading.Thread(target=server.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{args.port}/?session=meeting-runtime.json"

    served_id, matches = "", False
    try:
        with urllib.request.urlopen(
                f"http://127.0.0.1:{args.port}/meeting-runtime.json", timeout=5) as response:
            served_id = str(json.loads(response.read().decode("utf-8")).get("id", ""))
        matches = bool(expected_id) and served_id == expected_id
    except Exception as error:  # noqa: BLE001 — any failure means "cannot confirm"
        served_id = f"unreadable: {error}"

    emit({"ok": matches, "url": url, "viewerPath": str(dist), "artPath": str(art_root),
          "port": args.port,
          "servedSession": {"expectedId": expected_id, "servedId": served_id, "matches": matches},
          "viewerLinkOptional": True, "browserOpenStrategy": "manual-click",
          "message": ("Viewer ready — present the link as a clickable Markdown link and do not auto-open it."
                      if matches else
                      "Served session identity could not be confirmed. Omit the viewer link "
                      "and continue the text meeting; never report a stale page as this meeting.")})

    if args.wait:
        try:
            threading.Event().wait()
        except KeyboardInterrupt:
            pass
    server.shutdown()
    return 0 if matches else 1


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="chamber", description=__doc__.splitlines()[0])
    parser.add_argument("--root", help="repository root (default: parent of this file)")
    subparsers = parser.add_subparsers(dest="command", required=True)

    init = subparsers.add_parser("init", help="create an empty live meeting shell")
    init.add_argument("--topic", required=True)
    init.add_argument("--mode", choices=["discussion", "jury_deliberation"], default="discussion")
    init.add_argument("--protocol-mode", help="engine mode preset recorded in protocol.mode")
    init.add_argument("--participants", type=int, default=8)
    init.add_argument("--lens", default="",
                      help="comma-separated lens seat ids to seat alongside domain seats")
    init.add_argument("--seats", default="",
                      help="comma-separated domain seat ids to pin ahead of topic-matched seats")
    init.add_argument("--out")
    init.add_argument("--label-a", default="")
    init.add_argument("--label-b", default="")
    init.add_argument("--detail-a", default="")
    init.add_argument("--detail-b", default="")
    init.set_defaults(func=cmd_init)

    context = subparsers.add_parser("context", help="select seats and emit their prompts")
    context.add_argument("--topic", required=True)
    context.add_argument("--participants", type=int, default=8)
    context.add_argument("--out")
    context.set_defaults(func=cmd_context)

    thinking = subparsers.add_parser("thinking", help="open the generation window for a speaker")
    thinking.add_argument("--file")
    thinking.add_argument("--speaker", required=True)
    thinking.add_argument("--turn-id")
    thinking.add_argument("--phase", default="")
    thinking.add_argument("--type", choices=["speak", "challenge"], default="speak")
    thinking.add_argument("--screen-title", default="")
    thinking.add_argument("--screen-status", default="")
    thinking.set_defaults(func=cmd_thinking)

    append = subparsers.add_parser("append", help="append one turn to the transcript")
    append.add_argument("--file")
    append.add_argument("--speaker", required=True)
    append.add_argument("--text", required=True)
    append.add_argument("--turn-id")
    append.add_argument("--phase", default="")
    append.add_argument("--type", choices=list(TURN_TYPES), default="speak")
    append.add_argument("--screen-title", default="")
    append.add_argument("--screen-status", default="")
    append.add_argument("--round", type=int, default=0)
    append.add_argument("--votes", help="JSON object mapping roleId to vote")
    append.add_argument("--summary", help="JSON object replacing session.summary")
    append.add_argument("--tally", help="JSON object recording the weighted stance tally")
    append.add_argument("--seat-class", choices=list(SEAT_CLASSES))
    append.add_argument("--evidence-label", choices=list(EVIDENCE_LABELS))
    append.add_argument("--anonymized-as", help='round-2 mask label, e.g. "Member B"')
    append.add_argument("--provider")
    append.add_argument("--reasoning-method")
    append.add_argument("--skip-persona-memory", action="store_true")
    append.add_argument("--finish", action="store_true")
    append.set_defaults(func=cmd_append)

    imp = subparsers.add_parser("import", help="load a finished text meeting into the transcript")
    imp.add_argument("--file")
    imp.add_argument("--turns")
    imp.add_argument("--turns-file")
    imp.add_argument("--summary")
    imp.add_argument("--summary-file")
    imp.add_argument("--vote-rounds")
    imp.add_argument("--vote-rounds-file")
    imp.add_argument("--deliberation")
    imp.add_argument("--deliberation-file")
    imp.add_argument("--viewer-url", default="http://127.0.0.1:5175/")
    imp.set_defaults(func=cmd_import)

    memory = subparsers.add_parser("memory", help="append one entry to a persona's memory.md")
    memory.add_argument("--slug", required=True)
    memory.add_argument("--topic", required=True)
    memory.add_argument("--vote", default="")
    memory.add_argument("--stance", default="")
    memory.add_argument("--basis", default="")
    memory.add_argument("--risk", default="")
    memory.add_argument("--apply", action="store_true")
    memory.set_defaults(func=cmd_memory)

    compact = subparsers.add_parser("compact", help="enforce the bounded-memory policy")
    compact.add_argument("--slug", help="omit only when intentionally checking every persona")
    compact.add_argument("--keep", type=int, default=12)
    compact.add_argument("--max-bullets", type=int, default=24)
    compact.add_argument("--apply", action="store_true")
    compact.set_defaults(func=cmd_compact)

    ledger = subparsers.add_parser("ledger", help="record a verdict and check it when due")
    ledger.add_argument("action", choices=["open", "review", "list"])
    ledger.add_argument("--session", default="")
    ledger.add_argument("--problem", default="")
    ledger.add_argument("--recommendation", default="")
    ledger.add_argument("--prediction", default="")
    ledger.add_argument("--owner", default="~unknown")
    ledger.add_argument("--review-date", default="~unset")
    ledger.add_argument("--flip-evidence", default="")
    ledger.add_argument("--panel", default="", help="comma-separated seat ids")
    ledger.add_argument("--result", choices=list(LEDGER_RESULTS), default="pending")
    ledger.add_argument("--note", default="")
    ledger.add_argument("--force", action="store_true")
    ledger.set_defaults(func=cmd_ledger)

    validate = subparsers.add_parser("validate", help="validate transcripts against the schema")
    validate.add_argument("files", nargs="*", help="default: every JSON file under viewer/art/")
    validate.add_argument("--strict", action="store_true",
                          help="also enforce the current contract on pre-1.4.0 fixtures")
    validate.set_defaults(func=cmd_validate)

    serve = subparsers.add_parser("serve", help="serve the viewer and verify session identity")
    serve.add_argument("--port", type=int, default=5175)
    serve.add_argument("--wait", action="store_true", help="keep serving until interrupted")
    serve.set_defaults(func=cmd_serve)

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except ChamberError as error:
        print(f"chamber: {error}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as error:
        print(f"chamber: invalid JSON input — {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
