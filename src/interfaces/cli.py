"""
CLI interface for Life Harness System.
"""

import sys
from pathlib import Path
from typing import Optional
import typer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import print as rprint

from src.data.config import get_config, create_default_config
from src.data.database import get_database, init_database
from src.data.models import User, Goal
from src.agents.orchestrator import OrchestratorAgent


app = typer.Typer(
    name="life-harness",
    help="Life Harness System - An Agent-driven life management system",
    no_args_is_help=True,
)
console = Console()

# Global state
config = None
db = None
orchestrator = None


def get_orchestrator():
    """Get or create the global orchestrator instance."""
    global orchestrator, config

    if orchestrator is None:
        config = get_config()
        db = get_database(
            db_path=config.database.path,
            echo=config.database.echo
        )
        orchestrator = OrchestratorAgent(config=config)
        orchestrator.init()

    return orchestrator


def ensure_initialized():
    """Ensure the system is initialized."""
    db_path = Path("data/database.db")
    if not db_path.exists():
        console.print("[red]System not initialized. Run 'life-harness init' first.[/red]")
        raise typer.Exit(1)


def get_default_user() -> dict:
    """Get or create the default user."""
    db = get_database()
    with db.session_scope() as session:
        user = session.query(User).first()
        if not user:
            # Create default user
            user = User(
                name="Default User",
                email=None,
                timezone="UTC"
            )
            session.add(user)
            session.commit()
            session.refresh(user)
            console.print(f"[green]Created default user: {user.name} (ID: {user.id})[/green]")
        # Return user data as dict to avoid detached instance issues
        return {
            "id": user.id,
            "name": user.name,
            "email": user.email,
            "timezone": user.timezone,
        }


@app.command()
def init(
    force: bool = typer.Option(False, "--force", "-f", help="Force reinitialize"),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="Verbose output"),
):
    """
    Initialize the Life Harness System.

    Creates the database and default configuration.
    """
    console.print(Panel.fit("🚀 Life Harness System Initialization", style="bold blue"))

    # Create config if it doesn't exist
    config_path = Path("configs/default.yaml")
    if not config_path.exists() or force:
        console.print("Creating default configuration...")
        create_default_config(config_path)
        console.print(f"[green]✓[/green] Configuration created: {config_path}")
    else:
        console.print(f"[yellow]Configuration already exists: {config_path}[/yellow]")

    # Initialize database
    console.print("Initializing database...")
    db = init_database(echo=verbose)
    console.print(f"[green]✓[/green] Database created: {db.db_path}")

    # Create default user
    console.print("Creating default user...")
    user = get_default_user()
    console.print(f"[green]✓[/green] User created: {user['name']} (ID: {user['id']})")

    console.print(Panel.fit("✅ Initialization complete!", style="bold green"))
    console.print("\n[bold]Next steps:[/bold]")
    console.print("  • Try: life-harness status")
    console.print("  • Add a goal: life-harness goal add \"Learn Python\"")


@app.command()
def status(
    verbose: bool = typer.Option(False, "--verbose", "-v", help="Verbose output"),
):
    """
    Show system status.
    """
    ensure_initialized()

    orchestrator = get_orchestrator()

    # Get system status
    result = orchestrator.process("status", {})

    console.print(Panel.fit("📊 System Status", style="bold blue"))

    # System info
    config = get_config()
    console.print(f"[bold]System:[/bold] {config.system.name} v{config.system.version}")
    console.print(f"[bold]Environment:[/bold] {config.system.environment}")
    console.print(f"[bold]Database:[/bold] {config.database.path}")

    # Enabled agents
    console.print(f"\n[bold]Enabled Agents:[/bold]")
    for agent in config.agents.enabled:
        console.print(f"  • {agent.capitalize()}")

    # Active agents
    if verbose:
        console.print(f"\n[bold]Active Agents:[/bold]")
        for agent in result.get("active_agents", []):
            console.print(f"  • {agent.capitalize()}")

    # Get default user
    user = get_default_user()
    console.print(f"\n[bold]Default User:[/bold] {user['name']} (ID: {user['id']})")

    # Show goal count
    db = get_database()
    with db.session_scope() as session:
        goal_count = session.query(Goal).filter(
            Goal.user_id == user['id'],
            Goal.status == "active"
        ).count()
        console.print(f"[bold]Active Goals:[/bold] {goal_count}")


