"""Exception hierarchy for jarvis_cli."""


class JarvisError(Exception):
    """Base class for all jarvis_cli errors."""


class ConfigError(JarvisError):
    """Raised when configuration is invalid or cannot be loaded."""


class SpeechModelNotFoundError(JarvisError):
    """Raised when the offline speech recognition model cannot be located."""


class CommandExecutionError(JarvisError):
    """Raised when a command fails while executing."""
