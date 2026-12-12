"""Labelled automation rules and their true workflow signatures.

Synthetic, realistic phrasings. Includes one out-of-vocabulary rule (a temperature
threshold trigger and an SMS action) the parser is expected to miss, because its
trigger/action vocabulary is finite and does not guess.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RuleCase:
    text: str
    trigger: str  # gold trigger kind ("none" if unsupported)
    actions: tuple[str, ...]  # gold ordered action kinds


CASES: tuple[RuleCase, ...] = (
    RuleCase(
        "When a new email arrives, send a Slack message to the support channel", "email_received", ("slack_message",)
    ),
    RuleCase("Every day at 9am, email me a summary", "schedule", ("send_email",)),
    RuleCase("When a file is uploaded, create a task and notify the team", "file_uploaded", ("create_task", "notify")),
    RuleCase(
        "Whenever a form is submitted, add a row to the spreadsheet and send an email to the owner",
        "form_submitted",
        ("append_row", "send_email"),
    ),
    RuleCase("When a new row is added, post to #alerts", "row_added", ("slack_message",)),
    RuleCase(
        "When a GitHub issue is opened, create a task and alert the team", "issue_opened", ("create_task", "notify")
    ),
    RuleCase("Every Monday, email me the weekly report", "schedule", ("send_email",)),
    # out of vocabulary: threshold trigger + SMS action -> parser returns nothing (documented miss)
    RuleCase("When the temperature drops below 0, text me", "threshold", ("send_sms",)),
    RuleCase(
        "When a new email arrives then create a task, add a row and notify me",
        "email_received",
        ("create_task", "append_row", "notify"),
    ),
    RuleCase("Whenever someone submits the form, send an email to the owner", "form_submitted", ("send_email",)),
)
