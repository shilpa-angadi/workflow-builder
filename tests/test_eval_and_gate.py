"""Eval numbers are stable and the gate enforces a floor."""

from __future__ import annotations

from wfb.evaluate import EvalReport, Outcome, run_eval
from wfb.gate import check_gate


def test_eval_numbers() -> None:
    r = run_eval()
    assert r.n == 10
    assert abs(r.exact_match - 0.9) < 0.01
    assert [o.text for o in r.wrong] == ["When the temperature drops below 0, text me"]


def test_gate_passes_on_measured() -> None:
    assert check_gate(run_eval()).passed


def test_gate_fails_below_floor() -> None:
    weak = EvalReport(tuple(Outcome(f"r{i}", ("a", ()), ("b", ())) for i in range(10)))
    assert not check_gate(weak).passed
