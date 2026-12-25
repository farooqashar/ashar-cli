"""`ashar trip <city>`: quick planning links for a destination."""

from __future__ import annotations

import webbrowser
from urllib.parse import quote, quote_plus

import typer
from rich.console import Console
from rich.markup import escape

from ashar_cli.links import print_links

console = Console()


def capitalize_words(text: str) -> str:
    """Upper-case the first letter of each word, leaving the rest as typed."""
    return " ".join(w[:1].upper() + w[1:] for w in text.split())


def trip_links(origin: str, dest: str) -> dict[str, str]:
    o, d = quote_plus(origin), quote_plus(dest)
    return {
        "Directions": f"https://www.google.com/maps/dir/?api=1&origin={o}&destination={d}",
        "Flights": f"https://www.google.com/travel/flights?q=flights+from+{o}+to+{d}",
        "Trains": "https://www.amtrak.com",
        "Hotels": f"https://www.google.com/travel/hotels/{quote(dest, safe='')}",
        "Things to do": f"https://www.google.com/search?q=things+to+do+in+{d}",
        "Food": f"https://www.google.com/maps/search/best+restaurants+in+{d}",
    }


def trip(
    city: str = typer.Argument(..., help="Destination, e.g. boston"),
    origin: str = typer.Option("New York", "--from", help="Where you're leaving from."),
    open_: bool = typer.Option(False, "--open", "-o", help="Open directions in your browser."),
) -> None:
    """Planning links for a trip to CITY."""
    dest = capitalize_words(city)
    if not dest:
        raise typer.BadParameter("can't be empty.", param_hint="city")
    if not origin.strip():
        raise typer.BadParameter("can't be empty.", param_hint="--from")
    links = trip_links(origin, dest)

    console.print(f"✈️  [bold]{escape(origin)} → {escape(dest)}[/bold]\n")
    print_links(console, links)
    if open_:
        webbrowser.open(links["Directions"])
