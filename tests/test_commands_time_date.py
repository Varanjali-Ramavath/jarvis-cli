import re

from jarvis_cli.commands.time_date import DateCommand, TimeCommand


def test_time_command_matches_and_speaks_time(ctx, output):
    command = TimeCommand()
    assert command.matches("what is the time")

    command.execute("what is the time", ctx)

    assert len(output.transcript) == 1
    assert re.search(r"\d{2}:\d{2}:\d{2}", output.transcript[0])


def test_date_command_matches_and_speaks_date(ctx, output):
    command = DateCommand()
    assert command.matches("what's today's date")

    command.execute("what's today's date", ctx)

    assert re.search(r"\d{4}-\d{2}-\d{2}", output.transcript[0])


def test_time_command_does_not_match_unrelated_query():
    assert TimeCommand().matches("open youtube") is False
