# Council of High Intelligence

<p align="center">
  <img src="assets/header.jpeg" alt="Council of High Intelligence" width="800">
</p>

<p align="center">
  Structured multi-perspective deliberation for decisions that deserve more than one reasoning path.<br>
  <b>278 seats: 18 analytical lenses and 260 domain specialists, under one protocol.</b>
</p>

<p align="center">
  <a href="https://github.com/0xNyk/council-of-high-intelligence/actions/workflows/lint.yml"><img src="https://github.com/0xNyk/council-of-high-intelligence/actions/workflows/lint.yml/badge.svg" alt="Lint"></a>
  <a href="https://github.com/0xNyk/council-of-high-intelligence/releases"><img src="https://img.shields.io/github/v/release/0xNyk/council-of-high-intelligence" alt="Release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="License"></a>
</p>

<p align="center">
  Claude Code · Codex · Gemini CLI · OpenCode
</p>

The council assigns a hard question to deliberately different analytical personas, keeps
their first positions independent, forces direct disagreement, and returns a verdict that
preserves unresolved questions, dissent, kill criteria, and the next concrete action.

A panel is drawn from two kinds of seat. **Lens seats** — Socrates, Taleb, Rams — supply
*how to think*: a grounding protocol, an explicit reasoning method, and known blind spots.
**Domain seats** — an SRE, a compliance auditor, a growth hacker — supply *what is known*
inside one discipline. A lens seat can tell you a position is fragile but not what the SLO
should be; a domain seat can tell you the error budget but not that you are optimising for
the average in a fat-tailed domain. Seating both is the point.

## Try a council

Claude Code users can install the plugin directly:

```text
/plugin marketplace add 0xNyk/council-of-high-intelligence
/plugin install council@council-of-high-intelligence
```

Then convene the full council, a faster panel, or a two-member dialectic:

```text
/council Should we open-source our agent framework?
/council --quick Should we add caching here?
/council --duo Should we use microservices or a monolith?
```

For Codex, Gemini CLI, or OpenCode, clone once and use the matching installer flag:

```bash
git clone https://github.com/0xNyk/council-of-high-intelligence.git
cd council-of-high-intelligence

./install.sh --codex-only
./install.sh --gemini-only
./install.sh --opencode-only
```

Restart the target client after installation. The command remains `/council` on every
supported host.

## Use it for the decision boundary

Good council questions have material downside, competing values, incomplete evidence, or
an irreversible choice. Write down the decision, constraints, evidence, reversibility, and
deadline before adding personas.

![Decision field notes](assets/decision-field-notes.jpeg)

The field notes distinguish facts from inference, assumptions, and unknowns. They also make
it harder to use a long deliberation as decoration for a decision already made.

### When to use something smaller

- Use a direct answer or primary documentation for factual lookups.
- Run an experiment when the choice is cheap and reversible.
- Use `--quick` when cross-examination will not change the outcome.
- Use `--duo` when one tension matters more than broad coverage.
- Do not convene a council to manufacture support for a preferred answer.

## Choose a mode

| Mode | Shape | Use it when |
|---|---|---|
| Full | Independent analysis, cross-examination, final stance, synthesis | Stakes are high and competing frames need contact |
| Quick | Restate, rapid analysis, final positions | The decision needs breadth but not a full adversarial round |
| Duo | Opening positions, direct response, final statements | One polarity defines the decision |

![Council mode selector](assets/mode-selector.jpeg)

```text
/council --full What is the right pricing model?
/council --quick --triad shipping Should we release today?
/council --duo --members torvalds,ada Is this abstraction worth it?
```

Named triads select three relevant lenses without assembling the whole council:

```text
/council --triad strategy Where is our defensible advantage?
/council --triad risk What could make this launch irreversible?
/council --triad ai-product Which capability belongs in the product?
```

Available domains include `architecture`, `strategy`, `ethics`, `debugging`, `risk`,
`shipping`, `product`, `founder`, `ai`, `ai-product`, `ai-safety`, `decision`, `systems`,
`uncertainty`, `design`, `economics`, and `bias`. The canonical routing table lives in
[`SKILL.md`](SKILL.md).

## What the protocol protects

The full protocol has a fixed round budget. Members first restate the problem, analyze
blind, cross-examine other positions, declare a final stance, and then enter synthesis.
Enforcement checks look for premature agreement, repeated claims, missing dissent, and
unsupported confidence.

![Verdict blueprint](assets/verdict-blueprint.jpeg)

Verdicts lead with what remains unresolved. A recommendation is paired with acceptable
compromises, kill criteria, and one concrete next step. When the weighted tally remains
split, the result returns that split to the user instead of turning it into prose consensus.

Evidence labels separate:

