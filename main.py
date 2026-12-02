"""Emit the human warning label to /output/entry.txt."""

from pathlib import Path

LABEL = "Warning: requires eight hours of sleep, runs on five, and calls the resulting mood a personality."


def emit() -> Path:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LABEL + "\n", encoding="utf-8")
    target.parent.chmod(0o755)
    target.chmod(0o644)
    return target


if __name__ == "__main__":
    emit()
