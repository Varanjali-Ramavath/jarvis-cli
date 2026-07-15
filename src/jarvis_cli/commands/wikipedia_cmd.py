"""Wikipedia summary lookup command."""

from __future__ import annotations

import wikipedia

from jarvis_cli.commands.base import Command, CommandContext
from jarvis_cli.logging_config import get_logger

logger = get_logger(__name__)


class WikipediaCommand(Command):
    """Handles explicit "wikipedia <topic>" lookups plus generic knowledge
    questions ("what is X", "who is X", "define X") that have no dedicated
    command of their own.
    """

    name = "wikipedia"
    _QUESTION_PREFIXES = ("what is ", "what's ", "who is ", "who's ", "what are ", "define ")

    def matches(self, query: str) -> bool:
        return "wikipedia" in query or query.startswith(self._QUESTION_PREFIXES)

    def execute(self, query: str, ctx: CommandContext) -> None:
        topic = query.replace("wikipedia", "")
        for prefix in self._QUESTION_PREFIXES:
            if topic.startswith(prefix):
                topic = topic[len(prefix):]
                break
        topic = topic.strip(" ?")
        if not topic:
            ctx.output.speak("What should I look up on Wikipedia?")
            return

        ctx.output.speak(f"Searching Wikipedia for {topic}")
        try:
            summary = wikipedia.summary(topic, sentences=2)
        except wikipedia.exceptions.DisambiguationError as exc:
            options = ", ".join(exc.options[:3])
            ctx.output.speak(f"That's ambiguous. Did you mean: {options}?")
            return
        except wikipedia.exceptions.PageError:
            ctx.output.speak(f"I couldn't find a Wikipedia page for {topic}")
            return
        except Exception:
            logger.exception("Wikipedia lookup failed for %r", topic)
            ctx.output.speak("I had trouble reaching Wikipedia")
            return

        ctx.output.speak(summary)
