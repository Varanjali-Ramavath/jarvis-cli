"""Base types shared by all command plugins."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass

from jarvis_cli.io.base import OutputEngine


@dataclass
class CommandContext:
    """Dependencies a command may need while executing."""

    output: OutputEngine


class Command(ABC):
    """A single assistant capability.

    Subclasses declare when they apply (``matches``) and what happens when
    they run (``execute``). The registry tries commands in registration
    order and dispatches to the first match.
    """

    name: str = "command"

    @abstractmethod
    def matches(self, query: str) -> bool: ...

    @abstractmethod
    def execute(self, query: str, ctx: CommandContext) -> None: ...
