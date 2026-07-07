"""Command registry: a small plugin system for assistant commands.

Adding a new capability means writing a ``Command`` subclass and registering
an instance — no edits to a growing if/elif chain, and each command is
independently unit-testable via ``matches``/``execute``.
"""

from __future__ import annotations

from jarvis_cli.commands.base import Command, CommandContext
from jarvis_cli.exceptions import CommandExecutionError
from jarvis_cli.logging_config import get_logger

logger = get_logger(__name__)


class CommandRegistry:
    """Holds an ordered list of commands and dispatches queries to the first match."""

    def __init__(self) -> None:
        self._commands: list[Command] = []

    def register(self, command: Command) -> CommandRegistry:
        self._commands.append(command)
        return self

    def commands(self) -> tuple[Command, ...]:
        return tuple(self._commands)

    def find(self, query: str) -> Command | None:
        for command in self._commands:
            if command.matches(query):
                return command
        return None

    def dispatch(self, query: str, ctx: CommandContext) -> bool:
        """Run the first matching command. Returns False if nothing matched."""
        command = self.find(query)
        if command is None:
            return False

        try:
            command.execute(query, ctx)
        except Exception as exc:
            logger.exception("Command '%s' raised an error", command.name)
            raise CommandExecutionError(f"'{command.name}' failed: {exc}") from exc
        return True
