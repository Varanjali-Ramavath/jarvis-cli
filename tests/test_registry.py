import pytest

from jarvis_cli.commands.base import Command, CommandContext
from jarvis_cli.exceptions import CommandExecutionError
from jarvis_cli.registry import CommandRegistry


class _EchoCommand(Command):
    name = "echo"

    def matches(self, query: str) -> bool:
        return query.startswith("echo ")

    def execute(self, query: str, ctx: CommandContext) -> None:
        ctx.output.speak(query[len("echo "):])


class _BoomCommand(Command):
    name = "boom"

    def matches(self, query: str) -> bool:
        return query == "boom"

    def execute(self, query: str, ctx: CommandContext) -> None:
        raise RuntimeError("kaboom")


def test_dispatch_runs_first_matching_command(ctx, output):
    registry = CommandRegistry().register(_EchoCommand())

    handled = registry.dispatch("echo hello", ctx)

    assert handled is True
    assert output.transcript == ["hello"]


def test_dispatch_returns_false_when_nothing_matches(ctx):
    registry = CommandRegistry().register(_EchoCommand())

    assert registry.dispatch("unhandled query", ctx) is False


def test_dispatch_wraps_command_errors(ctx):
    registry = CommandRegistry().register(_BoomCommand())

    with pytest.raises(CommandExecutionError):
        registry.dispatch("boom", ctx)


def test_find_returns_none_when_no_match():
    registry = CommandRegistry().register(_EchoCommand())

    assert registry.find("nope") is None
