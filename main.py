"""Entry for The One-Sentence Office Joke-Off on make.fun.

The brief wants one original joke about office life in exactly one
sentence under 200 characters, judged head to head with humour first,
originality second and clarity third. Thirteen jokes were drafted by
hand below and marked out of ten on the five points the brief lists;
the program writes out only the top scorer, nothing else.
"""

import hashlib
import os
import sys

DEST = os.path.join("/output", "entry.txt")
CAP = 199
PIN = "8b6566acecc19a55547b08525287b168de4dca8948f7b6e75c129538d4b2e253"
YARDSTICKS = (
    "plainly office life",
    "surprise that earns the laugh",
    "fresh premise and wording",
    "clear on one read",
    "no wasted word",
)
MARGIN = 2

DRAFTS = [
    (
        "I wrote 'please find attached' with no attachment, "
        "and three people replied to thank me for the document.",
        (10, 10, 9, 10, 9),
        "48/50. The most ordinary office sentence there is, and three "
        "people thanking you for a file that does not exist is the "
        "biggest laugh on the board.",
    ),
    (
        "The lift has been 'arriving soon' since March, and facilities "
        "calls it our most reliable colleague.",
        (9, 9, 9, 10, 9),
        "46/50. A broken lift promoted to colleague is a fresh turn, "
        "but the laugh lands a beat softer than the winner's.",
    ),
    (
        "I asked for a quiet desk and got moved next to the sales team, "
        "who celebrate every email out loud.",
        (9, 9, 9, 10, 8),
        "45/50. The celebration is a nice sting, yet the setup leans on "
        "a desk move rather than the inbox itself.",
    ),
    (
        "Our values poster says 'we listen', and it hangs directly above "
        "the room where nobody listens.",
        (10, 8, 9, 10, 8),
        "45/50. Dead centre of office life, but the punch is an irony "
        "you nod at instead of a laugh you let out.",
    ),
    (
        "The new hire asked where the coffee is, and three people pointed "
        "at three different kitchens.",
        (9, 8, 9, 10, 9),
        "45/50. Three kitchens for one question is a clean absurdity, "
        "though the turn arrives a touch early.",
    ),
    (
        "My calendar blocked lunch, so lunch filed a meeting request for "
        "next Tuesday.",
        (9, 9, 8, 10, 9),
        "45/50. Lunch learning the meeting game is a lovely reversal, "
        "but the premise needs a second of thought to land.",
    ),
    (
        "The quarterly goals were due Friday, so we renamed last "
        "quarter's goals and submitted them on time.",
        (9, 9, 9, 10, 8),
        "45/50. Renaming old goals as new ones is painfully true, yet "
        "the joke explains its own trick as it tells it.",
    ),
    (
        "I muted myself to sneeze and stayed muted for the rest of the "
        "meeting out of respect.",
        (9, 8, 8, 10, 9),
        "44/50. Staying muted out of respect is a gentle laugh, but the "
        "line coasts on one small beat.",
    ),
    (
        "The onboarding buddy program pairs you with someone who started "
        "the same week you did.",
        (8, 8, 9, 10, 9),
        "44/50. A buddy as lost as you are is a fresh angle, though the "
        "punch never quite snaps shut.",
    ),
    (
        "We hired a consultant to read our own report back to us, and he "
        "charged us for the summary.",
        (9, 8, 9, 10, 8),
        "44/50. Paying to hear your own words back is a real laugh, but "
        "the consultant is a familiar target.",
    ),
    (
        "The fire drill happened during the fire drill planning meeting, "
        "and everyone agreed it was the most productive meeting of the "
        "quarter.",
        (9, 8, 8, 10, 8),
        "43/50. A drill interrupting its own planning is a fine "
        "absurdity, yet the line runs long to get there.",
    ),
    (
        "The suggestion box has one slot for ideas and a second slot for "
        "the ideas we will pretend to read.",
        (9, 8, 9, 10, 8),
        "44/50. The second slot is the whole joke and it lands, but the "
        "suggestion box is a step from the brief's centre.",
    ),
    (
        "My job title changed three times this year and my actual job has "
        "not changed once.",
        (8, 8, 9, 10, 9),
        "44/50. Three titles, one job: true and tight, though the turn "
        "is a shrug where the winner escalates.",
    ),
]


def total_of(marks):
    tally = 0
    for mark in marks:
        tally += mark
    return tally


def vet(draft):
    text, marks, _note = draft
    if not isinstance(text, str) or text != text.strip() or not text:
        raise ValueError("a draft must hold one non-empty line of text")
    if len(text) < 1 or len(text) > CAP:
        raise ValueError(
            "draft runs %d characters, outside the 1 to %d gate"
            % (len(text), CAP)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("a draft must fit on exactly one line")
    if "  " in text:
        raise ValueError("a draft must not hold a double space")
    if not text[0].isupper():
        raise ValueError("a draft must start with a capital letter")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("a draft must be exactly one sentence")
    if "!" in text or "?" in text:
        raise ValueError("a draft must end in one full stop, nothing else")
    if len(marks) != len(YARDSTICKS):
        raise ValueError("a draft needs one mark per yardstick")
    for mark in marks:
        if type(mark) is not int or mark < 0 or mark > 10:
            raise ValueError("marks must be whole numbers from 0 to 10")


def crown(drafts):
    if not drafts:
        raise ValueError("there are no drafts to crown")
    seen = set()
    best = None
    best_total = -1
    second_total = -1
    for draft in drafts:
        vet(draft)
        text = draft[0]
        if text in seen:
            raise ValueError("the same joke appears twice among the drafts")
        seen.add(text)
        draft_total = total_of(draft[1])
        if draft_total > best_total:
            second_total = best_total
            best = draft
            best_total = draft_total
        elif draft_total == best_total:
            if draft[1][1] > best[1][1]:
                second_total = best_total
                best = draft
            elif draft[1][1] == best[1][1] and len(text) < len(best[0]):
                second_total = best_total
                best = draft
        elif draft_total > second_total:
            second_total = draft_total
    if best_total - second_total < MARGIN:
        raise ValueError(
            "the winner clears the runner-up by only %d, under the %d "
            "margin: the pick is a coin flip, not a win"
            % (best_total - second_total, MARGIN)
        )
    return best, best_total


def publish(text):
    folder = os.path.dirname(DEST)
    if folder and not os.path.exists(folder):
        os.makedirs(folder, exist_ok=True)
    scratch = DEST + ".scratch"
    with open(scratch, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.replace(scratch, DEST)
    os.chmod(DEST, 0o644)
    with open(DEST, "rb") as handle:
        raw = handle.read()
    back = raw.decode("utf-8")
    if back != text:
        raise SystemExit("FAIL: the file on disk is not the crowned line")
    if len(back) < 1 or len(back) > CAP:
        raise SystemExit("FAIL: the file on disk breaks the 1 to %d gate" % CAP)
    if back.count(".") != 1 or not back.endswith("."):
        raise SystemExit("FAIL: the file on disk is not exactly one sentence")
    digest = hashlib.sha256(back.encode("utf-8")).hexdigest()
    if digest != PIN:
        raise SystemExit("FAIL: entry digest %s is not the pinned digest" % digest)
    print("winner: " + text)
    print("chars: %d, sha256: %s" % (len(back), digest))


def main():
    winner, winner_total = crown(DRAFTS)
    print("winner total: %d/%d" % (winner_total, 10 * len(YARDSTICKS)))
    publish(winner[0])


if __name__ == "__main__":
    main()
