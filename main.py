"""The One-Liner Room: Funniest Programmer Joke.

Writes a single one-line programmer joke to /output/entry.txt.
Pure Python standard library, no dependencies.
"""

from pathlib import Path

JOKE = "I renamed the variable, fixed the bug, and broke twelve tests that were only passing because of the typo."


def main() -> None:
    # The gate allows 1-140 characters; fail loudly instead of
    # shipping an invalid entry.
    if not 1 <= len(JOKE) <= 140:
        raise ValueError(f"joke is {len(JOKE)} characters, must be 1-140")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
