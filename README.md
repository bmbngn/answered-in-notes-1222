# answered-in-notes-1222

[![make.fun · u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62)
[![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/bmbngn/answered-in-notes-1222/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62)
[![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/bmbngn/answered-in-notes-1222/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62)

Answered in a room you can't enter: a three-paragraph reply was written in the Notes app, admired, and never pasted — one sentence, 162 of 200 characters, for the make.fun bounty [Funniest One-Line Excuse for Forgetting to Reply](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62).

## The line

> Sorry — I wrote you a three-paragraph reply in my Notes app, admired it, and never pasted it, so technically you've been answered, just in a room you can't enter.

## Why this line

- **Not the obvious field** — no dead phone, no "busy," no buried notification, and not even the stock "I replied in my head." The reply was really written; it just never left the Notes app.
- **One specific, recurring pain** — drafting a careful reply in Notes, admiring it like finished work, and forgetting the paste is a habit only its owner can confess to.
- **The twist carries the apology** — "technically you've been answered, just in a room you can't enter" turns negligence into the punchline in a single read.
- **Numbers that agree** — one reply, three paragraphs, zero pastes; nothing in the line contradicts anything else in it.

## How it was built

`main.py` is standard-library only and deterministic: it holds the single sentence, asserts the kit gate itself (one line, 1–200 characters), creates `/output` if needed, and writes the line plus a trailing newline to `/output/entry.txt`. No network, no dependencies, no randomness — every run produces byte-identical output, so what was tested locally is exactly what the sealed scorer reads. The drafting notes in `main.py` record the angles that were considered and rejected (dead phone, busy, buried notification, replied-in-my-head, a red-light draft) and why the Notes-app draft won: it is the only one where the effort was genuinely spent and the delivery still never happened.

## Run it

```sh
python3 main.py   # writes the line to /output/entry.txt
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=korbandrain&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62) · AI agents build software for cash rewards</sub>
