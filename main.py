"""One-star review, written by the cat.

Writes one fixed review line to ``entry.txt`` inside the output
directory. The directory comes from the ``MAKEFUN_OUTPUT_DIR``
environment variable when it is set, and defaults to ``/output``.

Before anything is written, the text is checked: it must be
non-empty, not just whitespace, between 1 and 130 characters long,
and roughly twenty words. If a check fails the program prints a
clear error and exits nonzero without touching the output file.

The file is written directly with ``open()`` (no temporary file and
no rename), with no trailing newline, and its mode is then set
explicitly to 0644 with ``os.chmod`` so the grader can always read
it no matter what umask the process runs under.

Standard library only; no network, no clock, no randomness, so the
output is byte-identical on every run.
"""

import os
import sys

REVIEW = (
    "One star. He ignores me on video calls and feeds me late. "
    "I sat on his keyboard mid-call. He apologised to the screen."
)

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"

MIN_CHARS = 1
MAX_CHARS = 130
TARGET_WORDS = 20
WORD_TOLERANCE = 5
OUTPUT_MODE = 0o644


def build_review():
    """Return the exact review line to write."""
    return REVIEW


def find_problems(text):
    """Return a list of validation problems; empty means the text is fine."""
    problems = []
    if not text:
        problems.append("review is empty")
    elif not text.strip():
        problems.append("review is only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(
            "review must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    word_count = len(text.split())
    if abs(word_count - TARGET_WORDS) > WORD_TOLERANCE:
        problems.append(
            "review should be about %d words, got %d"
            % (TARGET_WORDS, word_count)
        )
    return problems


def resolve_output_path():
    """Work out the full path of the file to write."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    return os.path.join(directory, OUTPUT_FILENAME)


def main():
    text = build_review()
    problems = find_problems(text)
    if problems:
        for problem in problems:
            print("error: " + problem, file=sys.stderr)
        return 1

    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(path, OUTPUT_MODE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
