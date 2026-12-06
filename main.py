#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes exactly one funny line (at most 280 characters) spoken by a
quantum computer to /output/entry.txt, with local fallbacks.

The program holds a small pool of original candidate lines and picks
one with a fixed scoring rule. There is no randomness, no network use,
and no input, so every run writes the same bytes.
"""

from pathlib import Path

# Original candidate lines, each written for this entry.
# They avoid the first obvious gags (a cat that is alive and dead,
# a dating joke about entanglement, a speed joke about uncertainty)
# and lean on how a quantum computer actually lives: it holds many
# possibilities, measurement forces one answer, interference cancels
# amplitudes, and warmth or a stray vibration ruins the state.
CANDIDATES = [
    "I rehearsed every possible answer, then you measured me and I had to pretend the one I blurted out was the plan all along.",
    # Sharpened after the first run: the earlier draft ended on a
    # social pleasantry ("asks how it's going"). Ending on being
    # forced to pick one answer states the measurement joke in
    # plain words and sets up the contrast with a trillion
    # possibilities, so the line lands without naming any physics.
    "I can explore a trillion possibilities before breakfast, provided nobody breathes near me, opens my fridge, or asks me to pick one.",
    "I can explore a trillion possibilities before breakfast, provided nobody breathes near me, opens my fridge, or asks how it's going.",
    "I don't make mistakes. I make all of them in parallel and let interference cancel the embarrassing ones before you notice.",
    "I am not slow. I am waiting for all my wrong answers to interfere destructively so the right one can get a word in.",
    "My therapist says I collapse under observation, which is rude, because that is literally my job description.",
    "I need a fridge colder than deep space and a thousand backup qubits just to remember one thought, and you want me to break encryption before lunch?",
    "I tried to keep an open mind, but every time someone checks, it snaps shut on exactly one opinion.",
    "My worst nightmare is not a wrong answer. It is a warm room and a curious intern with a flashlight.",
    "Entanglement is great until my partner qubit changes state in another lab and I have to act like I meant to do that too.",
]

# Words that mark a turn of wit: a setup that pivots.
# "pick one" is the measurement pivot in plain language: many
# possibilities held at once, one answer forced out.
TURN_WORDS = ("then", "provided", "before", "until", "but", "pretend", "act like", "pick one")

# Concrete, physical details a quantum computer would notice.
CONCRETE_WORDS = ("fridge", "breakfast", "flashlight", "room", "lab", "lunch", "mind")

# Jargon used as a crutch. A line that needs these words to be funny
# is a pun bolted onto physics, so each one costs points.
JARGON_WORDS = ("superposition", "entanglement", "schrödinger", "qubit", "heisenberg", "uncertainty")


def score(line: str) -> int:
    """Fixed score for one candidate. Higher is sharper."""
    text = line.lower()
    points = 0

    # First person, speaking as the machine itself.
    if text.startswith("i ") or text.startswith("my "):
        points += 4

    # A pivot in the sentence earns the laugh.
    for word in TURN_WORDS:
        if word in text:
            points += 2

    # Specific physical details beat abstract claims.
    for word in CONCRETE_WORDS:
        if word in text:
            points += 2

    # Jargon for its own sake does not count.
    for word in JARGON_WORDS:
        if word in text:
            points -= 3

    # Length sweet spot: long enough for a setup and a turn,
    # short enough to land in one breath.
    length = len(line)
    if 90 <= length <= 150:
        points += 5
    elif length > 180:
        points -= 4

    # A question mark asks the reader to finish the joke.
    if line.endswith("?"):
        points -= 2

    return points


def pick() -> str:
    """Return the highest scoring candidate, ties broken by order."""
    best_line = CANDIDATES[0]
    best_score = score(best_line)
    for line in CANDIDATES[1:]:
        value = score(line)
        if value > best_score:
            best_line = line
            best_score = value
    return best_line


def validate(line: str) -> str:
    """Hold the line to the gate: one line, 1 to 280 characters."""
    cleaned = " ".join(line.split())
    if not cleaned:
        raise ValueError("entry line is empty")
    if len(cleaned) > 280:
        raise ValueError(f"entry line is {len(cleaned)} characters, over the 280 cap")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    return cleaned


def write_entry(line: str) -> list[Path]:
    """Write the line to the gate path, with local fallbacks.

    The grader reads /output/entry.txt. Locally that directory may
    not exist, so ./entry.txt is the fallback, and a copy beside
    this script is attempted on a best-effort basis.
    """
    payload = line.encode("utf-8")
    written: list[Path] = []

    gate_path = Path("/output/entry.txt")
    fallback_path = Path.cwd() / "entry.txt"
    script_path = Path(__file__).resolve().parent / "entry.txt"

    try:
        gate_path.parent.mkdir(parents=True, exist_ok=True)
        gate_path.write_bytes(payload)
        written.append(gate_path)
    except OSError:
        fallback_path.write_bytes(payload)
        written.append(fallback_path)

    try:
        if script_path not in written:
            script_path.write_bytes(payload)
            written.append(script_path)
    except OSError:
        pass

    return written


def main() -> None:
    line = validate(pick())
    written = write_entry(line)
    for path in written:
        print(f"wrote {len(line)} characters to {path}")
    print(line)


if __name__ == "__main__":
    main()
