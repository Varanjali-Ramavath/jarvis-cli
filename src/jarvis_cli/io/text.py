"""Text-based I/O engine.

Used for the ``--mode text`` CLI flag: lets the assistant be demoed or
scripted without a microphone/speaker, and makes it possible to exercise the
full command loop in unit tests and CI, where audio hardware is unavailable.
"""

from __future__ import annotations

from collections.abc import Iterator

from jarvis_cli.io.base import InputEngine, OutputEngine


class TextInputEngine(InputEngine):
    """Reads queries from stdin (or an injected iterable, for testing)."""

    def __init__(self, source: Iterator[str] | None = None) -> None:
        self._source = source

    def listen(self) -> str:
        if self._source is not None:
            try:
                line = next(self._source)
            except StopIteration:
                return "exit"
        else:
            try:
                line = input("You: ")
            except EOFError:
                return "exit"
        return line.strip().lower()


class TextOutputEngine(OutputEngine):
    """Prints responses to stdout, optionally capturing them for tests."""

    def __init__(self) -> None:
        self.transcript: list[str] = []

    def speak(self, text: str) -> None:
        self.transcript.append(text)
        print(f"JARVIS: {text}")
