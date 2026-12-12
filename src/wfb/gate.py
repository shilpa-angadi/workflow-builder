"""The eval gate. Floor below the measured exact-match; the trigger/action
vocabulary is finite (a threshold trigger and SMS action are a known miss), so
the gate does not demand 1.0."""

from __future__ import annotations

from dataclasses import dataclass

from wfb.evaluate import EvalReport

MIN_EXACT_MATCH = 0.80


@dataclass(frozen=True)
class GateResult:
    passed: bool
    reason: str


def check_gate(report: EvalReport, *, min_exact_match: float = MIN_EXACT_MATCH) -> GateResult:
    passed = report.exact_match >= min_exact_match
    reason = (
        f"exact-match {report.exact_match:.3f} "
        f"(trigger {report.trigger_accuracy:.3f}, actions {report.action_accuracy:.3f}) over {report.n}"
    )
    return GateResult(passed=passed, reason=reason)
