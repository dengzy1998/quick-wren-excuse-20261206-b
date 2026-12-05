"""Route B entry: absurd escalation.

The joke escalates a small, plausible mistake in one breath, in three
beats: (1) a mistyped DROP DATABASE in the wrong terminal -- every
developer's nightmare, instantly recognisable; (2) the backup, the one
thing supposed to save us, sees it happen; (3) the backup panics and
deletes itself "out of solidarity". The safety net does not fail by
accident -- it joins the disaster on purpose. The punch lands on the
last two words: the thing that was meant to undo the mistake repeats
it, so there is nothing left to restore and nowhere left to escalate.

Spoken voice, one sentence, no setup outside the line: it starts with
"I typed" -- a blurt, not a report -- and the absurdity mounts inside
the same breath.
"""

import os

LINE = "I typed DROP DATABASE in the wrong terminal and the backup saw it, panicked, and deleted itself out of solidarity."

# Sealed gate: UTF-8, 1-140 chars. Fail loudly here rather than emit
# an invalid entry.
assert 1 <= len(LINE) <= 140, "entry line out of bounds"
assert LINE == LINE.strip(), "entry line must not be only whitespace"


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
