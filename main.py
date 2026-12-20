"""After the fifth snooze, the alarm clock finally texts back."""

from pathlib import Path

LINE = (
    "Fifth snooze? Bold. Your 9 a.m. meeting just texted me "
    "'good luck' and your blanket is filing for custody."
)


def deliver() -> None:
    """Write the text where the judge reads it."""
    assert "\n" not in LINE, "one line only"
    assert len(LINE) < 140, "the brief caps the line under 140 characters"
    outbox = Path("/output/entry.txt")
    outbox.parent.mkdir(parents=True, exist_ok=True)
    outbox.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    deliver()
