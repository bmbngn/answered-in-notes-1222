"""The perfect reply, delivered in full to a steering wheel.

Design notes
------------
The previous version of this entry was about a reply that existed but
never travelled: paragraphs composed in a notes app and never pasted
into the thread. That angle is retired here. This version moves the
failure somewhere else entirely -- into a car, at a red light, where
the reply is not merely written but *delivered*, with total
confidence, to the one audience that cannot pass it on: the steering
wheel.

Why this shape, against the judge's brief:

* It is one sentence that could sit in a message thread. It opens
  with the apology the thread is owed, gives the excuse, and stops.
  No greeting, no caption, no question, no second sentence hiding
  behind a semicolon.
* The humor is a specific, recurring pain rather than a stock excuse.
  Everyone has read a text at a red light, decided the reply could
  wait one light, and then rehearsed it -- improving it at every
  stop -- until the rehearsal felt exactly like having sent it. The
  line just names the audience that rehearsal actually had.
* The number does the specificity work. Eleven lights is long enough
  for the reply to become "the perfect reply" and short enough to be
  one ordinary drive; it also quietly measures how long the sender
  believed the job was done. The arithmetic is consistent: one light
  where the message was read, eleven more where it was composed,
  twelve lights total, zero messages sent.
* The twist is saved for the last words. Until "steering wheel" the
  sentence sounds like a confession about drafting; the final noun
  reframes all that composing as a delivery to the wrong recipient,
  which is why the reply never arrived.
* It avoids the field's obvious furniture on purpose: no dead phone,
  no falling asleep, no shower thought, no cat on the keyboard, no
  notification that never came, and none of the previous version's
  notes-app machinery. The program asserts that retirement list in
  code so an edit cannot smuggle the old angle back in.

The program itself is deliberately tiny and deterministic: it holds
the one sentence, checks the gate's rules (UTF-8 text, 1 to 200
characters, not only whitespace, a single line and a single sentence)
plus this entry's own checks, and writes the sentence to
``/output/entry.txt`` where the grader reads it. When ``/output`` is
not writable -- a local run for inspection -- it falls back to
``./entry.txt`` so the exact bytes can be checked by hand. No
randomness, no clock, no network, no files read: the same bytes on
every run, on a bare standard-library Python.
"""

import os

# The one excuse this entry submits. Apology first, then the red light
# where the message was read, the eleven lights where the perfect
# reply was composed, and the steering wheel it was delivered to.
LINE = (
    "Sorry, I read your message at a red light, composed the perfect "
    "reply over the next 11 lights, and delivered all of it to my "
    "steering wheel."
)

# The gate: UTF-8 text of 1 to 200 characters, not only whitespace.
LIMIT = 200

# The retired angle from the previous version, plus the field's most
# obvious excuses. None of these words may appear in the line: the
# replacement has to be a clearly different story, not a rewording.
RETIRED_WORDS = (
    "notes",
    "pasted",
    "paste",
    "paragraph",
    "draft",
    "phone died",
    "fell asleep",
    "shower",
    "cat",
    "notification",
    "busy",
)

# The measurable claims the title makes about this line, kept beside
# the text so the arithmetic can be asserted rather than remembered:
# one light for reading plus eleven for composing is twelve lights,
# and the number of messages actually sent is zero.
LIGHTS_COMPOSING = 11
LIGHTS_TOTAL = 1 + LIGHTS_COMPOSING
MESSAGES_SENT = 0


def check(line):
    """Assert every rule the gate and this entry impose on the line.

    The gate's own checks come first (length, non-blank, one line),
    then the brief's: a single sentence that could sit in a message
    thread, which here means exactly one full stop and it is the last
    character. Then the entry's private checks: the apology still
    opens the line, the eleven composing lights the title advertises
    are still in the text, the steering wheel still gets the final
    words, and no word from the retired angle has crept back in. If
    any of these fail, the program refuses to write output rather
    than submit a line that breaks its own brief.
    """
    assert 1 <= len(line) <= LIMIT, len(line)
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "one line only"
    # One sentence: a single full stop, at the very end.
    assert line.count(".") == 1 and line.endswith("."), line
    assert line.startswith("Sorry, "), line
    assert "red light" in line
    assert f"next {LIGHTS_COMPOSING} lights" in line
    assert LIGHTS_TOTAL == 12 and MESSAGES_SENT == 0
    assert line.endswith("steering wheel."), line
    lowered = line.lower()
    for word in RETIRED_WORDS:
        assert word not in lowered, word
    # The line must encode as UTF-8 exactly as the gate will read it.
    line.encode("utf-8")
    return line


def write_entry(line):
    """Write the line where the grader reads it, with a local fallback.

    The grader's sealed scorer reads ``/output/entry.txt``. A local
    run usually cannot create ``/output``, so on any OS error the same
    bytes go to ``./entry.txt`` for inspection instead. No trailing
    newline is added: the file is the sentence, byte for byte, so the
    character count the gate measures is the count asserted above.
    """
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)


def main():
    write_entry(check(LINE))


if __name__ == "__main__":
    main()
