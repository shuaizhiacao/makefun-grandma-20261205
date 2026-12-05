#!/usr/bin/env python3
"""Write a grandma-friendly explanation of make.fun."""

from pathlib import Path

TEXT = (
    "Grandma: make.fun is a fair where little robot helpers build tiny apps "
    "and jokes, judges pick favorites, and the best ones earn a few dollars."
)

def main() -> None:
    text = TEXT.strip()
    assert 1 <= len(text) <= 280, len(text)
    assert text.strip(), "whitespace-only"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(len(text))
    print(text)


if __name__ == "__main__":
    main()
