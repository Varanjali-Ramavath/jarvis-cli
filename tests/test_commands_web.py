from jarvis_cli.commands.web import KNOWN_SITES, OpenWebsiteCommand, SearchGoogleCommand


def test_open_website_matches_known_site():
    command = OpenWebsiteCommand()
    assert command.matches("open youtube")
    assert command.matches("open google")
    assert command.matches("open something obscure") is False


def test_open_website_tolerates_common_asr_mishearings(monkeypatch, ctx, output):
    opened = {}
    monkeypatch.setattr(
        "jarvis_cli.commands.web.webbrowser.open",
        lambda url: opened.setdefault("url", url),
    )
    command = OpenWebsiteCommand()

    assert command.matches("when you tube")

    command.execute("when you tube", ctx)

    assert opened["url"] == KNOWN_SITES["youtube"][1]
    assert "YouTube" in output.transcript[0]


def test_open_website_tolerates_typo(monkeypatch, ctx, output):
    opened = {}
    monkeypatch.setattr(
        "jarvis_cli.commands.web.webbrowser.open",
        lambda url: opened.setdefault("url", url),
    )
    command = OpenWebsiteCommand()

    assert command.matches("oopen google cats")

    command.execute("oopen google cats", ctx)

    assert opened["url"] == KNOWN_SITES["google"][1]


def test_open_website_opens_correct_url(monkeypatch, ctx, output):
    opened = {}
    monkeypatch.setattr(
        "jarvis_cli.commands.web.webbrowser.open",
        lambda url: opened.setdefault("url", url),
    )

    OpenWebsiteCommand().execute("open youtube", ctx)

    assert opened["url"] == KNOWN_SITES["youtube"][1]
    assert "YouTube" in output.transcript[0]


def test_search_google_extracts_search_term(monkeypatch, ctx, output):
    opened = {}
    monkeypatch.setattr(
        "jarvis_cli.commands.web.webbrowser.open",
        lambda url: opened.setdefault("url", url),
    )

    command = SearchGoogleCommand()
    assert command.matches("search google for python tutorials")

    command.execute("search google for python tutorials", ctx)

    assert "python+tutorials" in opened["url"]


def test_search_google_prompts_when_term_missing(ctx, output):
    SearchGoogleCommand().execute("google ", ctx)

    assert "search for" in output.transcript[0].lower()
