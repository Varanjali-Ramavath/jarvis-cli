"""Time and date commands."""

from __future__ import annotations

from datetime import datetime

from jarvis_cli.commands.base import Command, CommandContext


class TimeCommand(Command):
    name = "time"

    def matches(self, query: str) -> bool:
        return "time" in query

    def execute(self, query: str, ctx: CommandContext) -> None:
        now = datetime.now().strftime("%H:%M:%S")
        ctx.output.speak(f"The current time is {now}")


class DateCommand(Command):
    name = "date"

    def matches(self, query: str) -> bool:
        return "date" in query

    def execute(self, query: str, ctx: CommandContext) -> None:
        today = datetime.now().strftime("%Y-%m-%d")
        ctx.output.speak(f"Today's date is {today}")
