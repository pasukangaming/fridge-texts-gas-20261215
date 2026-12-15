"""The Fridge Texts at 3AM - one line from a fridge that has seen enough.

Writes the entry text to /output/entry.txt for the make.fun gate
(UTF-8, 1-160 characters, not only whitespace).
"""

import os
import shutil

ENTRY = (
    "You've opened me six times tonight. "
    "The cheese isn't going to text you back either."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def clear_output_contents(directory):
    """Remove only the contents of the output dir, never the dir itself."""
    try:
        names = os.listdir(directory)
    except OSError:
        return
    for name in names:
        path = os.path.join(directory, name)
        try:
            if os.path.isdir(path) and not os.path.islink(path):
                shutil.rmtree(path, ignore_errors=True)
            else:
                os.remove(path)
        except OSError:
            # Permission hiccups on stale files must not stop the entry.
            pass


def validated_entry():
    """Return the entry line, refusing anything the gate would reject."""
    text = ENTRY.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    return text


def main():
    text = validated_entry()
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
    except OSError:
        pass
    clear_output_contents(OUTPUT_DIR)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
