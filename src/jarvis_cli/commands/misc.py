"""Small conversational commands: greetings and self-description."""

from __future__ import annotations

from jarvis_cli.commands.base import Command, CommandContext


class GreetCommand(Command):
    name = "greet"
    _TRIGGERS = ("hello", "hi jarvis", "hey jarvis")

    def matches(self, query: str) -> bool:
        return any(t in query for t in self._TRIGGERS)

    def execute(self, query: str, ctx: CommandContext) -> None:
        ctx.output.speak("Hello! How can I help you?")


class HelpCommand(Command):
    name = "help"
    _TRIGGERS = ("what can you do", "help", "list commands")

    def __init__(self, command_names: list[str]) -> None:
        self._command_names = command_names

    def matches(self, query: str) -> bool:
        return any(t in query for t in self._TRIGGERS)

    def execute(self, query: str, ctx: CommandContext) -> None:
        names = ", ".join(self._command_names)
        ctx.output.speak(f"I can help with: {names}")
