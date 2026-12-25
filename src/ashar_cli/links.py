"""Printing labelled links so they stay clickable and easy to copy."""

from __future__ import annotations

from rich.console import Console
from rich.text import Text


def print_links(console: Console, links: dict[str, str]) -> None:
    """One link per line, never broken up: a wrapped URL can't be clicked or copied."""
    width = max(map(len, links)) + 2
    for name, url in links.items():
        console.print(Text.assemble((name.ljust(width), "bold"), (url, "cyan")), soft_wrap=True)
