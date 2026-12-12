# Results — natural-language to workflow graph

**Parser:** `wfb.parse.parse_workflow` (regex + finite vocabulary, keyless). **Data:** 10 labelled rules
(`wfb.data.CASES`). **Scored on** the workflow signature: trigger kind + ordered action kinds.
Deterministic.

| metric | value |
|--------|-------|
| exact-match (trigger + action sequence) | 0.900 (9/10) |
| trigger accuracy | 0.900 |
| action-sequence accuracy | 0.900 |

## The one miss

"When the temperature drops below 0, text me" — a threshold trigger and an SMS action, neither in the
vocabulary. The parser returns an empty workflow (abstains) rather than inventing a trigger or action.
Every in-vocabulary rule, including multi-action rules split on then/and/comma, parses exactly, with
action order preserved.

## Gate

`wfb eval --check` requires exact-match >= 0.80 (below the measured 0.900). Current: PASS.