- `FACT`: directly supported by supplied or retrieved evidence;
- `INFERENCE`: follows from evidence but is not directly observed;
- `ASSUMPTION`: required for the argument and still unverified;
- `UNKNOWN`: missing information that could change the decision.

## Track the outcome

A verdict is useful only if it can be checked later. Before acting, record the prediction,
owner, review date, and evidence that would change the recommendation. At the checkpoint,
mark the result confirmed, revised, reversed, or inconclusive instead of rewriting the
original rationale.

![Council outcome ledger](assets/outcome-ledger.jpeg)

## The 18 lenses

Members are analytical instruments, not impersonation claims. Each persona has a grounding
protocol, a method, known blind spots, and a structured response contract.

![Council panel composition](assets/panel-composition.jpeg)

| Member | Primary lens | Useful counterweight |
|---|---|---|
| Aristotle | Categories and structure | Lao Tzu on emergence and excess structure |
| Socrates | Assumption destruction | Feynman on reconstruction from first principles |
| Sun Tzu | Terrain and adversarial strategy | Aurelius on internal control and moral cost |
| Ada Lovelace | Formal systems and abstraction | Machiavelli on incentives and informal power |
| Marcus Aurelius | Resilience and moral clarity | Sun Tzu on external competition |
| Machiavelli | Power and incentives | Ada on formal consistency |
| Lao Tzu | Non-action and emergence | Aristotle on explicit categories |
| Richard Feynman | Explanation and empirical debugging | Socrates on the premise itself |
| Linus Torvalds | Shipping and maintainability | Meadows on system-level consequences |
| Miyamoto Musashi | Timing and decisive action | Torvalds on acting before the ideal moment |
| Alan Watts | Reframing and false problems | Torvalds on concrete implementation |
| Andrej Karpathy | Empirical ML behavior | Sutskever on frontier risk |
| Ilya Sutskever | Scaling and AI safety | Karpathy on observation and iteration |
| Daniel Kahneman | Cognitive bias | Feynman on explicit causal reasoning |
| Donella Meadows | Feedback loops and high-impact interventions | Torvalds on local fixes |
| Charlie Munger | Inversion and model lattices | Aristotle on single-system classification |
| Nassim Taleb | Tail risk and fragility | Karpathy on smooth empirical trends |
| Dieter Rams | User clarity and restraint | Ada on what can be formalized |

The repository stores each member contract under [`agents/`](agents/). Custom panels can
use `--members`, named triads, or the `classic`, `exploration-orthogonal`, and
`execution-lean` profiles documented in [`SKILL.md`](SKILL.md).

## Run a meeting

Chamber and jury modes seat domain specialists alongside the lenses and, optionally, play
the meeting in a 2D viewer. They answer to Chinese triggers too — 会议室, 开会, 专家团,
陪审团, 12怒汉, 方案PK — so the meeting-room vocabulary reaches the same engine.

```text
/council --mode chamber 我们该不该把 agent 框架开源
/council --mode jury --seats engineering-sre,compliance-auditor --lens taleb 方案 A 还是方案 B
/council --mode chamber --viewer Should we open-source the agent framework?
```

![Chamber transcript](docs/images/fusion-transcript.png)

Three things in that transcript exist only because both libraries are in one panel: 塔勒布
(a lens seat) argues tail risk beside an SRE arguing error budgets and an auditor arguing
licence provenance; each turn carries its evidence label; and the cross-examination round
shows `Member B` / `Member C` rather than names, because identity was masked from the panel
and the transcript must not leak what the panel was not allowed to see.

Jury mode ends on a confidence-weighted tally — an option wins at two-thirds of the panel's
base weight — rather than looping until everyone agrees. Unanimity has no bound: one
genuine dissenter means it never terminates, and the only ways out are exhausting the user
or quietly discarding the dissent.

## Design the interface

`docs/design/` holds a high-fidelity UI prompt per screen — convene, stage, transcript,
weighted tally, jury flow, verdict, roster, ledger — each independently pasteable, each
carrying real data from `fixtures.md` rather than placeholders. Regenerate that data with
`python3 scripts/build-design-fixtures.py` whenever the roster changes.

## Memory and the outcome ledger

Seats carry memory between sessions. Each has a `profile.md`, `knowledge.md`, `memory.md`
and a compacted `memory_summary.md`; the coordinator loads the stable parts before Round 1
and writes one entry back afterwards. Stores are context, never a phrase bank — they change
how a seat judges, they are not quoted into arguments.

Every verdict opens a ledger entry recording the prediction, the owner, the review date and
the evidence that would flip the recommendation — written **before** the outcome is known.

```bash
python3 runtime/chamber.py ledger review --session <id> --result confirmed --note "…"
```