@app.command()
def reset(
    force: bool = typer.Option(False, "--force", "-f", help="Force reset without confirmation"),
):
    """
    Reset the system (WARNING: This deletes all data).
    """
    if not force:
        console.print("[red]This will delete all data![/red]")
        confirm = typer.confirm("Are you sure you want to reset?")
        if not confirm:
            console.print("Reset cancelled.")
            raise typer.Exit()

    console.print("Resetting system...")

    # Delete database
    db_path = Path("data/database.db")
    if db_path.exists():
        db_path.unlink()
        console.print(f"[yellow]✓[/yellow] Database deleted: {db_path}")

    # Delete config
    config_path = Path("configs/default.yaml")
    if config_path.exists():
        config_path.unlink()
        console.print(f"[yellow]✓[/yellow] Configuration deleted: {config_path}")

    console.print("[green]✅ System reset complete![/green]")
    console.print("Run 'life-harness init' to initialize again.")


# Goal commands
goal_app = typer.Typer(help="Goal management commands")
app.add_typer(goal_app, name="goal")


@goal_app.command("add")
def goal_add(
    title: str = typer.Argument(..., help="Goal title"),
    description: Optional[str] = typer.Option(None, "--description", "-d", help="Goal description"),
    category: Optional[str] = typer.Option(None, "--category", "-c", help="Goal category"),
    target: Optional[float] = typer.Option(None, "--target", "-t", help="Target value"),
    unit: Optional[str] = typer.Option(None, "--unit", "-u", help="Unit (e.g., kg, hours)"),
    priority: str = typer.Option("medium", "--priority", "-p", help="Priority (low, medium, high)"),
):
    """Add a new goal."""
    ensure_initialized()

    user = get_default_user()
    orchestrator = get_orchestrator()

    data = {
        "user_id": user['id'],
        "title": title,
        "description": description,
        "category": category,
        "target_value": target,
        "unit": unit,
        "priority": priority,
    }

    result = orchestrator.route_to_agent("goal", "create", data)

    if result["success"]:
        goal = result["goal"]
        console.print(f"[green]✓[/green] Goal created: [bold]{goal['title']}[/bold] (ID: {goal['id']})")
        if goal["target_value"]:
            console.print(f"  Target: {goal['target_value']} {goal['unit'] or ''}")
    else:
        console.print(f"[red]✗[/red] Failed to create goal: {result.get('error')}")
        raise typer.Exit(1)


@goal_app.command("list")
def goal_list(
    status: Optional[str] = typer.Option(None, "--status", "-s", help="Filter by status"),
    category: Optional[str] = typer.Option(None, "--category", "-c", help="Filter by category"),
):
    """List all goals."""
    ensure_initialized()

    user = get_default_user()
    orchestrator = get_orchestrator()

    data = {"user_id": user['id']}
    if status:
        data["status"] = status
    if category:
        data["category"] = category

    result = orchestrator.route_to_agent("goal", "list", data)

    if result["success"]:
        goals = result["goals"]
        count = result["count"]

        if count == 0:
            console.print("[yellow]No goals found.[/yellow]")
            return

        console.print(f"\n[bold]Goals ({count}):[/bold]\n")

        table = Table(show_header=True, header_style="bold magenta")
        table.add_column("ID", style="dim", width=6)
        table.add_column("Title", style="bold", width=30)
        table.add_column("Category", width=15)
        table.add_column("Progress", width=15)
        table.add_column("Status", width=10)

        for goal in goals:
            progress = f"{goal['progress_percentage']:.1f}%"
            if goal["target_value"]:
                progress += f" ({goal['current_value']}/{goal['target_value']} {goal['unit'] or ''})"

            status_style = {
                "active": "green",
                "completed": "blue",
                "cancelled": "red",
            }.get(goal["status"], "white")

            table.add_row(
                str(goal["id"]),
                goal["title"],
                goal.get("category") or "-",
                progress,
                f"[{status_style}]{goal['status']}[/{status_style}]",
            )

        console.print(table)
    else:
        console.print(f"[red]✗[/red] Failed to list goals: {result.get('error')}")
        raise typer.Exit(1)


