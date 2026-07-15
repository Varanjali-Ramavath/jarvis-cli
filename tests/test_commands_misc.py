from jarvis_cli.commands.misc import GreetCommand, HelpCommand


def test_greet_command(ctx, output):
    command = GreetCommand()
    assert command.matches("hello jarvis")

    command.execute("hello jarvis", ctx)

    assert "Hello" in output.transcript[0]


def test_greet_command_matches_bare_greetings_and_good_morning(ctx, output):
    command = GreetCommand()
    assert command.matches("hey")
    assert command.matches("good morning")
    assert command.matches("greet")


def test_greet_command_does_not_match_inside_unrelated_words(ctx, output):
    command = GreetCommand()
    assert command.matches("what's the history of rome") is False


def test_greet_command_answers_identity_question(ctx, output):
    command = GreetCommand()
    assert command.matches("what is your name")

    command.execute("what is your name", ctx)

    assert "JARVIS" in output.transcript[0]


def test_help_command_lists_registered_names(ctx, output):
    command = HelpCommand(["time", "date"])
    assert command.matches("what can you do")

    command.execute("what can you do", ctx)

    assert "time" in output.transcript[0]
    assert "date" in output.transcript[0]
