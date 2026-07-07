from jarvis_cli.commands.misc import GreetCommand, HelpCommand


def test_greet_command(ctx, output):
    command = GreetCommand()
    assert command.matches("hello jarvis")

    command.execute("hello jarvis", ctx)

    assert "Hello" in output.transcript[0]


def test_help_command_lists_registered_names(ctx, output):
    command = HelpCommand(["time", "date"])
    assert command.matches("what can you do")

    command.execute("what can you do", ctx)

    assert "time" in output.transcript[0]
    assert "date" in output.transcript[0]