@goal_app.command("update")
def goal_update(
    goal_id: int = typer.Argument(..., help="Goal ID"),
    progress: Optional[float] = typer.Option(None, "--progress", "-p", help="Update progress"),
    increment: Optional[float] = typer.Option(None, "--increment", "-i", help="Increment progress"),
    status: Optional[str] = typer.Option(None, "--status", "-s", help="Update status"),
):
    """Update a goal."""
    ensure_initialized()

    orchestrator = get_orchestrator()

    if progress is not None or increment is not None:
        data = {"id": goal_id}
        if progress is not None:
            data["current_value"] = progress
        if increment is not None:
            data["increment"] = increment

        result = orchestrator.route_to_agent("goal", "update_progress", data)

        if result["success"]:
            goal = result["goal"]
            console.print(f"[green]✓[/green] Progress updated: [bold]{goal['title']}[/bold]")
            console.print(f"  Progress: {goal['progress_percentage']:.1f}%")
            if goal["status"] == "completed":
                console.print(f"  [green]🎉 Goal completed![/green]")
        else:
            console.print(f"[red]✗[/red] Failed to update progress: {result.get('error')}")
            raise typer.Exit(1)

    elif status is not None:
        data = {"id": goal_id, "status": status}
        result = orchestrator.route_to_agent("goal", "update", data)

        if result["success"]:
            goal = result["goal"]
            console.print(f"[green]✓[/green] Status updated: [bold]{goal['title']}[/bold] -> {status}")
        else:
            console.print(f"[red]✗[/red] Failed to update status: {result.get('error')}")
            raise typer.Exit(1)

    else:
        console.print("[red]No update specified. Use --progress, --increment, or --status[/red]")
        raise typer.Exit(1)


@goal_app.command("delete")
def goal_delete(
    goal_id: int = typer.Argument(..., help="Goal ID"),
    force: bool = typer.Option(False, "--force", "-f", help="Force delete without confirmation"),
):
    """Delete a goal."""
    ensure_initialized()

    if not force:
        confirm = typer.confirm(f"Are you sure you want to delete goal {goal_id}?")
        if not confirm:
            console.print("Delete cancelled.")
            raise typer.Exit()

    orchestrator = get_orchestrator()
    result = orchestrator.route_to_agent("goal", "delete", {"id": goal_id})

    if result["success"]:
        console.print(f"[green]✓[/green] Goal deleted: {goal_id}")
    else:
        console.print(f"[red]✗[/red] Failed to delete goal: {result.get('error')}")
        raise typer.Exit(1)


@goal_app.command("show")
def goal_show(
    goal_id: int = typer.Argument(..., help="Goal ID"),
):
    """Show goal details."""
    ensure_initialized()

    orchestrator = get_orchestrator()
    result = orchestrator.route_to_agent("goal", "get", {"id": goal_id})

    if result["success"]:
        goal = result["goal"]

        console.print(f"\n[bold]Goal Details:[/bold]\n")
        console.print(f"[bold]ID:[/bold] {goal['id']}")
        console.print(f"[bold]Title:[/bold] {goal['title']}")
        console.print(f"[bold]Description:[/bold] {goal['description'] or '-'}")
        console.print(f"[bold]Category:[/bold] {goal.get('category') or '-'}")
        console.print(f"[bold]Status:[/bold] {goal['status']}")
        console.print(f"[bold]Priority:[/bold] {goal['priority']}")
        console.print(f"[bold]Progress:[/bold] {goal['progress_percentage']:.1f}%")

        if goal["target_value"]:
            console.print(f"[bold]Target:[/bold] {goal['current_value']}/{goal['target_value']} {goal['unit'] or ''}")

        if goal["deadline"]:
            console.print(f"[bold]Deadline:[/bold] {goal['deadline']}")

        if goal.get("milestones"):
            console.print(f"\n[bold]Milestones:[/bold]")
            for ms in goal["milestones"]:
                status = "✓" if ms["completed"] else "○"
                console.print(f"  {status} {ms['title']}")

        console.print()
    else:
        console.print(f"[red]✗[/red] Failed to get goal: {result.get('error')}")
        raise typer.Exit(1)


def cli():
    """Main CLI entry point."""
    app()


if __name__ == "__main__":
    cli()
