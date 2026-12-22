#!/usr/bin/env python3
"""Funniest One-Line Excuse for Forgetting to Reply (make.fun entry).

Writes one standalone English sentence to /output/entry.txt.
Gate (from the kit): UTF-8 text of 1 to 200 characters, not only
white space. The judge compares excuses two at a time on humor
first, then originality, clarity, and relatability; a greeting,
caption, question, or paragraph loses to any on-subject line.

Angle chosen
------------
The obvious field for "forgot to reply" is a dead phone, being
busy, a buried notification, or "I replied in my head." All four
are stock, and the last one is the first draft thousands of
entrants reach for. This line takes the derivative pain one step
further along the same habit: the reply was not merely imagined,
it was actually written -- three full paragraphs of it -- but in
the Notes app, where it was admired like a finished piece of work
and never pasted into the thread. That is a specific, recurring
failure only a person who drafts replies in Notes can claim, and
the closing image (answered, but in a room you cannot enter)
turns a confession of negligence into the punchline instead of
an apology that trails off.

Arithmetic check: one reply, three paragraphs, zero pastes. The
numbers cannot contradict each other, and "technically answered"
is exactly as true as three unpasted paragraphs make it.
"""

import os

ENTRY = (
    "Sorry \u2014 I wrote you a three-paragraph reply in my Notes app, "
    "admired it, and never pasted it, so technically you've been "
    "answered, just in a room you can't enter."
)

OUTPUT_PATH = "/output/entry.txt"
CHAR_LIMIT = 200


def main() -> None:
    # Self-check the gate before writing: one line, within the limit.
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= CHAR_LIMIT, len(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

# Revision notes (second drafting pass, same session)
# ----------------------------------------------------
# Drafts considered and set aside, with the reason each lost:
#   * "My phone died / I was busy / your text got buried" -- the
#     stock tier; in a field of thousands these lines are identical
#     to each other and the judge brief rewards originality after
#     humor, so a stock excuse can only win on luck.
#   * "I replied in my head" -- funnier, but it is the first clever
#     draft everyone reaches for, and it confesses that no reply
#     exists. The chosen line keeps the family resemblance and
#     moves one step further: the reply does exist, in writing,
#     three paragraphs of it, in the wrong app. Effort was spent;
#     delivery was not. That gap is the joke.
#   * A red-light draft ("the light turned green and took the
#     reply with it") -- specific, but it asks the judge to laugh
#     at texting while driving, and relatability suffers.
#   * An ice-cream-in-each-hand draft -- a good specific moment,
#     but it explains a delayed read, not a forgotten reply; the
#     brief is forgetting, and the Notes draft is forgetting in
#     its purest form: the work was done and still never sent.
# Wording checks: "admired it" is load-bearing -- it is the beat
# where the sender treats the draft as finished and stops. The
# em dash after "Sorry" keeps the apology inside one sentence
# with no greeting, caption, or question for the judge to penalize.
# Length: 162 of 200 characters; the unused budget is deliberate,
# because padding a one-liner past its punchline only dilutes it.
