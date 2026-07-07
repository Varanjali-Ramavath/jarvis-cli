"""Command plugins and default registry wiring."""

from __future__ import annotations

from jarvis_cli.commands.misc import GreetCommand, HelpCommand
from jarvis_cli.commands.time_date import DateCommand, TimeCommand
from jarvis_cli.commands.web import OpenWebsiteCommand, SearchGoogleCommand
from jarvis_cli.commands.wikipedia_cmd import WikipediaCommand
from jarvis_cli.registry import CommandRegistry


def build_default_registry() -> CommandRegistry:
    """Construct the registry with every built-in command, in dispatch order."""
    registry = CommandRegistry()

    core_commands = [
        GreetCommand(),
        TimeCommand(),
        DateCommand(),
        OpenWebsiteCommand(),
        SearchGoogleCommand(),
        WikipediaCommand(),
    ]
    for command in core_commands:
        registry.register(command)

    # Help is registered last since it needs to know about everything above it.
    help_command = HelpCommand([c.name for c in core_commands])
    registry.register(help_command)

    return registry


__all__ = ["build_default_registry"]
