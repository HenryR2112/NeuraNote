"""
NeuraNote CLI Interface - Basic Version
"""

import sys
from pathlib import Path

import click
from rich.console import Console
from rich.table import Table

from neuranote.config.settings import settings
from neuranote.core.course_manager import CourseManager
from neuranote.core.session_processor import SessionProcessor
from neuranote.utils.file_utils import ensure_data_dir

console = Console()

@click.group()
@click.version_option("0.1.0")
def cli():
    """NeuraNote - AI-powered note synthesis system (Basic Version)"""
    ensure_data_dir()

@cli.command()
@click.argument("course_name")
def create_course(course_name):
    """Create a new course"""
    manager = CourseManager()
    try:
        course_path = manager.create_course(course_name)
        console.print(f"[green]✓ Course '{course_name}' created at: {course_path}[/green]")
        console.print(f"[yellow]Run 'cd {course_path.name}' to enter the course directory[/yellow]")
    except Exception as e:
        console.print(f"[red]Error creating course: {e}[/red]")
        sys.exit(1)

@cli.command()
@click.argument("session_name")
def new_session(session_name):
    """Create a new session in the current course"""
    try:
        manager = CourseManager()
        session_path = manager.create_session(session_name)
        console.print(f"[green]✓ Session '{session_name}' created at: {session_path}[/green]")
        console.print("[yellow]1. Add your handwritten notes to 'user_notes.md'")
        console.print("2. Add source material (transcript.txt or slides.pdf) to the session folder")
        console.print("3. Run 'neuranote sync_session' to process the session[/yellow]")
    except Exception as e:
        console.print(f"[red]Error creating session: {e}[/red]")
        sys.exit(1)

@cli.command()
@click.option("--force", is_flag=True, help="Force processing even if already processed")
def sync_session(force):
    """Process and synthesize the current session"""
    processor = SessionProcessor()
    try:
        result = processor.process_current_session(force=force)
        
        table = Table(title="Session Processing Results")
        table.add_column("Item", style="cyan")
        table.add_column("Value", style="green")
        
        for key, value in result.items():
            if key == "status":
                continue
            table.add_row(key.replace("_", " ").title(), str(value))
        
        console.print(table)
        
        if result.get("topics_extracted"):
            console.print(f"[blue]Extracted {len(result['topics_extracted'])} topics to topic bank[/blue]")
            
        console.print("[yellow]Note: Basic version only combines files. Install LLM dependencies for full synthesis.[/yellow]")
        
    except Exception as e:
        console.print(f"[red]Error processing session: {e}[/red]")
        sys.exit(1)

@cli.command()
def status():
    """Show current course status"""
    manager = CourseManager()
    try:
        status_info = manager.get_course_status()
        
        table = Table(title=f"Course Status: {status_info['course_name']}")
        table.add_column("Metric", style="cyan")
        table.add_column("Value", style="green")
        
        table.add_row("Current Quarter", status_info['current_quarter'])
        table.add_row("Total Sessions", str(status_info['total_sessions']))
        table.add_row("Processed Sessions", str(status_info['processed_sessions']))
        table.add_row("Topics in Bank", str(status_info['topics_count']))
        table.add_row("Progress", f"{status_info['processed_sessions']}/{status_info['total_sessions']}")
        
        console.print(table)
        
    except Exception as e:
        console.print(f"[red]Error getting status: {e}[/red]")
        sys.exit(1)

@cli.command()
def help():
    """Show help for basic commands"""
    console.print("[bold cyan]NeuraNote Basic Commands:[/bold cyan]")
    console.print("")
    console.print("[bold]1. Create a new course:[/bold]")
    console.print("   [green]neuranote create_course 'My Course Name'[/green]")
    console.print("")
    console.print("[bold]2. Navigate to course directory:[/bold]")
    console.print("   [green]cd 'my-course-name'[/green]")
    console.print("")
    console.print("[bold]3. Create a new session:[/bold]")
    console.print("   [green]neuranote new_session 'Lecture 1: Introduction'[/green]")
    console.print("")
    console.print("[bold]4. Process a session:[/bold]")
    console.print("   [green]cd quarters/Q1/weeks/W01/sessions/YYYY-MM-DD-lecture-1-introduction[/green]")
    console.print("   [green]neuranote sync_session[/green]")
    console.print("")
    console.print("[bold]5. Check course status:[/bold]")
    console.print("   [green]neuranote status[/green]")
    console.print("")
    console.print("[yellow]Note: This is the basic version. Advanced features (week/quarter synthesis,")
    console.print("exams, quizzes) require LLM integration.[/yellow]")

def main():
    """Entry point for CLI"""
    try:
        cli()
    except Exception as e:
        console.print(f"[red]Unexpected error: {e}[/red]")
        sys.exit(1)

if __name__ == "__main__":
    main()