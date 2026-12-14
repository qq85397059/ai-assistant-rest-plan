"""Write one funny line about daily life with an AI assistant.

The entry is a single line of at most 140 characters, written as UTF-8
text to /output/entry.txt for the grader. Running the program again
writes exactly the same bytes.
"""

import os

# The joke: a caring reminder instantly becomes a project plan.
# Rest, but make it a deliverable.
ENTRY = (
    "My assistant reminded me to take a break, "
    "then sent a 14-step plan for resting correctly."
)


def output_path() -> str:
    """Return where the entry goes, preferring the grader's /output."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        # Plain local run without permission to create /output.
        return "entry.txt"


def check(entry: str) -> None:
    """Fail loudly rather than hand in a line the gate would refuse."""
    if not 1 <= len(entry) <= 140:
        raise ValueError("entry must be 1-140 characters")
    if "\n" in entry or not entry.strip():
        raise ValueError("entry must be one non-blank line")


def main() -> None:
    check(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
