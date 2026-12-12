"""Parse "when <trigger> then <action> and <action>" into a workflow graph.

No model, no keys. The rule is split into a trigger clause and an action clause;
the trigger is classified once, the action clause is split on then/and/comma and
each piece classified in order. Unrecognised pieces are dropped (not guessed).
"""

from __future__ import annotations

import re

from wfb.model import Action, Trigger, Workflow

_TRIGGERS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("schedule", re.compile(r"every day|each (?:morning|day)|every (?:monday|week)|at \d")),
    ("email_received", re.compile(r"new email|email arrives|receive an email|someone emails")),
    ("file_uploaded", re.compile(r"file is uploaded|file uploaded|uploads? a file")),
    ("form_submitted", re.compile(r"form is submitted|submits (?:the |a )?form|form submission")),
    ("row_added", re.compile(r"new row|row is added|row added")),
    ("issue_opened", re.compile(r"issue is (?:opened|created)|new (?:github )?issue")),
)

_ACTIONS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("slack_message", re.compile(r"slack|post to #?\w+|message the \w+ channel")),
    ("send_email", re.compile(r"send (?:an? )?email|email (?:the |them|me)|reply by email")),
    ("create_task", re.compile(r"create a task|add a task|make a task|open a ticket")),
    ("append_row", re.compile(r"add a row|append (?:a )?row|log it|add (?:it )?to (?:the |a )?spreadsheet")),
    ("notify", re.compile(r"notify|alert|ping")),
    ("http_request", re.compile(r"call the .*api|send a webhook|hit the endpoint|make a request")),
)

_TIME = re.compile(r"\b(\d{1,2})\s*(am|pm)\b")


def _trigger(clause: str) -> Trigger | None:
    for kind, pat in _TRIGGERS:
        if pat.search(clause):
            params: tuple[tuple[str, str], ...] = ()
            if kind == "schedule":
                t = _TIME.search(clause)
                if t:
                    hour = int(t.group(1)) % 12 + (12 if t.group(2) == "pm" else 0)
                    params = (("time", f"{hour:02d}:00"),)
                elif "morning" in clause:
                    params = (("time", "09:00"),)
            return Trigger(kind=kind, params=params)
    return None


def _classify_action(piece: str) -> Action | None:
    for kind, pat in _ACTIONS:
        if pat.search(piece):
            params: tuple[tuple[str, str], ...] = ()
            if kind == "slack_message":
                ch = re.search(r"#(\w+)|the (\w+) channel", piece)
                if ch:
                    params = (("channel", ch.group(1) or ch.group(2)),)
            return Action(kind=kind, params=params)
    return None


def _actions(clause: str) -> list[Action]:
    pieces = re.split(r"\bthen\b|\band\b|,", clause)
    out: list[Action] = []
    for piece in pieces:
        action = _classify_action(piece.strip())
        if action is not None:
            out.append(action)
    return out


def parse_workflow(text: str) -> Workflow:
    low = text.strip().lower().rstrip(".")
    m = re.search(r"\bthen\b", low)
    if m:
        trig_s, act_s = low[: m.start()], low[m.end() :]
    elif "," in low:
        i = low.index(",")
        trig_s, act_s = low[:i], low[i + 1 :]
    else:
        trig_s, act_s = low, ""
    trig_s = re.sub(r"^\s*(?:when|whenever|if|every time)\b", "", trig_s).strip()
    return Workflow(trigger=_trigger(trig_s), actions=tuple(_actions(act_s)))
