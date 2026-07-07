"""Offline voice I/O backed by Vosk (speech-to-text) and pyttsx3 (text-to-speech).

Heavy, hardware-dependent imports (``sounddevice``, ``vosk``, ``pyttsx3``) are
kept out of this module's top level dependents where possible: importing this
module at all requires them, but the rest of the package (text mode, tests,
CI) never touches it, so those environments don't need audio hardware or the
~40MB speech model installed.
"""

from __future__ import annotations

import json
import os
import queue

from jarvis_cli.exceptions import SpeechModelNotFoundError
from jarvis_cli.io.base import InputEngine, OutputEngine
from jarvis_cli.logging_config import get_logger

logger = get_logger(__name__)


class VoskInputEngine(InputEngine):
    """Streams microphone audio through a Vosk recognizer and returns text."""

    def __init__(self, model_path: str, sample_rate: int = 16000) -> None:
        if not os.path.isdir(model_path):
            raise SpeechModelNotFoundError(
                f"Vosk model not found at '{model_path}'. Download one from "
                "https://alphacephei.com/vosk/models and point JARVIS_MODEL_PATH at it."
            )

        import sounddevice as sd
        from vosk import KaldiRecognizer, Model

        self._sd = sd
        self._sample_rate = sample_rate
        self._model = Model(model_path)
        self._recognizer_cls = KaldiRecognizer
        self._queue: queue.Queue[bytes] = queue.Queue()

    def _on_audio_block(self, indata, frames, time, status) -> None:  # noqa: ANN001
        if status:
            logger.warning("Audio input status: %s", status)
        self._queue.put(bytes(indata))

    def listen(self) -> str:
        recognizer = self._recognizer_cls(self._model, self._sample_rate)

        try:
            with self._sd.RawInputStream(
                samplerate=self._sample_rate,
                blocksize=8000,
                dtype="int16",
                channels=1,
                callback=self._on_audio_block,
            ):
                logger.info("Listening...")
                while True:
                    data = self._queue.get()
                    if recognizer.AcceptWaveform(data):
                        result = json.loads(recognizer.Result())
                        text = result.get("text", "").strip()
                        if text:
                            logger.info("Heard: %s", text)
                            return text.lower()
                        return ""
        except Exception:
            logger.exception("Voice input failed")
            return ""


class Pyttsx3OutputEngine(OutputEngine):
    """Speaks responses aloud via the system TTS engine."""

    def __init__(self, rate: int = 175) -> None:
        import pyttsx3

        self._engine = pyttsx3.init()
        self._engine.setProperty("rate", rate)

    def speak(self, text: str) -> None:
        logger.info("Speaking: %s", text)
        self._engine.say(text)
        self._engine.runAndWait()
