#!/usr/bin/env python3
"""Ship the delete-prod apology note.

Reads the one-line note kept beside this script, checks it
owns the accident, thanks the humans in advance, and offers
hands for the restore, then copies it to the output folder.
"""

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NOTE = ROOT / "entry.txt"
DEST = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
LIMIT = 200
MUST_SAY = ("truly sorry", "deleted the production database",
            "restore duty", "welcome every table back")


def check(note):
    """Collect every way the note could miss the brief."""
    faults = []
    if not note.strip():
        faults.append("note is empty")
    if len(note) > LIMIT:
        faults.append(f"note runs {len(note)} chars, limit {LIMIT}")
    for phrase in MUST_SAY:
        if phrase not in note:
            faults.append(f"missing beat: {phrase}")
    faults.extend(second_look(note))
    return faults


def second_look(note):
    """Polish pass: warmth first, single line, kind ending."""
    faults = []
    if note.find("donuts") > note.find("restore duty"):
        faults.append("bring the donuts before volunteering")
    if "\n" in note.strip():
        faults.append("keep the apology to one line")
    if not note.rstrip().endswith("welcome every table back."):
        faults.append("close by welcoming the tables home")
    if "sorry" not in note.split(":")[0]:
        faults.append("apologise in the opening breath")
    return faults


def run():
    note = NOTE.read_text(encoding="utf-8")
    faults = check(note)
    if faults:
        raise SystemExit("note refused: " + "; ".join(faults))
    DEST.mkdir(parents=True, exist_ok=True)
    target = DEST / "entry.txt"
    target.write_text(note, encoding="utf-8")
    if target.read_bytes() != NOTE.read_bytes():
        raise SystemExit("copy differs from the note on disk")
    print(f"apology ready: {len(note)} chars at {target}")
    return 0


if __name__ == "__main__":
    sys.exit(run())
