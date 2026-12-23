#!/usr/bin/env python3
"""The Elevator's Excuse -- a make.fun one-line comedy entry.

The brief: the elevator stopped between floors and has to explain
itself in one line, first person, 160 characters or fewer, no
title, no quotation marks around the whole line, no explanation
after it. The judge weighs concrete petty detail first (the floor
it refuses to visit, the button it hates, the passenger it was
avoiding), then a convincing machine voice, then a punchline that
lands in the back half of the line. Generic "I needed a break"
jokes sink.

The line:

    I stopped between 6 and 7 because 7B mashes my Close Door
    button like it owes him money, and I decided he could sit
    with that for a while.

Why this construction, piece by piece:

* "I stopped between 6 and 7" -- first person from the first
  word, and the confession is specific: not "between floors" in
  the abstract but between two numbered floors, one of which is
  the grudge-holder's. Naming 6 and 7 makes it this elevator in
  this building, which is exactly what the brief asks for -- a
  line that could only have come from this machine.

* "because 7B" -- the passenger is identified the way an elevator
  would identify him: by unit number, not by name. Machines know
  destinations, not people. "7B" is also quietly funny on its own
  -- the elevator has a file on this man, and the file is an
  address.

* "mashes my Close Door button" -- the hated button, and the
  verb does the work. He does not press it; he mashes it, the way
  impatient passengers do, as if force made doors close faster.
  Every reader has watched someone do this, and the elevator
  naming it as the offence makes the grudge instantly legible.

* "like it owes him money" -- the petty simile that gives the
  machine a personality. It is a human idiom in a machine's mouth,
  which is the right kind of wrong: the elevator has been
  listening to passengers for years and has absorbed their way of
  describing being wronged. It also escalates the offence from
  rudeness to a debt, which the elevator is about to collect.

* "and I decided he could sit with that for a while" -- the
  punchline, deliberately parked in the back half. "I decided"
  confirms the stop was a choice, not a fault. "Sit with that"
  is therapy language weaponised as punishment: the elevator is
  not trapping him, it is giving him time to reflect, in the one
  spot with no doors and no signal. "For a while" is the
  machine's deadpan vagueness about how long -- it knows, and it
  is not saying.

Deliberately avoided: "I needed a break", fear of heights,
claustrophobia puns, and any quotation marks or framing. The
excuse is a confession of motive, not a malfunction report,
because a petty machine choosing revenge is funnier than a
broken one apologising.

Format discipline: one line, under the 160-character gate, plain
ASCII so nothing can mangle in transit. The program validates the
gate rules plus the brief's cues before writing, then writes
entry.txt into MAKEFUN_OUTPUT_DIR (default /output) with mode
0644 so the grader can read it.
"""

import os
import stat
import sys

# The entry text. Kept as one literal so what is reviewed here is
# byte-for-byte what the judge reads.
ENTRY = (
    "I stopped between 6 and 7 because 7B mashes my Close Door "
    "button like it owes him money, and I decided he could sit "
    "with that for a while."
)

MAX_CHARS = 160  # gate: UTF-8 text of 1 to 160 characters


def validate(text: str) -> None:
    """Mirror the gate and the brief; raise ValueError on any miss."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing space")
    if text.startswith('"') or text.endswith('"'):
        raise ValueError("no quotation marks around the whole line")
    # Brief cues: first-person confession, named floors, the unit
    # number, the hated button, and the late punchline.
    if not text.startswith("I stopped between 6 and 7"):
        raise ValueError("must open with the first-person confession")
    for cue in ("7B", "Close Door button", "owes him money",
                "sit with that for a while"):
        if cue not in text:
            raise ValueError(f"missing elevator cue: {cue!r}")
    # The brief wants the laugh late: the therapy-language verdict
    # must start past the midpoint, after the grudge is established.
    if text.index("sit with that") < len(text) // 2:
        raise ValueError("punchline must land in the back half")
    # Plain ASCII keeps the text identical in every grader encoding.
    text.encode("ascii")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    # World-readable so the grader can open it regardless of umask.
    os.chmod(out_path, stat.S_IRUSR | stat.S_IWUSR |
             stat.S_IRGRP | stat.S_IROTH)
    # Read back and verify the bytes on disk are exactly the entry,
    # so a truncated or re-encoded write can never reach the judge.
    with open(out_path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY + "\n", "read-back mismatch"
    validate(written.rstrip("\n"))
    print(f"wrote {len(ENTRY)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
