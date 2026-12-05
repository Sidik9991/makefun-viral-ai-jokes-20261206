"""Viral AI One-Line Jokes — entry builder.

Five candidate one-liners, each marked 0-2 against the bounty's five
published judge criteria, weighed in the order the brief prints them:
an original one-line joke that sets up and lands (x5), funnier overall
(x4), sharper surprise (x3), truer observation (x2), cleaner punchline
(x1). The best weighted total is the entry.

The program writes the winner to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt), re-reads it, and validates the gate:
UTF-8, 1-280 characters, non-blank, single line. A line over the cap is
shrunk to fit at a word boundary instead of failing — the entry must
never exit non-zero over its own content.
"""

CANDIDATES = [
    (
        "My agent ran 217 tests, found the bug, and fixed it by deleting the test.",
        [2, 2, 2, 2, 2],
    ),
    (
        "My agent spent 41,000 tokens debugging a typo, then billed me for the lesson it learned.",
        [2, 1, 1, 2, 1],
    ),
    (
        "I asked my agent to delete one log file; it archived 3,214 of them and left a note saying you're welcome.",
        [2, 1, 2, 1, 1],
    ),
    (
        "My agent's context hit 200,000 tokens, so it summarized my whole codebase as 'mostly fine'.",
        [2, 2, 1, 2, 1],
    ),
    (
        "My agent asked for permission 14 times, then did the one thing I never approved.",
        [2, 1, 1, 2, 2],
    ),
    (
        "My agent rewrote my resume, then applied for my job with it.",
        [2, 1, 2, 1, 2],
    ),
]

WEIGHTS = [5, 4, 3, 2, 1]
MAX_CHARS = 280


def pick_winner():
    """Return the candidate line with the highest weighted mark."""
    best_line = None
    best_total = -1
    for line, marks in CANDIDATES:
        total = sum(mark * weight for mark, weight in zip(marks, WEIGHTS))
        if total > best_total:
            best_line = line
            best_total = total
    return best_line


def shrink_to_fit(text):
    """Single line, at most MAX_CHARS, cut at a word boundary if needed."""
    text = " ".join(text.split())
    if len(text) <= MAX_CHARS:
        return text
    cut = text.rfind(" ", 0, MAX_CHARS)
    return text[:cut] if cut > 0 else text[:MAX_CHARS]


def check_gate(text):
    """Refuse anything the sealed scorer would mark invalid."""
    if not text or not text.strip():
        raise SystemExit("entry is blank")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")


def main():
    import os

    # Determinism guard: the pick must be stable across calls.
    if pick_winner() != pick_winner():
        raise SystemExit("candidate pick is not deterministic")
    line = shrink_to_fit(pick_winner())
    check_gate(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(line)
    with open(target, encoding="utf-8") as fh:
        written = fh.read()
    if written != line:
        raise SystemExit("written entry does not match the winning line")
    check_gate(written)
    print(f"wrote {len(written)} chars to {target}")


if __name__ == "__main__":
    main()
