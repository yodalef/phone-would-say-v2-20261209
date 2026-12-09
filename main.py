"""Phone Would Say v2 - one line in the phone's own voice.

The joke: the alarm does its job perfectly every morning and its
only reward is being thrown across the room before it finishes ringing.
"""

import os

# The phone's complaint, in its own voice.
# The alarm never gets thanked, only thrown - that is the whole joke.
PHONE_LINE = (
    "I drag you out of bed on time every single morning, and my thanks "
    "is being hurled across the bedroom before I have even finished ringing."
)

# The competition's hard limit for the entry text.
MAX_CHARS = 200


def check_line(line, limit):
    """Make sure the line fits the gate before writing it out."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("entry line must not be blank")
    if len(stripped) > limit:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(stripped), limit)
        )
    if "\n" in stripped:
        raise ValueError("entry must be a single line")
    return stripped


def main():
    entry = check_line(PHONE_LINE, MAX_CHARS)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(entry)
    print("wrote %d characters to %s" % (len(entry), target))


if __name__ == "__main__":
    main()
