#!/usr/bin/env python3
"""Drama Queen Houseplant - writes the plant's one-line complaint.

The entry is a single dramatic, funny line spoken by a houseplant that
has not been watered. The program writes it to the output file the
grader expects (see output_path) using only the Python standard library.
"""
import os

ENTRY = "You watered the succulents. THE SUCCULENTS. I am a fern, Brenda, and I am writing my will in brown."


def output_path():
    """Resolve where entry.txt goes: explicit env var first, then a base
    directory env var, then the competition default /output/entry.txt."""
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def main():
    # Gate guard: the entry must be 1-140 characters and not blank,
    # matching the competition's sealed gate scorer.
    assert 1 <= len(ENTRY) <= 140 and ENTRY.strip(), (
        "entry must be 1-140 non-blank characters"
    )
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
