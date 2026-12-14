"""Taste of Home entry writer.

Writes a single one-line, one-trick entry to entry.txt.
The entry text is validated for length before it is written,
so an over-long or empty line fails loudly instead of
silently producing an invalid submission.
"""

import os

ENTRY = "Mum's sambal eggs: never wash the wok — crack eggs into its leftover red oil, let chilli lace the whites until crisp and sizzling, then eat on rice before Dad claims the pan."

MIN_LENGTH = 1
MAX_LENGTH = 200


def validate_entry(text):
    """Return text unchanged if it is a valid single line.

    Raises ValueError when the text is empty, longer than
    MAX_LENGTH characters, or spans more than one line.
    """
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry length {len(text)} outside "
            f"{MIN_LENGTH}-{MAX_LENGTH} characters"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def write_entry(text):
    """Validate text and write it to entry.txt.

    Prefers /output/entry.txt and falls back to a local
    output/entry.txt when /output cannot be created.
    Returns the path that was written.
    """
    validated = validate_entry(text)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(validated)
    return out_path


def main():
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
