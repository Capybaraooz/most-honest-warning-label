"""Write the warning label for humans to /output/entry.txt."""

import os

LINE = "Warning: requires eight hours of sleep, runs on five, and calls the resulting mood a personality."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod("/output", 0o755)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
