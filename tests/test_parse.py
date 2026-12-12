"""Parsing: trigger/action classification, params, ordering, and abstention."""

from __future__ import annotations

import pytest

from wfb.data import CASES
from wfb.parse import parse_workflow


@pytest.mark.parametrize("case", [c for c in CASES if c.trigger != "threshold"])
def test_labelled_rules_parse_to_gold_signature(case) -> None:
    assert parse_workflow(case.text).signature() == (case.trigger, case.actions)


def test_schedule_time_param() -> None:
    wf = parse_workflow("Every day at 9am, email me a summary")
    assert wf.trigger is not None
    assert wf.trigger.kind == "schedule"
    assert dict(wf.trigger.params)["time"] == "09:00"


def test_slack_channel_param() -> None:
    wf = parse_workflow("When a new row is added, post to #alerts")
    assert wf.actions[0].kind == "slack_message"
    assert dict(wf.actions[0].params)["channel"] == "alerts"


def test_actions_keep_order() -> None:
    wf = parse_workflow("When a new email arrives then create a task, add a row and notify me")
    assert [a.kind for a in wf.actions] == ["create_task", "append_row", "notify"]


def test_out_of_vocabulary_abstains() -> None:
    wf = parse_workflow("When the temperature drops below 0, text me")
    assert wf.trigger is None  # threshold trigger not in the vocabulary
    assert wf.actions == ()  # SMS action not in the vocabulary
