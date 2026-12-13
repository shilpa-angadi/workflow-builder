# workflow-builder

[![CI](https://github.com/shilpa-angadi/workflow-builder/actions/workflows/ci.yml/badge.svg)](https://github.com/shilpa-angadi/workflow-builder/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A **keyless** parser that turns a natural-language automation rule — *"when X, then Y and Z"* — into a
structured **workflow graph**: a trigger plus an ordered list of actions. No model, no API —
deterministic — measured by **exact-match accuracy** on labelled rules.

## Demo

<img src="assets/demo.svg" alt="workflow-builder demo" width="720">

```console
$ uv run wfb build "when a new email arrives, send a Slack message to #support and create a task"
trigger: email_received
  action 1: slack_message {'channel': 'support'}
  action 2: create_task
```

A natural-language rule turned into a trigger plus ordered actions.


## What it understands

**Triggers:** `schedule` (every day at 9am), `email_received`, `file_uploaded`, `form_submitted`,
`row_added`, `issue_opened`.
**Actions:** `slack_message` (with channel), `send_email`, `create_task`, `append_row`, `notify`,
`http_request`.

The rule is split into a trigger clause and an action clause; the trigger is classified once, and the
action clause is split on *then / and / comma* so **action order is preserved**. Unrecognised pieces are
dropped, not guessed.

## Results

Labelled rules, measured with `uv run wfb eval`:

| metric | value |
|--------|-------|
| **exact-match** (trigger + action sequence) | **0.900** (9/10) |
| trigger accuracy | 0.900 |
| action-sequence accuracy | 0.900 |

The single miss is honest and documented: **"When the temperature drops below 0, text me"** uses a
**threshold trigger and an SMS action**, neither in the parser's vocabulary — so it returns an empty
workflow rather than inventing one. That is the intended behaviour: a finite rule vocabulary that
abstains outside its scope.

## Run it

```bash
uv sync
uv run wfb build "when a new email arrives, send a Slack message to #support and create a task"
uv run wfb eval --check    # the CI gate (exact-match floor 0.80)
```

## Scope and honesty

- **Finite vocabulary, not understanding.** Triggers/actions outside the list (thresholds, SMS, custom
  integrations) are missed by design. A model would generalise, at the cost of keys — out of scope here.
- **Abstention over guessing.** An unrecognised piece is dropped so the workflow never contains a
  fabricated step.
- **Synthetic labelled rules.** The accuracy reflects these phrasings, not every way a person could
  write a rule.
