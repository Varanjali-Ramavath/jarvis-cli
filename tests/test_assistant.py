from jarvis_cli.assistant import Assistant
from jarvis_cli.commands import build_default_registry
from jarvis_cli.config import JarvisConfig
from jarvis_cli.exceptions import CommandExecutionError


def _make_assistant(output):
    config = JarvisConfig()
    registry = build_default_registry()
    return Assistant(config, input_engine=None, output_engine=output, registry=registry)


def test_handle_returns_false_on_exit_phrase(output):
    assistant = _make_assistant(output)

    assert assistant.handle("please exit") is False
    assert "Shutting down" in output.transcript[-1]


def test_handle_returns_true_and_dispatches_known_command(output):
    assistant = _make_assistant(output)

    assert assistant.handle("hello") is True
    assert "Hello" in output.transcript[-1]


def test_handle_reports_unrecognized_command(output):
    assistant = _make_assistant(output)

    assert assistant.handle("do a backflip") is True
    assert "didn't understand" in output.transcript[-1]


def test_handle_ignores_empty_query(output):
    assistant = _make_assistant(output)

    assert assistant.handle("") is True
    assert output.transcript == []


def test_handle_recovers_from_command_execution_error(monkeypatch, output):
    assistant = _make_assistant(output)

    def boom(query, ctx):
        raise CommandExecutionError("boom")

    monkeypatch.setattr(assistant._registry, "dispatch", boom)

    assert assistant.handle("time") is True
    assert "something went wrong" in output.transcript[-1].lower()
