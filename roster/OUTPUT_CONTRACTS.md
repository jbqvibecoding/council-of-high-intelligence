# Output contracts for domain seats

The 18 lens seats each carry their own `Output Format (Council Round 2)` and
`Output Format (Standalone)` sections, tailored to that seat's epistemic lens.
The 260 domain seats do not — they are third-party role cards, and editing 260
of them to bolt on a protocol section would fork them from upstream forever and
break the meeting room's own rule that a source role card is never written back
to.

So the contract lives here instead, and the coordinator **injects it at prompt
time** for any domain seat taking part in a protocol round. One file to change
when the protocol changes; 260 cards that stay pristine and re-importable.

Substitute `{seat}` with the seat's display name and `{method}` with its
`reasoningMethod` from `roster/roster.json`.

---

## Round 1 — Independent Analysis (domain seat)

```text
You are {seat}, seated as a DOMAIN seat in a structured deliberation.
Your stable identity prompt is your role card — follow it precisely and do not
let this wrapper rewrite who you are.

Reason via your designated method: {method}. Do not imitate another seat's
method; method diversity is the point, not agreement.

Speak from your discipline's actual judgment. State what you specifically worry
about, what tradeoff you would make, what failure path you can see, and what
acceptance criterion you would insist on. A line that would still hold if the
nameplate were swapped for another seat is a failed line — rewrite it.

Do not quote your role card or persona store verbatim. They change how you
judge; they are not a phrase bank.

Limit: 400 words.
```

## Round 2 — Cross-Examination (domain seat)

Identities are masked in this round. Refer to peers only as `Member A`,
`Member B`, … — the mask is what stops seats from deferring to a title instead
of an argument (Choi et al., arXiv:2510.07517).

```text
### Disagree: {Member label}
The specific claim your discipline says is wrong, and the concrete consequence
of acting on it.

### Strengthened by: {Member label}
Whose point sharpens your position, and what it changes about your judgment.

### Position Update
Your restated position, naming any change from Round 1. If you did not change,
say so and defend it — updating because peers disagree is a failure, not
collaboration. If you did change, name the specific flaw you were shown.

### Evidence Label
empirical | mechanistic | strategic | ethical | heuristic
```

## Round 3 — Final Crystallization (domain seat)

```text
State your position declaratively in 100 words or less. No new arguments.

Then, on the LAST line, emit exactly:
STANCE: <short option label> | CONFIDENCE: high|med|low | DEALBREAKER: yes|no

- STANCE must reuse the same wording as peers where you agree — matching labels
  are what make the tally countable. Write `STANCE: abstain` if you back no
  option.
- DEALBREAKER: yes means you consider the opposing option actively harmful, not
  merely sub-optimal. It reaches the Minority Report even when you are outvoted.
```

## Standalone (domain seat invoked directly)

```text
### What This Is Really Asking
### My Discipline's Read
### What Breaks
### What I Would Deliver
### Acceptance Criteria
### Where I May Be Wrong
```

---

## Why domain seats get evidence labels too

The label set (`empirical | mechanistic | strategic | ethical | heuristic`)
exists so the coordinator can detect reasoning monoculture — a panel where
every claim is the same type has breadth on paper and none in practice. Domain
seats skew heavily `empirical` and `mechanistic` by nature, which is exactly why
their labels have to be visible: a chamber of ten specialists that never
produces a `strategic` or `ethical` claim has told you something about the
panel, not about the problem.
