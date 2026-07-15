import wikipedia

from jarvis_cli.commands.wikipedia_cmd import WikipediaCommand


def test_wikipedia_command_matches():
    assert WikipediaCommand().matches("wikipedia python programming language")


def test_wikipedia_command_speaks_summary(monkeypatch, ctx, output):
    monkeypatch.setattr(wikipedia, "summary", lambda topic, sentences: f"Summary of {topic}")

    WikipediaCommand().execute("wikipedia python", ctx)

    assert output.transcript[-1] == "Summary of python"


def test_wikipedia_command_handles_disambiguation(monkeypatch, ctx, output):
    def raise_disambiguation(topic, sentences):
        options = ["Python (language)", "Python (snake)"]
        raise wikipedia.exceptions.DisambiguationError(topic, options)

    monkeypatch.setattr(wikipedia, "summary", raise_disambiguation)

    WikipediaCommand().execute("wikipedia python", ctx)

    assert "ambiguous" in output.transcript[-1].lower()


def test_wikipedia_command_handles_page_not_found(monkeypatch, ctx, output):
    def raise_page_error(topic, sentences):
        raise wikipedia.exceptions.PageError(topic)

    monkeypatch.setattr(wikipedia, "summary", raise_page_error)

    WikipediaCommand().execute("wikipedia asdkjhaskjdh", ctx)

    assert "couldn't find" in output.transcript[-1].lower()


def test_wikipedia_command_prompts_when_topic_missing(ctx, output):
    WikipediaCommand().execute("wikipedia", ctx)

    assert "look up" in output.transcript[-1].lower()


def test_wikipedia_command_matches_generic_questions():
    command = WikipediaCommand()
    assert command.matches("what is debate")
    assert command.matches("who is barack obama")
    assert command.matches("define entropy")


def test_wikipedia_command_answers_generic_question(monkeypatch, ctx, output):
    monkeypatch.setattr(wikipedia, "summary", lambda topic, sentences: f"Summary of {topic}")

    WikipediaCommand().execute("what is debate", ctx)

    assert output.transcript[-1] == "Summary of debate"
