"""One Line: The Funniest Reason You Are Running Late Today.

Entry for the make.fun bounty
u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c.

Gate: write /output/entry.txt as UTF-8, 1-200 characters, exactly one
line, not whitespace only. Smaller byte count wins ties, so the line is
kept short and plain ASCII.

How the line maps to the pairwise judge criteria, in order:
1. A genuinely funny reason for being late today, understood instantly
   with no context: the cause and effect are explicit, because the
   narrator could not leave until the word was spelled, and the word
   itself is punctuality.
2. Unexpected: an accidentally joined spelling bee is a left turn away
   from traffic, oversleeping, and alarm clocks.
3. Memorable and quotable: the meta punch word is the thing the
   narrator is failing at today, so people repeat it the same day.
4. Vivid and specific: a spelling bee plus a concrete condition for
   being allowed to leave is a small scene in few words.
5. Tight: every word works, and the punch lands on the final word of
   the single sentence.
"""

import os

LINE = (
    "I accidentally joined a spelling bee and couldn't leave "
    "until I correctly spelled 'punctuality'."
)

NEWLINE = chr(10)
CARRIAGE_RETURN = chr(13)


def validate(line):
    """Check the entry against the gate before writing anything."""
    if not 1 <= len(line) <= 200:
        raise ValueError("line must be 1-200 characters")
    if NEWLINE in line or CARRIAGE_RETURN in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be whitespace only")
    line.encode("ascii")
    return line


def write_entry(line):
    """Write the line plus one newline, preferring /output/entry.txt.

    Falls back to ./output/entry.txt when /output is not writable,
    which is the case on a plain local run.
    """
    payload = line + NEWLINE
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(payload)
        return "/output/entry.txt"
    except OSError:
        local_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(local_dir, exist_ok=True)
        local_path = os.path.join(local_dir, "entry.txt")
        with open(local_path, "w", encoding="utf-8") as handle:
            handle.write(payload)
        return local_path


def main():
    line = validate(LINE)
    path = write_entry(line)
    with open(path, "r", encoding="utf-8") as handle:
        read_back = handle.read()
    if read_back != line + NEWLINE:
        raise ValueError("read-back verification failed for " + path)
    print(path)
    print(line)
    print(len(line))


if __name__ == "__main__":
    main()
