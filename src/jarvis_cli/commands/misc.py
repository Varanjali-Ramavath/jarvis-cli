"""Small conversational commands: greetings and self-description."""

from __future__ import annotations

from jarvis_cli.commands.base import Command, CommandContext, contains_phrase, matches_any


class GreetCommand(Command):
    name = "greet"
    _GREETING_TRIGGERS = (
        "hello",
        "hi",
        "hey",
        "greet",
        "yo",
        "good morning",
        "good afternoon",
        "good evening",
    )
    _IDENTITY_TRIGGERS = ("who are you", "what is your name", "what's your name", "your name")

    def matches(self, query: str) -> bool:
        return matches_any(query, self._IDENTITY_TRIGGERS) or matches_any(
            query, self._GREETING_TRIGGERS
        )

    def execute(self, query: str, ctx: CommandContext) -> None:
        if matches_any(query, self._IDENTITY_TRIGGERS):
            ctx.output.speak("I'm JARVIS, your voice assistant.")
        else:
            ctx.output.speak("Hello! How can I help you?")


class HelpCommand(Command):
    name = "help"
    _TRIGGERS = ("what can you do", "help", "list commands")

    def __init__(self, command_names: list[str]) -> None:
        self._command_names = command_names

    def matches(self, query: str) -> bool:
        return any(contains_phrase(query, t) for t in self._TRIGGERS)

    def execute(self, query: str, ctx: CommandContext) -> None:
        names = ", ".join(self._command_names)
        ctx.output.speak(f"I can help with: {names}")
