"""Abstract input/output interfaces.

Decoupling the assistant loop from a concrete I/O backend is what lets
jarvis_cli run headless in CI and be demoed without a microphone, while
still supporting real speech in an interactive session.
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class InputEngine(ABC):
    """Produces a lowercase user query string, or "" if nothing was understood."""

    @abstractmethod
    def listen(self) -> str: ...


class OutputEngine(ABC):
    """Delivers a response to the user."""

    @abstractmethod
    def speak(self, text: str) -> None: ...
