import pytest

from jarvis_cli.commands import build_default_registry
from jarvis_cli.commands.base import CommandContext
from jarvis_cli.config import JarvisConfig
from jarvis_cli.io.text import TextOutputEngine


@pytest.fixture
def output() -> TextOutputEngine:
    return TextOutputEngine()


@pytest.fixture
def ctx(output: TextOutputEngine) -> CommandContext:
    return CommandContext(output=output)


@pytest.fixture
def registry():
    return build_default_registry()


@pytest.fixture
def config() -> JarvisConfig:
    return JarvisConfig()
