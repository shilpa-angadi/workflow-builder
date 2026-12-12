"""Score parsed workflows against gold: trigger, action-sequence, and whole-graph."""

from __future__ import annotations

from dataclasses import dataclass

from wfb.data import CASES
from wfb.parse import parse_workflow


@dataclass(frozen=True)
class Outcome:
    text: str
    gold: tuple[str, tuple[str, ...]]
    pred: tuple[str, tuple[str, ...]]

    @property
    def trigger_ok(self) -> bool:
        return self.gold[0] == self.pred[0]

    @property
    def actions_ok(self) -> bool:
        return self.gold[1] == self.pred[1]

    @property
    def exact(self) -> bool:
        return self.gold == self.pred


@dataclass(frozen=True)
class EvalReport:
    outcomes: tuple[Outcome, ...]

    @property
    def n(self) -> int:
        return len(self.outcomes)

    @property
    def exact_match(self) -> float:
        return sum(o.exact for o in self.outcomes) / self.n if self.n else 0.0

    @property
    def trigger_accuracy(self) -> float:
        return sum(o.trigger_ok for o in self.outcomes) / self.n if self.n else 0.0

    @property
    def action_accuracy(self) -> float:
        return sum(o.actions_ok for o in self.outcomes) / self.n if self.n else 0.0

    @property
    def wrong(self) -> tuple[Outcome, ...]:
        return tuple(o for o in self.outcomes if not o.exact)


def run_eval() -> EvalReport:
    outcomes = []
    for c in CASES:
        wf = parse_workflow(c.text)
        outcomes.append(Outcome(c.text, (c.trigger, c.actions), wf.signature()))
    return EvalReport(tuple(outcomes))
