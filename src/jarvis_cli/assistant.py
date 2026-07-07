"""The assistant loop: wires an input engine, output engine, and command registry together."""

from __future__ import annotations

from jarvis_cli.commands.base import CommandContext
from jarvis_cli.config import JarvisConfig
from jarvis_cli.exceptions import CommandExecutionError
from jarvis_cli.io.base import InputEngine, OutputEngine
from jarvis_cli.logging_config import get_logger
from jarvis_cli.registry import CommandRegistry

logger = get_logger(__name__)


class Assistant:
    """Runs the listen -> dispatch -> respond loop until an exit phrase is heard."""

    def __init__(
        self,
        config: JarvisConfig,
        input_engine: InputEngine,
        output_engine: OutputEngine,
        registry: CommandRegistry,
    ) -> None:
        self._config = config
        self._input = input_engine
        self._output = output_engine
        self._registry = registry
        self._ctx = CommandContext(output=output_engine)

    def handle(self, query: str) -> bool:
        """Process a single query. Returns False if the assistant should stop."""
        query = query.strip().lower()
        if not query:
            return True

        if self._config.is_exit_phrase(query):
            self._output.speak(f"Shutting down {self._config.assistant_name}")
            return False

        try:
            handled = self._registry.dispatch(query, self._ctx)
        except CommandExecutionError as exc:
            logger.error("Command failed: %s", exc)
            self._output.speak("Sorry, something went wrong running that command.")
            return True

        if not handled:
            self._output.speak("Sorry, I didn't understand that command.")
        return True

    def run(self) -> None:
        self._output.speak(f"{self._config.assistant_name} is now starting")
        try:
            while self.handle(self._input.listen()):
                pass
        except KeyboardInterrupt:
            self._output.speak(f"Shutting down {self._config.assistant_name}")
