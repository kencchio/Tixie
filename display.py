"""
display.py - Shows everything on screen with colors, tables and panels.
Owner: Jon Christian Bobis

We use the "rich" library so results show up as neat colored tables
instead of raw text.
"""

from rich.console import Console
from rich.markup import escape
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

# One shared "console" that every file uses to print.
console = Console()


def show_greeting():
    """Print Tixie's welcome message."""
    console.print(Panel(
        "[bold cyan]Hi, I'm Tixie![/bold cyan]  Your remote user triage helper.\n"
        "I check a user's network and write the support ticket for you.",
        title="Tixie", border_style="cyan"))


def show_menu():
    """Print the main menu."""
    console.print()
    console.print("[bold]What would you like to do?[/bold]")
    console.print("  [bold]1[/bold]  Create a new support ticket")
    console.print("  [bold]2[/bold]  Look up another IP address")
    console.print("  [bold]3[/bold]  Exit")


def _clean(value):
    """Turn a value into safe text for the table. Empty values become '-'."""
    if value is None or value == "":
        return "-"
    # escape() stops text like "[something]" from being read as a color code.
    return escape(str(value))


def show_details(details, title="IP Information"):
    """Print the details of one IP address as a colored table."""
    table = Table(title=title, title_style="bold cyan", header_style="bold magenta")
    table.add_column("Field", style="bold")
    table.add_column("Value", style="green")

    country = details.get("country_name")
    if details.get("country_code"):
        country = f"{country} ({details.get('country_code')})"

    latitude = details.get("latitude")
    longitude = details.get("longitude")
    coordinates = f"{latitude}, {longitude}" if latitude is not None else None

    rows = [
        ("IP address", details.get("ip")),
        ("IP version", details.get("version")),
        ("City", details.get("city")),
        ("Region", details.get("region")),
        ("Country", country),
        ("ISP / Organization", details.get("org")),
        ("ASN", details.get("asn")),
        ("Timezone", details.get("timezone")),
        ("Coordinates", coordinates),
    ]
    for label, value in rows:
        table.add_row(label, _clean(value))

    console.print(table)


def show_report(text):
    """Print the finished ticket inside a panel."""
    # Text() prints the ticket exactly as written, with no color codes applied.
    console.print(Panel(Text(text), title="Your ticket", border_style="green"))


def show_success(message):
    """Print a success message in green."""
    console.print(f"[bold green]Done:[/bold green] {escape(message)}")


def show_error(message):
    """Print an error message in red."""
    console.print(f"[bold red]Error:[/bold red] {escape(message)}")


def show_note(message):
    """Print a warning or note in yellow."""
    console.print(f"[bold yellow]Note:[/bold yellow] {escape(message)}")


# Quick self-test: run "python display.py" to see what the output looks like.
if __name__ == "__main__":
    show_greeting()
    show_menu()
    show_details({"ip": "8.8.8.8", "version": "IPv4", "city": "Mountain View",
                  "region": "California", "country_name": "United States",
                  "country_code": "US", "org": "GOOGLE", "asn": "AS15169",
                  "timezone": "America/Los_Angeles", "latitude": 37.42,
                  "longitude": -122.08}, title="Sample table (fake data)")
    show_report("Sample ticket text [not a color code]")
    show_success("This is what success looks like.")
    show_error("This is what an error looks like.")
    show_note("This is what a note looks like.")
