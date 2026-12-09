#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint: one original line of comedy.

The program measures itself -- its own line count, comment count, TODO
count and longest line -- and weaves those numbers into the joke, so the
code accounts for the entry text. Stdlib only, no clock, no network, no
randomness: the same file always writes the same line.
"""

import os

MIN_WORDS = 35
MAX_WORDS = 45


def measure_self():
    """Measure this file: lines, comments, TODOs, longest line."""
    with open(__file__, encoding="utf-8") as fh:
        lines = fh.read().splitlines()
    comments = [line for line in lines if line.strip().startswith("#")]
    todos = [line for line in lines if "TODO" in line]
    longest = max(len(line) for line in lines)
    checks = [line for line in lines if line.startswith("def check_")]
    return {
        "lines": len(lines),
        "comments": len(comments),
        "todos": len(todos),
        "longest": longest,
        "checks": len(checks),
    }


# Self-measurements feed the joke: longest line = password length.
# Comment count = factory resets survived.
def build_line(stats):
    """Assemble the one-liner, weaving the self-measurements in."""
    return (
        "Our Wi-Fi password is a sticky note under the router, "
        "%d characters of keyboard smash, and the guest network is "
        "'password' \u2014 after %d factory resets we agreed the router "
        "knows us better than we do: it remembers the password, "
        "and I never have." % (stats["longest"], stats["comments"])
    )


# One line, one sentence, squarely about the Wi-Fi password.
def check_line(line):
    """Verify the finished line against the entry rules."""
    words = line.split()
    count = len(words)
    if not MIN_WORDS <= count <= MAX_WORDS:
        raise ValueError(
            "word count %d outside %d-%d" % (count, MIN_WORDS, MAX_WORDS)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.endswith("."):
        raise ValueError("line must end with a period")
    if line.count(".") != 1:
        raise ValueError("line must be exactly one sentence")
    # The two woven numbers must be the measured ones, and sane: the
    # password length is this file's longest line, the resets its
    # comment count. Both appear as bare numbers in the line.
    numbers = [int(tok) for tok in words if tok.isdigit()]
    if len(numbers) != 2:
        raise ValueError("line must weave in exactly two numbers")
    password_len, resets = numbers
    if not 20 <= password_len <= 200:
        raise ValueError("password length %d implausible" % password_len)
    if not 1 <= resets <= 20:
        raise ValueError("reset count %d implausible" % resets)
    for phrase in ("Wi-Fi", "password", "sticky note", "guest network",
                   "factory reset", "router"):
        if phrase not in line:
            raise ValueError("line must mention %r" % phrase)
    return count


def main():
    stats = measure_self()
    line = build_line(stats)
    count = check_line(line)
    print(line)
    print("words: %d | self: %d lines, %d comments, %d TODOs, "
          "longest line %d, %d checks"
          % (count, stats["lines"], stats["comments"], stats["todos"],
             stats["longest"], stats["checks"]))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    # Trailing newline: the file holds exactly one line.
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print("wrote %s" % path)


if __name__ == "__main__":
    main()
