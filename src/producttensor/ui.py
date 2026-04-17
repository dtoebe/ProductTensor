from rich.console import Console
from rich.prompt import Prompt


console = Console()


def print_header(title: str) -> None:
    console.rule(f"[bold cyan]{title}[/bold cyan]")


def ask_text(prompt: str) -> str:
    return Prompt.ask(prompt).strip()


def ask_approval(prompt: str = "Approve?") -> bool:
    answer = Prompt.ask(f"{prompt} ([green]y[/green]/[red]n[/red])").lower()
    return answer == "y"
