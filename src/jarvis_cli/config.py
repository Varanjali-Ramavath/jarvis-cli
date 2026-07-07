"""Runtime configuration for jarvis_cli.

Settings can be supplied via environment variables (prefixed ``JARVIS_``) or
overridden programmatically / via CLI flags. Centralizing configuration here
keeps the rest of the codebase free of magic strings and ``os.environ`` calls.
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field

from jarvis_cli.exceptions import ConfigError

DEFAULT_MODEL_PATH = "vosk-model-small-en-in-0.4"
DEFAULT_SAMPLE_RATE = 16000
DEFAULT_TTS_RATE = 175
DEFAULT_EXIT_WORDS = ("stop", "exit", "quit")
DEFAULT_ASSISTANT_NAME = "JARVIS"


def _env(name: str, default: str) -> str:
    return os.environ.get(f"JARVIS_{name}", default)


@dataclass(frozen=True)
class JarvisConfig:
    """Immutable configuration snapshot for a single assistant run."""

    assistant_name: str = DEFAULT_ASSISTANT_NAME
    model_path: str = DEFAULT_MODEL_PATH
    sample_rate: int = DEFAULT_SAMPLE_RATE
    tts_rate: int = DEFAULT_TTS_RATE
    exit_words: tuple[str, ...] = field(default_factory=lambda: DEFAULT_EXIT_WORDS)

    @classmethod
    def from_env(cls) -> JarvisConfig:
        """Build a config, letting ``JARVIS_*`` environment variables override defaults."""
        try:
            sample_rate = int(_env("SAMPLE_RATE", str(DEFAULT_SAMPLE_RATE)))
            tts_rate = int(_env("TTS_RATE", str(DEFAULT_TTS_RATE)))
        except ValueError as exc:
            raise ConfigError(f"Invalid numeric configuration value: {exc}") from exc

        return cls(
            assistant_name=_env("ASSISTANT_NAME", DEFAULT_ASSISTANT_NAME),
            model_path=_env("MODEL_PATH", DEFAULT_MODEL_PATH),
            sample_rate=sample_rate,
            tts_rate=tts_rate,
        )

    def is_exit_phrase(self, query: str) -> bool:
        """Return True if ``query`` contains one of the configured exit words."""
        return any(word in query for word in self.exit_words)
