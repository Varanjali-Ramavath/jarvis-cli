import pytest

from jarvis_cli.config import JarvisConfig
from jarvis_cli.exceptions import ConfigError


def test_defaults():
    config = JarvisConfig()
    assert config.assistant_name == "JARVIS"
    assert config.is_exit_phrase("please stop now")
    assert not config.is_exit_phrase("what time is it")


def test_from_env_overrides(monkeypatch):
    monkeypatch.setenv("JARVIS_ASSISTANT_NAME", "FRIDAY")
    monkeypatch.setenv("JARVIS_SAMPLE_RATE", "8000")

    config = JarvisConfig.from_env()

    assert config.assistant_name == "FRIDAY"
    assert config.sample_rate == 8000


def test_from_env_rejects_invalid_numbers(monkeypatch):
    monkeypatch.setenv("JARVIS_SAMPLE_RATE", "not-a-number")

    with pytest.raises(ConfigError):
        JarvisConfig.from_env()
