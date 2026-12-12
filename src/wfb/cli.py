"""Command line: parse one rule into a workflow, or run the eval."""

from __future__ import annotations

import sys

import typer

from wfb.evaluate import run_eval
from wfb.gate import check_gate
from wfb.parse import parse_workflow

app = typer.Typer(add_completion=False, help="Parse a natural-language automation rule into a workflow.")


@app.callback()
def main() -> None:
    """Keyless natural-language to workflow-graph parser."""


@app.command()
def build(text: str) -> None:
    """Parse one rule and print the workflow graph."""
    wf = parse_workflow(text)
    trig = wf.trigger
    typer.echo(
        f"trigger: {trig.kind if trig else '(unrecognised)'}"
        + (f" {dict(trig.params)}" if trig and trig.params else "")
    )
    for i, a in enumerate(wf.actions, 1):
        typer.echo(f"  action {i}: {a.kind}" + (f" {dict(a.params)}" if a.params else ""))
    if not wf.actions:
        typer.echo("  (no actions recognised)")


@app.command()
def eval(check: bool = False) -> None:
    """Score parsed workflows against gold over the labelled rules."""
    report = run_eval()
    gate = check_gate(report)
    typer.echo(gate.reason)
    for o in report.wrong:
        typer.echo(f"  miss: {o.text!r} -> {o.pred} (gold {o.gold})")
    if check:
        typer.echo(f"GATE: {'PASS' if gate.passed else 'FAIL'}")
        if not gate.passed:
            sys.exit(1)


if __name__ == "__main__":
    app()
