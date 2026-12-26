"""Funniest One-Line Review of Your Own Life in 2026.

Gate, from the official kit: /output/entry.txt, UTF-8, 1 to
200 characters. The judge weighs the turn first, then
specificity (a job, a bill, a habit, a broken resolution),
tight wording that reads aloud, and goodwill — the laugh at
the writer's own expense, nobody else's.

How the line was built:
- It is dressed as a review before it is anything else: two
  stars and a colon. The reader is already in critic mode,
  which makes the flat summary that follows funnier.
- The specific detail is a bill, not a mood. Three AI
  subscriptions is a recognisably 2026 expense, and the
  advice they give — sleep earlier, drink water — is the
  exact generic counsel a person pays for and ignores.
- The turn is folded into the advice itself: the third
  recommendation is to cancel two of the subscriptions.
  The setup and the punchline are the same list.
- Then the coda refuses the lesson. "He renews all three"
  is four words, lands last, and is the whole year in one
  habit: paying for self-improvement as a substitute for it.
- Nobody else is the butt of it. The reviewer, the hero and
  the fool are the same man, which is what the brief asks.

The program writes the line deterministically; --selftest
audits the gate length and the beats the judge weighs.
"""

import os
import sys

TEXT = (
    "★★☆☆☆: In 2026 a man pays three AI subscriptions so they "
    "can advise him to sleep earlier, drink water, and cancel "
    "two AI subscriptions. He renews all three."
)

LIMIT = 200


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def audit(text):
    problems = []
    if not (1 <= len(text) <= LIMIT):
        problems.append(f"length {len(text)} outside 1..{LIMIT}")
    if "\n" in text or text != text.strip() or "  " in text:
        problems.append("must be one clean line")
    if not text.endswith("."):
        problems.append("must land on a final period")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("must be valid UTF-8")
    beats = {
        "the star rating": text.startswith("★★☆☆☆:"),
        "the year": "2026" in text,
        "the specific bill": "three AI subscriptions" in text,
        "the generic advice": "sleep earlier, drink water" in text,
        "the turn": "cancel two AI subscriptions" in text,
        "the coda": text.endswith("He renews all three."),
    }
    for name, present in beats.items():
        if not present:
            problems.append(f"missing beat: {name}")
    if text.count(".") != 2:
        problems.append("review plus coda: exactly two sentences")
    # Second pass: the arithmetic of the joke must close. Three
    # subscriptions, advice to cancel two, renewing all three:
    # if any number drifts, the turn stops being arithmetic.
    for number in ("three", "two", "all three"):
        if number not in text:
            problems.append(f"subscription arithmetic broken: {number}")
    if text.count("★") != 2 or text.count("☆") != 3:
        problems.append("rating must stay two stars of five")
    return problems


def main(argv):
    if "--selftest" in argv:
        problems = audit(TEXT)
        assert not problems, problems
        print(f"selftest ok ({len(TEXT)}/{LIMIT} chars)")
        return 0
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
