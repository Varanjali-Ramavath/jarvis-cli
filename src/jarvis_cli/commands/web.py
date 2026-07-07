"""Website navigation commands."""

from __future__ import annotations

import webbrowser

from jarvis_cli.commands.base import Command, CommandContext

KNOWN_SITES: dict[str, tuple[str, str]] = {
    "youtube": ("YouTube", "https://youtube.com"),
    "google": ("Google", "https://google.com"),
    "gmail": ("Gmail", "https://mail.google.com"),
    "github": ("GitHub", "https://github.com"),
    "stack overflow": ("Stack Overflow", "https://stackoverflow.com"),
}


class OpenWebsiteCommand(Command):
    """Handles "open <site>" for a small, extensible table of known sites."""

    name = "open_website"

    def matches(self, query: str) -> bool:
        return query.startswith("open ") and self._site_for(query) is not None

    def execute(self, query: str, ctx: CommandContext) -> None:
        site = self._site_for(query)
        assert site is not None  # guaranteed by matches()
        display_name, url = KNOWN_SITES[site]
        webbrowser.open(url)
        ctx.output.speak(f"Opening {display_name}")

    def _site_for(self, query: str) -> str | None:
        for site in KNOWN_SITES:
            if site in query:
                return site
        return None


class SearchGoogleCommand(Command):
    """Handles "search google for <query>" / "google <query>"."""

    name = "search_google"
    _TRIGGERS = ("search google for ", "google search for ", "google ")

    def matches(self, query: str) -> bool:
        return any(query.startswith(t) for t in self._TRIGGERS)

    def execute(self, query: str, ctx: CommandContext) -> None:
        for trigger in self._TRIGGERS:
            if query.startswith(trigger):
                search_term = query[len(trigger):].strip()
                break
        else:
            search_term = query

        if not search_term:
            ctx.output.speak("What would you like me to search for?")
            return

        webbrowser.open(f"https://www.google.com/search?q={search_term.replace(' ', '+')}")
        ctx.output.speak(f"Searching Google for {search_term}")
