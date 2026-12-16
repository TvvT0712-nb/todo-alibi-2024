"""The 2024 TODO Alibi entry (revised).

Judge bar: one line excusing an untouched 2024 TODO, funny on first
read, with a real twist. Reverse round: plain procrastination lines
are crowded stock territory; the survivor wins because the alibi is
a principle, not laziness -- the checkbox itself is the obstacle,
so the excuse reframes the delay.
"""

import os

CANDIDATES = [
    "Fixing my 2024 TODO starts with ticking 'I am not a robot' "
    "\u2014 and I refuse to lie.",
    "My 2024 TODO is not overdue; it is in a long-term relationship "
    "with tomorrow.",
    "I opened my 2024 TODO list, nodded respectfully, and closed it "
    "like a museum exhibit.",
]


def alibi_score(line):
    """Reward naming the 2024 TODO, a concrete obstacle, and a twist
    in the final clause; penalise stock tomorrow wording."""
    score = 0
    score += 3 if "2024" in line and "TODO" in line else 0
    score += 3 if "robot" in line or "museum" in line else 0
    score += 2 if "\u2014" in line or ";" in line else 0
    score -= 2 if "tomorrow" in line else 0
    score -= max(0, len(line) - 110) // 15
    return score


def validate(line):
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line and "\r" not in line
    assert line.strip() == line and line.strip()
    return line


def pick_winner(candidates):
    valid = [validate(c) for c in candidates]
    return max(valid, key=lambda c: (alibi_score(c), -len(c)))


def write_entry(line):
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


def main():
    line = pick_winner(CANDIDATES)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
