# Outcome ledger

One file per session, written by `chamber.py ledger open` when a verdict is
issued and updated by `chamber.py ledger review` at the checkpoint.

A verdict nobody revisits is a story, not a decision. The ledger records the
prediction, the owner, the review date and the evidence that would flip the
recommendation **before** the outcome is known, so hindsight cannot quietly
rewrite any of them. On review the outcome is marked `confirmed`, `revised`,
`reversed` or `inconclusive` and pushed into each panel seat's `memory.md`, so
the same seats carry it into the next session instead of starting cold.

Do not edit a past prediction to match what happened. A ledger that gets edited
to agree with the outcome measures nothing.

```bash
python3 runtime/chamber.py ledger open   --session <id> --problem "…" --prediction "…" \
                                         --owner <seat> --review-date YYYY-MM-DD \
                                         --flip-evidence "…" --panel a,b,c
python3 runtime/chamber.py ledger review --session <id> --result confirmed --note "…"
python3 runtime/chamber.py ledger list
```
