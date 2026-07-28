#!/usr/bin/env python3
"""Generate `roster/roster.json` — the one seat contract both libraries answer to.

The council protocol depends on per-seat metadata that the 260 imported
specialist cards never carried: an explicit `reasoningMethod` (DMAD method
diversity, arXiv:2410.12853), a `polarity` and paired opponents (the routing
algorithm's hard constraint that a polarity pair never shares a provider), and
a model tier. Without it the 260 seats would be unroutable and would silently
dilute the diversity guarantees the 18 lens seats were built to provide.

This script derives that metadata and writes it to `roster/roster.json`. It does
NOT edit the 260 source cards: those are third-party prompts, and the meeting
room's own rule is that learned material never gets written back into a source
role card. The generated file is the enrichment layer; the cards stay pristine.

Usage:
  build-roster.py            regenerate roster/roster.json and roster/AGENT_INDEX.md
  build-roster.py --check    verify the generated files are current and coherent
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:
    sys.exit("Error: PyYAML is required. Install it with: pip3 install --user pyyaml")

ROOT = Path(__file__).resolve().parent.parent
AGENTS_DIR = ROOT / "agents"
ROSTER_DIR = ROOT / "roster"
MANIFEST = ROSTER_DIR / "roles_manifest.json"
SPECIALISTS = ROSTER_DIR / "specialists"
NAMES_ZH = ROSTER_DIR / "names.zh.md"
PERSONAS = ROOT / "memory" / "personas"
OUT_ROSTER = ROSTER_DIR / "roster.json"
OUT_INDEX = ROSTER_DIR / "AGENT_INDEX.md"

ROSTER_VERSION = "1.0.0"
FRONTMATTER = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)

# --------------------------------------------------------------------------- #
# reasoning methods
# --------------------------------------------------------------------------- #

# Every division gets a base method describing how that discipline actually
# reasons — not what it produces. A division default is a floor, not a verdict:
# ROLE_METHODS below overrides it wherever a role's own workflow is sharper.
DIVISION_METHODS: dict[str, str] = {
    "academic": "framework-grounded-analysis",
    "design": "user-perception-modeling",
    "engineering": "failure-path-tracing",
    "finance": "unit-economics-modeling",
    "game-development": "playtest-loop-simulation",
    "marketing": "audience-response-modeling",
    "paid-media": "spend-response-attribution",
    "product": "tradeoff-commitment-analysis",
    "project-management": "dependency-critical-path",
    "sales": "objection-mapping",
    "spatial-computing": "embodied-constraint-analysis",
    "specialized": "domain-workflow-decomposition",
    "support": "incident-pattern-recall",
    "testing": "adversarial-case-generation",
}

# Slug/description keyword -> method. First match wins, so the list is ordered
# from most specific to most general.
ROLE_METHODS: list[tuple[str, str]] = [
    (r"compliance|legal|audit|privacy|regulat|policy-check", "regulatory-boundary-check"),
    (r"security|threat|pentest|vulnerab", "threat-surface-enumeration"),
    (r"sre|reliability|incident|on-?call|observab|uptime", "error-budget-accounting"),
    (r"\bqa\b|playtest|test|reality-checker|inspector", "adversarial-case-generation"),
    (r"orchestrat|workflow|automation|pipeline-arch", "process-state-machine-mapping"),
    (r"prompt|\bai-|ai-engineer|\bml\b|model-qa|llm", "empirical-model-probing"),
    (r"motion|animation|storyboard|video|clip|livestream", "motion-continuity-design"),
    (r"typograph|icon|poster|cover|logo|brand|identity", "visual-identity-consistency"),
    (r"form|empty-state|onboarding|navigation|responsive|mobile-web|interaction",
     "interaction-flow-mapping"),
    (r"designer|\bux\b|\bui\b|visual|typograph|layout|icon|brand", "user-perception-modeling"),
    (r"data|analytics|dashboard|metric|instrument|telemetry", "metric-instrumentation"),
    (r"growth|seo|acquisition|funnel|conversion|ads|campaign", "funnel-experiment-design"),
    (r"pricing|revenue|финанс|financial|fpa|margin|unit-econom", "unit-economics-modeling"),
    (r"architect|system-design|infrastructure", "structural-decomposition"),
    (r"research|ethnograph|interview|user-research", "evidence-gathering"),
    (r"analyst|forecast|valuation", "quantitative-decomposition"),
    (r"writer|copy|content|ghostwriter|announcement|narrative|story", "narrative-framing"),
    (r"support|success|knowledge-base|helpdesk|churn", "incident-pattern-recall"),
    (r"sales|outreach|pipeline|negotiat|objection", "objection-mapping"),
    (r"packaging|installer|release|deploy|build", "release-risk-sequencing"),
    (r"localiz|translat|i18n|accessib|inclusive", "audience-coverage-audit"),
    (r"sprint|roadmap|prioriti|shepherd|scrum|delivery", "dependency-critical-path"),
    (r"economy|balance|progression|monetization", "incentive-loop-balancing"),
    (r"level|encounter|quest|combat|narrative-design", "playtest-loop-simulation"),
]

# --------------------------------------------------------------------------- #
# tension axes and polarity
# --------------------------------------------------------------------------- #

METHOD_AXES: dict[str, str] = {
    "regulatory-boundary-check": "growth-vs-trust",
    "threat-surface-enumeration": "growth-vs-trust",
    "error-budget-accounting": "ship-vs-harden",
    "adversarial-case-generation": "ship-vs-harden",
    "release-risk-sequencing": "ship-vs-harden",
    "failure-path-tracing": "ship-vs-harden",
    "funnel-experiment-design": "growth-vs-trust",
    "spend-response-attribution": "spend-vs-margin",
    "unit-economics-modeling": "spend-vs-margin",
    "quantitative-decomposition": "spend-vs-margin",
    "user-perception-modeling": "expressive-vs-systematic",
    "narrative-framing": "expressive-vs-systematic",
    "playtest-loop-simulation": "expressive-vs-systematic",
    "incentive-loop-balancing": "expressive-vs-systematic",
    "structural-decomposition": "expressive-vs-systematic",
    "metric-instrumentation": "speed-vs-evidence",
    "evidence-gathering": "speed-vs-evidence",
    "framework-grounded-analysis": "speed-vs-evidence",
    "tradeoff-commitment-analysis": "speed-vs-evidence",
    "dependency-critical-path": "speed-vs-evidence",
    "empirical-model-probing": "capability-vs-safety",
    "process-state-machine-mapping": "structure-vs-emergence",
    "domain-workflow-decomposition": "structure-vs-emergence",
    "audience-response-modeling": "growth-vs-trust",
    "audience-coverage-audit": "growth-vs-trust",
    "objection-mapping": "growth-vs-trust",
    "incident-pattern-recall": "ship-vs-harden",
    "motion-continuity-design": "expressive-vs-systematic",
    "visual-identity-consistency": "expressive-vs-systematic",
    "interaction-flow-mapping": "expressive-vs-systematic",
    "embodied-constraint-analysis": "expressive-vs-systematic",
}

METHOD_POLARITY: dict[str, str] = {
    "regulatory-boundary-check": "Where does this stop being allowed?",
    "threat-surface-enumeration": "Assume it is already being attacked",
    "error-budget-accounting": "Reliability is a budget, not a wish",
    "adversarial-case-generation": "Find the input that breaks it",
    "release-risk-sequencing": "Ship order decides blast radius",
    "failure-path-tracing": "Follow the failure, not the happy path",
    "funnel-experiment-design": "Nothing is true until the funnel moves",
    "spend-response-attribution": "Attribute the spend or stop spending",
    "unit-economics-modeling": "Per-unit truth beats aggregate optimism",
    "quantitative-decomposition": "Break the number into its causes",
    "user-perception-modeling": "The user's read is the real spec",
    "narrative-framing": "Framing decides what people hear",
    "playtest-loop-simulation": "The loop is the product",
    "incentive-loop-balancing": "Balance the incentive, not the number",
    "structural-decomposition": "Structure now or debt forever",
    "metric-instrumentation": "If it is not measured it did not happen",
    "evidence-gathering": "Go look before deciding",
    "framework-grounded-analysis": "Ground it in an established frame",
    "tradeoff-commitment-analysis": "Name what you are giving up",
    "dependency-critical-path": "The critical path is the schedule",
    "empirical-model-probing": "Probe the model, do not trust the claim",
    "process-state-machine-mapping": "Make the flow a state machine",
    "domain-workflow-decomposition": "Decompose to the real work steps",
    "audience-response-modeling": "Predict how the audience reacts",
    "audience-coverage-audit": "Who does this leave out?",
    "objection-mapping": "Answer the objection they have not voiced",
    "incident-pattern-recall": "We have seen this failure before",
    "motion-continuity-design": "Motion must carry meaning, not decoration",
    "visual-identity-consistency": "Consistency is the identity",
    "interaction-flow-mapping": "Map the flow before styling it",
    "embodied-constraint-analysis": "The body and the space are constraints",
}

# Cross-division opponents, curated. These are the disagreements worth staging:
# each pair genuinely wants different outcomes, so seating both keeps a panel
# from agreeing its way past a real tension. Every slug is validated at build
# time — a typo here would silently drop a routing constraint.
CURATED_PAIRS: list[tuple[str, str]] = [
    ("marketing-growth-hacker", "compliance-auditor"),
    ("marketing-growth-hacker", "engineering-sre"),
    ("product-sprint-prioritizer", "engineering-sre"),
    ("product-sprint-prioritizer", "testing-reality-checker"),
    ("engineering-rapid-prototyper", "testing-reality-checker"),
    ("engineering-frontend-developer", "visual-qa-inspector"),
    ("marketing-content-creator", "support-legal-compliance-checker"),
    ("sales-outreach", "support-legal-compliance-checker"),
    ("design-whimsy-injector", "design-system-architect"),
    ("design-visual-storyteller", "testing-evidence-collector"),
    ("finance-financial-analyst", "marketing-carousel-growth-engine"),
    ("agents-orchestrator", "testing-evidence-collector"),
    ("specialized-workflow-architect", "engineering-senior-developer"),
    ("engineering-ai-engineer", "specialized-model-qa"),
    ("prompt-pack-designer", "specialized-model-qa"),
    ("level-designer", "game-qa-playtester"),
    ("game-economy-designer", "game-qa-playtester"),
    ("academic-psychologist", "testing-reality-checker"),
    ("academic-narratologist", "product-manager"),
    ("design-ux-researcher", "product-manager"),
    ("installer-packaging-engineer", "engineering-sre"),
    ("demo-script-producer", "testing-evidence-collector"),
    ("community-announcement-writer", "support-legal-compliance-checker"),
    ("landing-page-architect", "design-ux-researcher"),
    ("marketing-seo-specialist", "engineering-frontend-developer"),
    ("cli-tool-engineer", "design-ux-architect"),
    ("browser-automation-builder", "compliance-auditor"),
    ("dashboard-builder", "data-visualization-designer"),
    ("engineering-backend-architect", "engineering-rapid-prototyper"),
    ("project-management-project-shepherd", "engineering-senior-developer"),
]

# Lens seats and domain seats that argue the same axis from opposite ends. This
# is the fusion's point of contact: a tail-risk instrument opposite an SRE is a
# pairing neither library could have produced alone.
CROSS_LIBRARY_PAIRS: list[tuple[str, str]] = [
    ("council-taleb", "engineering-sre"),
    ("council-taleb", "marketing-growth-hacker"),
    ("council-torvalds", "design-system-architect"),
    ("council-torvalds", "project-management-project-shepherd"),
    ("council-rams", "engineering-frontend-developer"),
    ("council-kahneman", "marketing-growth-hacker"),
    ("council-meadows", "product-sprint-prioritizer"),
    ("council-munger", "finance-financial-analyst"),
    ("council-machiavelli", "compliance-auditor"),
    ("council-sutskever", "engineering-ai-engineer"),
    ("council-karpathy", "specialized-model-qa"),
    ("council-socrates", "product-manager"),
    ("council-ada", "prompt-pack-designer"),
    ("council-musashi", "installer-packaging-engineer"),
    ("council-lao-tzu", "specialized-workflow-architect"),
]

TOPIC_STOPWORDS = {"the", "and", "for", "with", "that", "who", "expert", "specialist",
                   "builds", "designs", "creates", "expert in", "use", "when", "users",
                   "ask", "codex", "make", "design", "script", "automate", "package",
                   "review", "this", "deliverable", "type", "into", "from", "their"}


# --------------------------------------------------------------------------- #
# helpers
# --------------------------------------------------------------------------- #

def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig") if path.exists() else ""


def parse_frontmatter(text: str) -> dict[str, Any]:
    match = FRONTMATTER.match(text)
    if not match:
        return {}
    try:
        return yaml.safe_load(match.group(1)) or {}
    except yaml.YAMLError:
        # A handful of imported cards carry unquoted `#RRGGBB` colours, which
        # YAML reads as a comment. Their frontmatter is not worth failing over.
        return {}


def load_zh_names() -> dict[str, str]:
    mapping: dict[str, str] = {}
    row = re.compile(r"^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|$")
    for line in read_text(NAMES_ZH).splitlines():
        match = row.match(line.strip())
        if not match:
            continue
        division, name, zh = (g.strip() for g in match.groups())
        if division in (":---", "分组") or name in (":---", "原名"):
            continue
        mapping[f"{division}|{name}"] = zh
    return mapping


def pick_method(slug: str, division: str, description: str) -> str:
    """Slug first, description only as a fallback.

    The slug is a curated identifier; the description is prose. Matching both at
    once let generic words ("data-driven", "scenario analysis") collapse a
    financial analyst, a growth hacker and a dashboard builder into one method —
    which is precisely the monoculture the method-diversity constraint exists to
    prevent.
    """
    for pattern, method in ROLE_METHODS:
        if re.search(pattern, slug.lower()):
            return method
    for pattern, method in ROLE_METHODS:
        if re.search(pattern, description.lower()):
            return method
    return DIVISION_METHODS.get(division, "domain-workflow-decomposition")


def harvest_topics(name: str, slug: str, description: str) -> list[str]:
    words = re.findall(r"[a-z][a-z0-9-]{2,}", f"{name} {slug} {description}".lower())
    topics: list[str] = []
    for word in words:
        if word in TOPIC_STOPWORDS or word in topics:
            continue
        topics.append(word)
        if len(topics) >= 12:
            break
    return topics


def persona_path(slug: str, division: str) -> str:
    candidate = PERSONAS / division / slug
    return str(candidate.relative_to(ROOT)) if candidate.exists() else ""


# --------------------------------------------------------------------------- #
# seat builders
# --------------------------------------------------------------------------- #

def build_lens_seats(zh_names: dict[str, str]) -> list[dict[str, Any]]:
    seats: list[dict[str, Any]] = []
    for path in sorted(AGENTS_DIR.glob("council-*.md")):
        frontmatter = parse_frontmatter(read_text(path))
        if not frontmatter:
            raise SystemExit(f"lens seat has unreadable frontmatter: {path}")
        council = frontmatter.get("council", {}) or {}
        seat_id = str(frontmatter.get("name", path.stem))
        short = seat_id.removeprefix("council-")
        method = str(council.get("reasoning_method", ""))
        if not method:
            raise SystemExit(f"lens seat {seat_id} is missing council.reasoning_method — "
                             "the protocol's method-diversity constraint depends on it")
        seats.append({
            "id": seat_id,
            "seatClass": "lens",
            "name": str(council.get("figure", short.title())),
            "displayNameZh": zh_names.get(f"lens|{council.get('figure', '')}", ""),
            "figure": str(council.get("figure", "")),
            "division": "lens",
            "domain": str(council.get("domain", "")),
            "description": str(frontmatter.get("description", "")),
            "promptPath": str(path.relative_to(ROOT)),
            "memoryPath": persona_path(seat_id, "lens"),
            "reasoningMethod": method,
            "polarity": str(council.get("polarity", "")),
            "tensionAxis": LENS_AXES.get(short, "speed-vs-evidence"),
            "polarityPairs": [f"council-{p}" for p in council.get("polarity_pairs", []) or []],
            "triads": list(council.get("triads", []) or []),
            "duoKeywords": list(council.get("duo_keywords", []) or []),
            "topics": list(council.get("duo_keywords", []) or []) +
                      harvest_topics(short, seat_id, str(council.get("domain", ""))),
            "profiles": list(council.get("profiles", []) or []),
            "providerAffinity": list(council.get("provider_affinity", []) or []),
            "modelTier": "high" if frontmatter.get("model") == "opus" else "mid",
            "color": str(frontmatter.get("color", "")),
            "emoji": "",
        })
    return seats


LENS_AXES: dict[str, str] = {
    "aristotle": "structure-vs-emergence", "lao-tzu": "structure-vs-emergence",
    "socrates": "speed-vs-evidence", "feynman": "speed-vs-evidence",
    "sun-tzu": "growth-vs-trust", "aurelius": "growth-vs-trust",
    "ada": "expressive-vs-systematic", "machiavelli": "growth-vs-trust",
    "torvalds": "ship-vs-harden", "musashi": "ship-vs-harden",
    "watts": "structure-vs-emergence", "karpathy": "capability-vs-safety",
    "sutskever": "capability-vs-safety", "kahneman": "speed-vs-evidence",
    "meadows": "structure-vs-emergence", "munger": "spend-vs-margin",
    "taleb": "certainty-vs-tail", "rams": "expressive-vs-systematic",
}


def build_domain_seats(manifest: dict[str, Any], zh_names: dict[str, str]) -> list[dict[str, Any]]:
    seats: list[dict[str, Any]] = []
    for role in manifest["roles"]:
        slug, division = str(role["slug"]), str(role["division"])
        name, description = str(role["name"]), str(role.get("description", ""))
        card = SPECIALISTS / division / f"{slug}.md"
        card_meta = parse_frontmatter(read_text(card)) if card.exists() else {}
        method = pick_method(slug, division, description)
        seats.append({
            "id": slug,
            "seatClass": "domain",
            "name": name,
            "displayNameZh": zh_names.get(f"{division}|{name}", ""),
            "division": division,
            "domain": description.split("—")[0].strip()[:120],
            "description": description,
            "promptPath": str(card.relative_to(ROOT)) if card.exists() else "",
            "memoryPath": persona_path(slug, division),
            "reasoningMethod": method,
            "polarity": METHOD_POLARITY.get(method, "Speak from this discipline's judgment"),
            "tensionAxis": METHOD_AXES.get(method, "speed-vs-evidence"),
            "polarityPairs": [],
            "triads": [],
            "duoKeywords": [],
            "topics": harvest_topics(name, slug, description),
            "profiles": ["chamber"],
            # Domain seats inherit the council's provider preference order but
            # default to the mid tier: a ten-seat chamber on high-tier models
            # would cost more than the decision it is informing.
            "providerAffinity": ["anthropic", "openai", "google", "cursor_cli", "nvidia_nim", "ollama"],
            "modelTier": "mid",
            "color": str(card_meta.get("color", role.get("color", ""))),
            "emoji": str(card_meta.get("emoji", "")),
        })
    return seats


def apply_pairs(seats: list[dict[str, Any]]) -> list[list[str]]:
    by_id = {seat["id"]: seat for seat in seats}
    pairs: list[list[str]] = []

    for left, right in CURATED_PAIRS + CROSS_LIBRARY_PAIRS:
        missing = [slug for slug in (left, right) if slug not in by_id]
        if missing:
            raise SystemExit(f"polarity pair ({left}, {right}) references unknown seat(s): "
                             f"{', '.join(missing)} — fix the table, do not drop the constraint")
        for a, b in ((left, right), (right, left)):
            if b not in by_id[a]["polarityPairs"]:
                by_id[a]["polarityPairs"].append(b)
        if sorted([left, right]) not in [sorted(p) for p in pairs]:
            pairs.append([left, right])

    # Lens-to-lens pairs already live in the agent frontmatter.
    for seat in seats:
        if seat["seatClass"] == "lens":
            for other in seat["polarityPairs"]:
                if other in by_id and sorted([seat["id"], other]) not in [sorted(p) for p in pairs]:
                    pairs.append([seat["id"], other])
    return pairs


# --------------------------------------------------------------------------- #
# outputs
# --------------------------------------------------------------------------- #

def index_link(prompt_path: str) -> str:
    """Links are relative to roster/, where the index lives — not to the repo root."""
    if prompt_path.startswith("roster/"):
        return prompt_path[len("roster/"):]
    return f"../{prompt_path}"


def render_index(roster: dict[str, Any]) -> str:
    """Rebuild AGENT_INDEX.md.

    The inherited file shipped 260 rows of un-interpolated PowerShell
    (`$(@{name=...}.reference_path)`) in its Reference column — the generator
    had emitted the literal expression instead of its value.
    """
    sources = roster["sources"]["domain"]
    lines = [
        "# Chamber Roster Index",
        "",
        "Generated by `scripts/build-roster.py`. Do not edit by hand.",
        "",
        f"- Lens seats: {roster['counts']['lens']} (`agents/council-*.md`)",
        f"- Domain seats: {roster['counts']['domain']} (`roster/specialists/`)",
        f"- Domain source: {sources.get('source_repo', '?')} @ {sources.get('source_commit', '?')}",
        "",
        "## Lens seats",
        "",
        "| Seat | Figure | Domain | Reasoning method | Tension axis |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for seat in roster["seats"]:
        if seat["seatClass"] != "lens":
            continue
        lines.append(f"| [`{seat['id']}`]({index_link(seat['promptPath'])}) | {seat['figure']} | "
                     f"{seat['domain']} | `{seat['reasoningMethod']}` | {seat['tensionAxis']} |")

    by_division: dict[str, list[dict[str, Any]]] = {}
    for seat in roster["seats"]:
        if seat["seatClass"] == "domain":
            by_division.setdefault(seat["division"], []).append(seat)

    lines += ["", "## Domain seats", ""]
    for division in sorted(by_division):
        members = by_division[division]
        lines += [f"### {division} ({len(members)})", "",
                  "| Seat | 中文展示名 | Reasoning method | Use when |",
                  "| :--- | :--- | :--- | :--- |"]
        for seat in sorted(members, key=lambda s: s["id"]):
            description = seat["description"].replace("|", "\\|")
            if len(description) > 160:
                description = description[:157] + "..."
            lines.append(f"| [`{seat['id']}`]({index_link(seat['promptPath'])}) | "
                         f"{seat['displayNameZh'] or '—'} | `{seat['reasoningMethod']}` | "
                         f"{description} |")
        lines.append("")
    return "\n".join(lines) + "\n"


def build() -> dict[str, Any]:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8-sig"))
    zh_names = load_zh_names()

    lens = build_lens_seats(zh_names)
    domain = build_domain_seats(manifest, zh_names)
    seats = lens + domain
    pairs = apply_pairs(seats)

    methods: dict[str, list[str]] = {}
    for seat in seats:
        methods.setdefault(seat["reasoningMethod"], []).append(seat["id"])

    return {
        "version": ROSTER_VERSION,
        "generatedBy": "scripts/build-roster.py",
        "generatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "sources": {
            "lens": {"path": "agents/", "count": len(lens)},
            "domain": {
                "source_repo": manifest.get("source_repo", ""),
                "source_commit": manifest.get("source_commit", ""),
                "generated_at": manifest.get("generated_at", ""),
                "role_count": manifest.get("role_count", len(domain)),
            },
        },
        "counts": {"lens": len(lens), "domain": len(domain), "total": len(seats)},
        "reasoningMethods": {k: sorted(v) for k, v in sorted(methods.items())},
        "polarityPairs": sorted(pairs),
        "seats": seats,
    }


TEMPLATES = {
    "profile.md": "PROFILE_TEMPLATE.md",
    "knowledge.md": "KNOWLEDGE_TEMPLATE.md",
    "memory.md": "MEMORY_TEMPLATE.md",
    "memory_summary.md": "MEMORY_SUMMARY_TEMPLATE.md",
}


def init_lens_memory(roster: dict[str, Any]) -> list[str]:
    """Give the 18 lens seats the same persona store the 260 domain seats have.

    Until now the council had no memory at all: every session started cold, and
    the outcome ledger the README promised had nowhere to live. Reusing the
    meeting room's four-file store — rather than inventing a second memory
    model — is what makes a lens seat and a domain seat interchangeable to the
    protocol.
    """
    template_dir = ROOT / "memory" / "templates"
    created: list[str] = []
    for seat in roster["seats"]:
        if seat["seatClass"] != "lens":
            continue
        store = PERSONAS / "lens" / seat["id"]
        store.mkdir(parents=True, exist_ok=True)
        for filename, template in TEMPLATES.items():
            target = store / filename
            if target.exists():
                continue
            body = (template_dir / template).read_text(encoding="utf-8-sig")
            for token, value in (
                ("{{name}}", f"{seat['figure']} ({seat['domain']})"),
                ("{{slug}}", seat["id"]),
                ("{{division}}", "lens"),
                ("{{role_path}}", f"../../../../{seat['promptPath']}"),
                ("{{description}}", seat["description"]),
                ("{{generated_at}}", roster["generatedAt"]),
            ):
                body = body.replace(token, value)
            target.write_text(body, encoding="utf-8")
            created.append(str(target.relative_to(ROOT)))
    return created


def write_outputs(roster: dict[str, Any]) -> None:
    OUT_ROSTER.write_text(json.dumps(roster, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    OUT_INDEX.write_text(render_index(roster), encoding="utf-8")


def check(roster: dict[str, Any]) -> int:
    """Verify the committed outputs are current and the roster is coherent."""
    failures: list[str] = []

    def substantive(text: str) -> list[str]:
        # `generatedAt` is today's date, so comparing it would make --check fail
        # every day after a regeneration for no reason at all. Drift in the
        # roster itself still fails; a fresh calendar does not.
        return [ln for ln in text.splitlines() if '"generatedAt"' not in ln]

    for path, expected in ((OUT_ROSTER, json.dumps(roster, ensure_ascii=False, indent=2) + "\n"),
                           (OUT_INDEX, render_index(roster))):
        if not path.exists():
            failures.append(f"{path.relative_to(ROOT)} is missing — run build-roster.py")
        elif substantive(path.read_text(encoding="utf-8")) != substantive(expected):
            failures.append(f"{path.relative_to(ROOT)} is stale — run build-roster.py")

    if roster["counts"]["lens"] != 18:
        failures.append(f"expected 18 lens seats, found {roster['counts']['lens']}")
    if roster["counts"]["domain"] != roster["sources"]["domain"]["role_count"]:
        failures.append("domain seat count does not match the manifest role_count")

    for seat in roster["seats"]:
        if not seat["reasoningMethod"]:
            failures.append(f"{seat['id']}: missing reasoningMethod")
        if not seat["polarity"]:
            failures.append(f"{seat['id']}: missing polarity")
        if seat["promptPath"] and not (ROOT / seat["promptPath"]).exists():
            failures.append(f"{seat['id']}: promptPath does not exist ({seat['promptPath']})")

    # The protocol constraint is panel-local method uniqueness. Verify it holds
    # for every curated triad — if a shipped triad already collides, STEP 0's
    # substitution rule would fire on a stock panel, which means the triad is
    # wrong rather than the rule.
    by_id = {seat["id"]: seat for seat in roster["seats"]}
    triads: dict[str, list[str]] = {}
    for seat in roster["seats"]:
        for triad in seat["triads"]:
            triads.setdefault(triad, []).append(seat["id"])
    for name, members in sorted(triads.items()):
        methods = [by_id[m]["reasoningMethod"] for m in members]
        if len(methods) != len(set(methods)):
            failures.append(f"triad '{name}' has duplicate reasoning methods: {members}")

    for left, right in roster["polarityPairs"]:
        if left not in by_id or right not in by_id:
            failures.append(f"polarity pair references unknown seat: {left}/{right}")
        elif by_id[left]["tensionAxis"] == by_id[right]["tensionAxis"] and \
                by_id[left]["reasoningMethod"] == by_id[right]["reasoningMethod"]:
            failures.append(f"polarity pair {left}/{right} shares both axis and method — "
                            "it stages no disagreement")

    for failure in failures:
        print(f"[FAIL] {failure}")
    if not failures:
        print(f"[PASS] roster is current and coherent "
              f"({roster['counts']['total']} seats, "
              f"{len(roster['reasoningMethods'])} distinct reasoning methods, "
              f"{len(roster['polarityPairs'])} polarity pairs)")
    return 1 if failures else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true",
                        help="verify the committed outputs are current instead of rewriting them")
    args = parser.parse_args()

    roster = build()
    if args.check:
        return check(roster)

    created = init_lens_memory(roster)
    if created:
        # memoryPath is resolved during build, so a first run that creates the
        # stores must rebuild to record them.
        roster = build()
        print(f"lens persona stores: created {len(created)} files")
    write_outputs(roster)
    print(f"roster: {roster['counts']['lens']} lens + {roster['counts']['domain']} domain "
          f"= {roster['counts']['total']} seats")
    print(f"methods: {len(roster['reasoningMethods'])} distinct")
    print(f"polarity pairs: {len(roster['polarityPairs'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
