"""Workflow graph: a trigger and an ordered list of actions."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Trigger:
    kind: str
    params: tuple[tuple[str, str], ...] = ()


@dataclass(frozen=True)
class Action:
    kind: str
    params: tuple[tuple[str, str], ...] = ()


@dataclass(frozen=True)
class Workflow:
    trigger: Trigger | None
    actions: tuple[Action, ...] = field(default_factory=tuple)

    def signature(self) -> tuple[str, tuple[str, ...]]:
        """Structural identity: trigger kind + the sequence of action kinds."""
        tk = self.trigger.kind if self.trigger else "none"
        return (tk, tuple(a.kind for a in self.actions))
