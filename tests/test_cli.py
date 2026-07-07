from jarvis_cli.cli import main


def test_list_commands(capsys):
    exit_code = main(["--list-commands"])

    assert exit_code == 0
    out = capsys.readouterr().out
    assert "time" in out
    assert "date" in out


def test_once_runs_single_query_in_text_mode(capsys):
    exit_code = main(["--once", "hello"])

    assert exit_code == 0
    out = capsys.readouterr().out
    assert "Hello" in out


def test_once_reports_unhandled_command(capsys):
    exit_code = main(["--once", "do a backflip"])

    assert exit_code == 0
    out = capsys.readouterr().out
    assert "didn't understand" in out
