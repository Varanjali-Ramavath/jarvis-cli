"""Base types shared by all command plugins."""

from __future__ import annotations

import re
from abc import ABC, abstractmethod
from dataclasses import dataclass

from jarvis_cli.io.base import OutputEngine


@dataclass
class CommandContext:
    """Dependencies a command may need while executing."""

    output: OutputEngine


def contains_phrase(query: str, phrase: str) -> bool:
    """Whole-word/phrase containment check.

    Plain substring checks let short triggers like "hi" false-positive inside
    unrelated words (e.g. "history"). Word-boundary matching avoids that while
    still letting the phrase appear anywhere in the query.
    """
    return re.search(rf"\b{re.escape(phrase)}\b", query) is not None


def matches_any(query: str, phrases: tuple[str, ...]) -> bool:
    return any(contains_phrase(query, phrase) for phrase in phrases)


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
