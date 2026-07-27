# Council of High Intelligence

One deliberation engine over 278 seats. The 18 lens seats supply *how to think*; the 260
domain seats supply *what is known*. Both answer to the same protocol and the same seat
contract, which is what lets them sit on one panel.

## Architecture

- `SKILL.md` — canonical coordinator protocol: execution sequence, modes, verdict templates. Feature changes land here first, then get mirrored.
- `SKILL.{codex,gemini,opencode}.md` — host mirrors. Parity is verified by the checklist, not by memory.
- `agents/council-*.md` — 18 lens seats with YAML frontmatter
- `roster/` — the 278-seat contract: generated `roster.json`, 260 `specialists/` role cards, `OUTPUT_CONTRACTS.md`, `names.zh.md`, `deliverable-presets.md`, `dialogue-rules.md`
- `memory/` — per-seat persona stores and the outcome ledger
- `runtime/chamber.py` — meeting runtime (init / append / tally / ledger / validate / serve)
- `runtime/legacy-powershell/` — frozen originals the Python port was derived from
- `viewer/` — optional 2D meeting viewer (React + art assets)
- `install.sh` — multi-host installer; `--with-specialists` / `--with-viewer` gate the heavy payloads
- `configs/`, `demos/`, `scripts/`

## Conventions

### Lens seat files (`agents/`)
- Section order: Identity → Grounding Protocol → Analytical Method → What You See → What You Miss → When Deliberating → Output Format (Council Round 2) → Output Format (Standalone)
- Grounding Protocol comes **immediately after Identity** — LLMs weight earlier instructions more heavily
- "What You See" and "What You Miss": ≤3 sentences each
- Grounding protocols use specific constraints ("maximum 2 analogies", "3-level depth limit"), not vague guidance
- Each seat's Round 2 "Disagree" prompt is tailored to its epistemic lens

### Domain seat files (`roster/specialists/`)
- **Never edit them.** They are imported third-party role cards; editing forks them from upstream permanently and breaks re-import.
- Protocol metadata goes in `roster/roster.json` via `scripts/build-roster.py`; round formats go in `roster/OUTPUT_CONTRACTS.md` and are injected at prompt time.
- Learned material goes to `memory/personas/`, never back into a role card.

### `SKILL.md`
- An **execution sequence** with numbered STEPs and `[CHECKPOINT]` / `[VERIFY]` markers
- Modes (`council`, `chamber`, `jury`, `quick`, `duo`) are presets over one sequence — they must not fork the protocol
- Reference tables (triads, profiles, polarity pairs, seat classes) sit below the execution sequence

### Roster
- Regenerate with `python3 scripts/build-roster.py` after adding or editing any seat; commit the output
- Method uniqueness is **panel-local**, not global — 278 seats cannot each reason differently, and DMAD does not require it
- A polarity pair must stage a real disagreement; `--check` rejects a pair whose seats share both tension axis and reasoning method

### Testing
Run all four after any change:

```bash
./scripts/council-simulation-checklist.sh
python3 scripts/build-roster.py --check
python3 runtime/chamber.py validate
./install.sh --dry-run                      # plus --codex / --gemini / --opencode as touched
```

- Changing a protocol feature in `SKILL.md` means mirroring it into **all three** host files (or documenting why a host is exempt) — the checklist verifies parity
- Test at least one mode after protocol changes; `demos/fusion-chamber-demo.sh` covers chamber and jury end to end
- The transcript contract is load-bearing: the viewer and the frozen PowerShell scripts both read it. Changes must be additive and must keep `chamber.py validate` green.

### Style
- Keep prompts tight — no filler sentences
- The nameplate-swap test applies to documentation too: if a sentence would read the same in any other project, it is not saying anything
