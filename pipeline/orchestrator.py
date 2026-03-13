"""Orchestrator — runs the multi-agent research pipeline."""

import os
from datetime import datetime

from rich.console import Console
from rich.panel import Panel
from rich.rule import Rule
from rich.markdown import Markdown

from agents import decomposer, researcher, synthesizer

console = Console()


def run(topic: str) -> str:
    """Run the full research pipeline and return the final report."""
    console.print(Rule("[bold cyan]DeepDive — Research Synthesis Engine[/bold cyan]"))
    console.print(Panel(topic, title="Research Topic", border_style="cyan"))
    console.print()

    # Phase 1: Decompose
    console.print("[bold yellow]Phase 1:[/bold yellow] Decomposing topic into sub-questions...")
    with console.status("[bold yellow]Analyzing topic structure...[/bold yellow]"):
        questions = decomposer.decompose(topic)

    for i, q in enumerate(questions, 1):
        console.print(f"  [dim]{i}.[/dim] {q}")
    console.print()

    # Phase 2: Research each sub-question
    console.print("[bold yellow]Phase 2:[/bold yellow] Investigating sub-questions...")
    findings: dict[str, str] = {}

    for i, question in enumerate(questions, 1):
        with console.status(f"[bold green]Researching ({i}/{len(questions)}): {question[:60]}...[/bold green]"):
            findings[question] = researcher.research(question, topic)
        console.print(f"  [green]✓[/green] {question[:80]}")

    console.print()

    # Phase 3: Synthesize
    console.print("[bold yellow]Phase 3:[/bold yellow] Synthesizing findings into report...")
    with console.status("[bold magenta]Writing final report...[/bold magenta]"):
        report = synthesizer.synthesize(topic, findings)

    console.print()
    console.print(Panel(Markdown(report), title="[bold]Final Report[/bold]", border_style="green"))

    # Save report
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    slug = topic[:40].lower().replace(" ", "_").replace("/", "_")
    filename = f"output/{slug}_{timestamp}.md"
    os.makedirs("output", exist_ok=True)
    with open(filename, "w", encoding="utf-8") as f:
        f.write(report)

    console.print(f"\n[dim]Report saved to {filename}[/dim]")
    console.print(Rule("[bold cyan]Done[/bold cyan]"))
    return report
