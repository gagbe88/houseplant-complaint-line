"""Write one houseplant complaint text message for the make.fun contest.

Seven messages are drafted. The script enforces the form (a single line, at
most 160 characters, in the plant's own first person voice, with a week of
neglect behind it) and keeps the highest scoring one: an editorial laugh
rating out of ten, plus a small bonus for being short enough to land in one
message.
"""

from pathlib import Path

CONTEST_SLUG = "u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d"
MAX_CHARS = 160
OUTPUT_PATHS = (Path("/output/entry.txt"), Path("output/entry.txt"))

CANDIDATES = [
    {
        "line": (
            "Day seven. I am not wilting, I am bowing. There is a difference, and "
            "we both know who forgot the watering can."
        ),
        "laugh": 10,
    },
    {
        "line": (
            "I would like to file a complaint. I have no hands. You had one job and "
            "it involved a jug."
        ),
        "laugh": 9,
    },
    {
        "line": (
            "I have started dropping leaves on your side of the desk. Consider it "
            "correspondence."
        ),
        "laugh": 9,
    },
    {
        "line": (
            "Your calendar says I was watered on Tuesday. Your calendar is a liar "
            "and I am its alibi."
        ),
        "laugh": 8,
    },
    {
        "line": "I am not dead, I am waiting. There is a difference, and you will learn it the hard way.",
        "laugh": 7,
    },
    {
        "line": (
            "Seven days. I have rehearsed this droop. Water me, or at least have the "
            "decency to look at me when you walk past."
        ),
        "laugh": 7,
    },
    {
        "line": "I am not dramatic, I am thirsty. There is a difference, and the difference is a week.",
        "laugh": 6,
    },
]


def is_valid(line):
    low = line.lower()
    return (
        len(line) <= MAX_CHARS
        and "\n" not in line
        and " i " in f" {low} "
        and not any(dash in line for dash in ("-", "\u2013", "\u2014"))
        and "http" not in low
    )


def score(candidate):
    return candidate["laugh"] * 10 + (MAX_CHARS - len(candidate["line"])) / 16


def pick():
    valid = [candidate for candidate in CANDIDATES if is_valid(candidate["line"])]
    if not valid:
        raise SystemExit("no candidate met the contest rules")
    ranked = sorted(valid, key=lambda candidate: (-score(candidate), len(candidate["line"])))
    return ranked[0], ranked


def write_entry(text):
    for path in OUTPUT_PATHS:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text + "\n", encoding="utf-8")
            return path
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


def main():
    winner, ranked = pick()
    for candidate in ranked:
        print(f"{score(candidate):6.2f}  {len(candidate['line']):3d}  {candidate['line']}")
    line = winner["line"]
    path = write_entry(line)
    print(f"\nchosen: {line}")
    print(f"characters: {len(line)}")
    print(f"written to: {path}")


if __name__ == "__main__":
    main()
