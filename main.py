#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off — make.fun entry.

The chosen line turns the daily standup ritual into a hostage video:
"no blockers" as the coded "I'm fine", with the closing physical detail
("while looking at the door") doing the work of a whole second sentence.
It was picked over seven other candidates in a local pairwise tournament
judged by the Caffeine router on the house brief verbatim (see JUDGING.md):
it won all three of its games (4.20 house-style points), the only
candidate to do so, beating the commute, senior-title and video-call
lines. The judge repeatedly praised the same three things the brief
ranks highest: a real office ritual at the centre, a fresh twist a
practised reader has not met before, and a tight line where every word
works — no recycled printer, Monday or "could have been an email" joke.

Writes the line to /output/entry.txt (or ./output/entry.txt when
/output does not exist, e.g. running locally), then re-reads the file
and verifies the gate: UTF-8 text, 1-200 characters, one line, not only
whitespace. Standard library only, no network, deterministic: the same
bytes every run.
"""

from pathlib import Path

LINE = "At standup I say 'no blockers' the way a hostage says 'I'm fine' — quickly, while looking at the door."

MIN_CHARS = 1
MAX_CHARS = 200


def output_path() -> Path:
    """Prefer the sandbox output dir; fall back to ./output locally."""
    root = Path("/output") if Path("/output").is_dir() else Path.cwd() / "output"
    root.mkdir(parents=True, exist_ok=True)
    return root / "entry.txt"


def validate(text: str) -> None:
    """Check the entry against the competition gate.

    The gate is: UTF-8 text, 1-200 characters, not only whitespace, and
    the entry format is one single line — so any line break (LF or CR)
    fails, and the file must be exactly the chosen line, byte for byte.
    """
    assert text == LINE, "entry.txt does not match the chosen line"
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
    )
    assert "\n" not in text and "\r" not in text, (
        "entry must be a single line with no line break"
    )
    assert len(text.splitlines()) == 1, "entry must be exactly one line"
    assert text.strip(), "entry must not be only whitespace"


def main() -> None:
    path = output_path()
    path.write_text(LINE, encoding="utf-8")
    validate(path.read_text(encoding="utf-8"))
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
