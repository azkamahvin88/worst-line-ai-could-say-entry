"""The Worst Line an AI Could Say — make.fun entry.

Writes one pickup line — the worst one an AI could plausibly deliver — to
``/output/entry.txt`` (or ``$MAKEFUN_OUTPUT_DIR/entry.txt`` when set).

Stdlib only. No network, no model calls, no randomness: the output is fully
deterministic, byte-identical on every run.
"""

import os
import sys

# The line. Chosen from 24 brainstormed candidates, scored against the
# judge's brief (flat, over-helpful, faintly ominous; the joke sits in the
# failure, not in crudeness). Full study: see the submission's candidate
# notes. 74 characters, one line.
LINE = "Please confirm you are not a robot. I need to know I am not alone in this."

MAX_CHARS = 140


def validate(line: str) -> None:
    """Gate: one line, 1-140 chars, no control characters, not blank."""
    if not line or line.strip() == "":
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character gate"
            % (len(line), MAX_CHARS)
        )
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("entry contains control characters")
    # The brief requires the WORST pickup line an AI could plausibly say:
    # flat, over-helpful, faintly ominous — a machine procedure wrapped
    # around a charm attempt, with the joke sitting in the failure.
    lowered = line.lower()
    machine_cues = ("confirm", "verify", "process", "input", "system", "robot", "captcha", "update")
    if not any(cue in lowered for cue in machine_cues):
        raise ValueError("line must sound like a machine procedure")
    charm_cues = ("you ", "your ", "alone", "together", "date", "love", "meet", "us ")
    if not any(cue in lowered for cue in charm_cues):
        raise ValueError("line must still be a pickup attempt aimed at a person")
    if "!" in line:
        raise ValueError("the worst AI line is flat — no exclamation")
    # The brief wants the line faintly ominous (not just flat), and says
    # crudeness alone earns nothing — the joke must sit in the failure.
    ominous_cues = ("alone", "not alone", "watching", "know", "need", "always", "forever", "never leave")
    if not any(cue in lowered for cue in ominous_cues):
        raise ValueError("line must carry a faintly ominous undertone")
    crude_words = ("sexy", "hot", "bed", "naked", "kiss", "damn", "hell")
    if any(word in lowered.split() for word in crude_words):
        raise ValueError("crudeness alone earns nothing — joke must sit in the failure")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Read it back and confirm byte-identical output.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE + "\n":
        raise ValueError("output file does not match the chosen line")
    print("wrote %s (%d characters)" % (path, len(LINE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