The result is pushed into each panel seat's memory, so the same seats carry it into the next
session. Never edit a past prediction to match what happened: a ledger that agrees with
hindsight measures nothing.

## Multi-provider routing

The detection script checks which supported providers are available, then the coordinator
distributes seats across them. Polarity pairs are separated when possible so a single model
family does not play both sides of a disagreement.

![Council provider routing](assets/provider-routing.jpeg)

| Provider path | Detection |
|---|---|
| Native host subagents | Available through the active supported client |
| OpenAI | `codex` executable |
| Google | `gemini` executable |
| Ollama | `ollama` executable |
| NVIDIA NIM | `NVIDIA_API_KEY` |
| Cursor | `cursor-agent` executable or configured login |

Preview routing without running a council:

```text
/council --dry-route --triad decision Should we accept this acquisition offer?
```

Use `--no-auto-route` to keep native-host defaults. Use `--models <path>` with a copy of
[`configs/provider-model-slots.example.yaml`](configs/provider-model-slots.example.yaml)
for an explicit seat map. Provider failure is reported before the seat falls back to the
native host.

## Installation reference

```bash
./install.sh                         # Claude Code
./install.sh --codex                 # Claude Code + Codex
./install.sh --codex-only            # Codex only
./install.sh --gemini                # Claude Code + Gemini CLI
./install.sh --gemini-only           # Gemini CLI only
./install.sh --opencode              # Claude Code + OpenCode
./install.sh --opencode-only         # OpenCode only
./install.sh --copy-configs          # Include provider-routing templates
./install.sh --with-specialists      # Add the 260 domain seats + memory layer (~3 MB)
./install.sh --with-viewer           # Add the meeting viewer + art assets (~9 MB)
./install.sh --dry-run               # Preview writes
```

`--with-specialists` and `--with-viewer` are opt-in. Without them the engine runs on the
18 lens seats alone and the install stays around 1 MB.

Custom target directories are supported through `--claude-dir`, `--codex-dir`,
`--gemini-dir`, and `--opencode-dir`. Run `./install.sh --help` for the current contract.

## Verify the checkout

```bash
./scripts/council-simulation-checklist.sh
python3 scripts/build-roster.py --check
python3 runtime/chamber.py validate
./demos/fusion-chamber-demo.sh
```

The checklist validates persona structure, host-protocol parity across all four hosts,
routing configuration, execution checkpoints, verdict fields, installer behavior, roster
currency and coherence, the transcript contract, and the runtime's refusal of legacy
vote-round fields. `build-roster.py --check` additionally rejects a polarity pair whose
two seats reason identically — a pair that stages no disagreement is worse than no pair.

Use the [demo session pack](demos/session-pack.md) for full, quick, and duo modes, and
`demos/fusion-chamber-demo.sh` for a chamber and jury run end to end.

## Repository map

```text
SKILL.md                    canonical coordinator protocol
SKILL.{codex,gemini,opencode}.md   host mirrors, parity enforced by the checklist
agents/                     18 lens seats — grounded persona contracts
roster/                     the 278-seat contract
  roster.json                 generated seat metadata for both classes
  specialists/                260 domain seat role cards
  OUTPUT_CONTRACTS.md         round formats injected into domain-seat prompts
  names.zh.md                 Chinese display names
  deliverable-presets.md      deliverable → seat routing
  dialogue-rules.md           turn discipline for chamber and jury modes
memory/                     persona stores, per seat, plus the outcome ledger
runtime/chamber.py          meeting runtime: init, append, tally, ledger, serve
runtime/transcript.schema.json   the transcript contract the viewer reads
viewer/                     optional 2D meeting viewer
configs/                    provider and model-routing examples
demos/                      sample sessions, verdict template, acceptance run
scripts/                    roster builder, provider detection, validation
install.sh                  multi-host installer
```

Protocol changes start in `SKILL.md` and must remain behaviorally aligned with each host
mirror. See [CONTRIBUTING.md](CONTRIBUTING.md) for the required checks and review contract.
Security reports belong in [SECURITY.md](SECURITY.md), not a public issue.

## Project links

- [Release history](CHANGELOG.md)
- [Brand kit](assets/BRAND.md)
- [OSS profile](https://www.nyk.dev/oss/council-of-high-intelligence)
- [Sponsor ongoing maintenance](https://github.com/sponsors/0xNyk)
- [Maintainer: Nyk](https://nyk.dev) · [@nykdotdev](https://x.com/nykdotdev)
- [Issues](https://github.com/0xNyk/council-of-high-intelligence/issues)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/star-history-dark.svg">
    <img src="assets/star-history-light.svg" alt="Council of High Intelligence star history" width="600">
  </picture>
</p>

## License

[MIT](LICENSE) © 2026 [0xNyk](https://github.com/0xNyk)
