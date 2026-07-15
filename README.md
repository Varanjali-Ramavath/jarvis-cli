# JARVIS CLI

An extensible, offline-capable voice assistant for the command line, built
around a plugin-style command architecture. Speech recognition runs fully
offline via [Vosk](https://alphacephei.com/vosk/) — no audio ever leaves the
machine — with a text-mode fallback for demos, scripting, and CI.

## Highlights

- **Plugin command architecture** — each capability (`time`, `wikipedia`,
  `open youtube`, ...) is an independent `Command` class with `matches()` /
  `execute()`. Adding a new capability never touches existing code.
- **Offline speech** — Vosk speech-to-text + `pyttsx3` text-to-speech, no
  network round-trip and no API key required.
- **Text mode** — `--mode text` (or `--once "<query>"`) runs the exact same
  command loop over stdin/stdout, so the assistant can be demoed or tested
  without a microphone.
- **Config via environment** — every runtime setting (`JARVIS_MODEL_PATH`,
  `JARVIS_SAMPLE_RATE`, ...) is overridable without touching code.
- **Fully tested** — 36 unit tests covering the registry, every command, the
  assistant loop, config, and CLI; zero reliance on real audio hardware.
- **CI** — GitHub Actions runs `ruff`, `mypy`, and `pytest` on every push
  across Python 3.10–3.12.

## Architecture

```
src/jarvis_cli/
├── cli.py                 # argparse entrypoint (voice/text mode, --once, --list-commands)
├── assistant.py            # listen -> dispatch -> respond loop
├── registry.py              # CommandRegistry: ordered plugin dispatch
├── config.py                 # JarvisConfig, environment-variable overrides
├── exceptions.py              # JarvisError hierarchy
├── logging_config.py           # centralized logging setup
├── io/
│   ├── base.py                  # InputEngine / OutputEngine interfaces
│   ├── voice.py                   # Vosk + pyttsx3 backend
│   └── text.py                     # stdin/stdout backend (demo + tests)
└── commands/
    ├── base.py                      # Command ABC + CommandContext
    ├── time_date.py, web.py, wikipedia_cmd.py, misc.py
    └── __init__.py                    # build_default_registry()
```

The assistant loop is decoupled from I/O behind `InputEngine`/`OutputEngine`
interfaces, so voice and text share one code path. Commands never talk to
`vosk`/`pyttsx3` directly — they only see a `CommandContext`, which keeps
each command trivially unit-testable.

## Installation

Voice mode needs two system-level audio libraries that pip can't install —
on Debian/Ubuntu:

```bash
sudo apt install portaudio19-dev espeak
```

(`portaudio19-dev` backs `sounddevice`'s microphone capture, `espeak` backs
`pyttsx3`'s text-to-speech. Text mode doesn't need either.)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

Download an offline Vosk model (e.g. `vosk-model-small-en-in-0.4` from
https://alphacephei.com/vosk/models), unzip it into the project root, and
point the assistant at it if the path differs from the default:

```bash
export JARVIS_MODEL_PATH=/path/to/vosk-model-small-en-in-0.4
```

## Usage

```bash
jarvis                          # voice mode (default)
jarvis --mode text              # type queries instead of speaking
jarvis --once "what time is it" # run a single query and exit
jarvis --list-commands          # show every registered command
```

Say (or type) things like:

- "what time is it" / "what's the date"
- "open youtube" / "open github" / "open gmail"
- "search google for rust async"
- "wikipedia ada lovelace"
- "stop" / "exit" to shut down

## Troubleshooting voice mode

If JARVIS starts but never seems to hear you, or you never hear a spoken
reply, check your OS audio config before assuming it's a code bug:

- `--log-level INFO` prints "Listening..." and "Heard: ..." lines so you can
  see whether speech is being captured at all.
- Confirm your OS's **default audio output** is actually the device you're
  listening on (e.g. `pactl get-default-sink` on Linux) — it may be routed
  to a disconnected Bluetooth device instead of your speakers.
- Confirm your **microphone isn't muted or over-boosted** — very high mic
  gain can clip the signal into flat noise that Vosk can't recognize as
  speech (check via `alsamixer` on Linux).

## Configuration

| Variable              | Default                      | Purpose                          |
|-----------------------|-------------------------------|-----------------------------------|
| `JARVIS_ASSISTANT_NAME` | `JARVIS`                     | Name used in spoken responses     |
| `JARVIS_MODEL_PATH`     | `vosk-model-small-en-in-0.4`  | Path to the offline Vosk model    |
| `JARVIS_SAMPLE_RATE`    | `16000`                       | Microphone sample rate (Hz)       |
| `JARVIS_TTS_RATE`       | `175`                         | Text-to-speech words-per-minute   |

## Development

```bash
pytest                       # run the test suite
pytest --cov=jarvis_cli      # with coverage
ruff check src tests         # lint
mypy src                     # type-check
```

## Extending

Add a new command by subclassing `Command` and registering it in
`commands/__init__.py::build_default_registry`:

```python
class WeatherCommand(Command):
    name = "weather"

    def matches(self, query: str) -> bool:
        return "weather" in query

    def execute(self, query: str, ctx: CommandContext) -> None:
        ctx.output.speak("It's sunny, as always, in the cloud.")
```

## License

MIT
