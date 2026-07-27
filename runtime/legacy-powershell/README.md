# Legacy PowerShell runtime (frozen)

These are the original meeting-room scripts. `runtime/chamber.py` is the
supported runtime; everything here is kept for two reasons only:

1. **Auditability.** The Python port was derived from these scripts. Keeping
   them in-tree, with their history intact, is what makes the port reviewable —
   you can diff intent against the source rather than take it on trust.
2. **Codex Desktop transition.** The `meeting-room` repository still ships this
   runtime unchanged for users on the old install path.

Do not add features here. Protocol changes land in `SKILL.md` and `chamber.py`.

## What changed when they moved

The scripts were written for the standalone meeting-room layout and hardcoded
Windows path separators, which meant they could not run on macOS or Linux even
under `pwsh`. Two mechanical repairs were applied so they still resolve inside
this repository:

- Path literals now use `/` and point at the fused layout
  (`roster/specialists`, `memory/personas`, `viewer/art`, …).
- `$SkillRoot` resolves two levels up instead of one, because the scripts moved
  from `<root>/scripts` and `<root>/runtime` into `<root>/runtime/legacy-powershell`.

No behavior was changed. They are otherwise byte-for-byte the originals.

## Mapping to `chamber.py`

| Legacy script | Replacement |
| :--- | :--- |
| `initialize_live_meeting.ps1` | `chamber.py init` |
| `build_meeting_authoring_context.ps1` | `chamber.py context` |
| `set_live_meeting_thinking.ps1` | `chamber.py thinking` |
| `append_live_meeting_turn.ps1` | `chamber.py append` |
| `append_meeting_persona_memory.ps1` | `chamber.py memory` |
| `import_text_meeting_result.ps1` | `chamber.py import` |
| `compact_persona_memory.ps1` | `chamber.py compact` |
| `start_visual_meeting.ps1`, `start_expert_panel_meeting.ps1` | `chamber.py serve` |
| `test_meeting_trigger_contract.ps1` | `scripts/council-simulation-checklist.sh` |
| `new_visual_meeting_session.ps1`, `run_live_meeting.ps1`, `new_live_jury_demo_session.ps1`, `click_latest_meeting_link.ps1` | not ported — developer-only smoke paths the original SKILL.md already forbade on the user-facing route |
| `init_persona_stores.ps1`, `generate_role_expression_profiles.ps1` | `scripts/build-roster.py` |

## On output parity

`chamber.py` reproduces the **structure** of what these scripts wrote, not their
bytes. PowerShell's `ConvertTo-Json` and Python's `json.dumps` differ in
whitespace and escaping, so a raw byte comparison would fail on formatting alone
and tell you nothing. What matters — and what the checklist enforces via
`chamber.py validate` — is that both write the same schema 1.4.0 shape, so the
viewer cannot tell which produced a given transcript.

The committed `viewer/art/meeting-runtime.json` was produced by these scripts.
`chamber.py init` writes a strict superset of its structure: no inherited field
is dropped, and the only additions are the optional `protocol` block and
`endedAt`.
