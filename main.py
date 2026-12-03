#!/usr/bin/env python3
"""Write the final boss name to /output/entry.txt.

The name is "Morvath the Unmaker": a hard, pronounceable invented
name paired with a title that hints at unmaking creation itself,
without leaning on familiar fantasy name parts.
"""

import os

NAME = "Morvath the Unmaker"


def validate(name: str) -> str:
    """Return name unchanged if it passes the gate, else raise ValueError."""
    if not name.strip():
        raise ValueError("name must not be only whitespace")
    if not 1 <= len(name) <= 60:
        raise ValueError("name must be 1-60 characters")
    if not 1 <= len(name.split()) <= 3:
        raise ValueError("name must be 1-3 words")
    return name


def main() -> None:
    name = validate(NAME)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(name + "\n")


if __name__ == "__main__":
    main()
