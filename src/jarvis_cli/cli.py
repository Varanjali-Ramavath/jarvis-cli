"""Command-line entrypoint for jarvis_cli."""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence

from jarvis_cli.assistant import Assistant
from jarvis_cli.commands import build_default_registry
from jarvis_cli.config import JarvisConfig
from jarvis_cli.exceptions import JarvisError
from jarvis_cli.io.base import InputEngine, OutputEngine
from jarvis_cli.logging_config import configure_logging, get_logger

logger = get_logger(__name__)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="jarvis",
        description="JARVIS - an extensible, offline-capable voice assistant.",
    )
    parser.add_argument(
        "--mode",
        choices=("voice", "text"),
        default="voice",
        help="Input/output backend. 'text' runs without a microphone (default: voice).",
    )
    parser.add_argument(
        "--once",
        metavar="QUERY",
        help="Run a single query non-interactively and exit (implies --mode text).",
    )
    parser.add_argument(
        "--list-commands",
        action="store_true",
        help="Print the names of all registered commands and exit.",
    )
    parser.add_argument(
        "--log-level",
        default="WARNING",
        choices=("DEBUG", "INFO", "WARNING", "ERROR"),
        help="Logging verbosity (default: WARNING).",
    )
    return parser


def _build_io(mode: str, config: JarvisConfig) -> tuple[InputEngine, OutputEngine]:
    if mode == "text":
        from jarvis_cli.io.text import TextInputEngine, TextOutputEngine

        return TextInputEngine(), TextOutputEngine()

    from jarvis_cli.io.voice import Pyttsx3OutputEngine, VoskInputEngine

    return (
        VoskInputEngine(config.model_path, config.sample_rate),
        Pyttsx3OutputEngine(config.tts_rate),
    )


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    configure_logging(args.log_level)

    config = JarvisConfig.from_env()
    registry = build_default_registry()

    if args.list_commands:
        for command in registry.commands():
            print(command.name)
        return 0

    mode = "text" if args.once else args.mode

    try:
        input_engine, output_engine = _build_io(mode, config)
    except JarvisError as exc:
        logger.error("%s", exc)
        return 1

    assistant = Assistant(config, input_engine, output_engine, registry)

    if args.once:
        assistant.handle(args.once)
        return 0

    assistant.run()
    return 0


if __name__ == "__main__":
    sys.exit(main())
