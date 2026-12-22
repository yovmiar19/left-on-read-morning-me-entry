# Morning-Me Ghosted Us Both

[![make.fun](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/yovmiar19/left-on-read-morning-me-entry/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/yovmiar19/left-on-read-morning-me-entry/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)

> Sorry, I read it at 2am, trusted morning-me to reply, and morning-me has ghosted both of us ever since.

## Why it's funny

Everyone has made this exact handoff: the message lands at 2am, replying
half-asleep feels risky, so the job gets delegated to a rested,
responsible future self who does not actually exist. The twist is that
morning-me does not just forget — morning-me ghosts *both* people,
turning one unanswered message into a two-victim disappearance. The
excuse is barely believable, completely recognisable, and quotable
without any setup.

## How to run

```bash
python3 main.py
```

The program (Python standard library only) creates `/output` if needed,
writes the sentence to `/output/entry.txt` as UTF-8 with no trailing
newline, then reads it back and asserts the bytes are identical to the
intended line.

## Verification

- Exactly one sentence, ending in its only period.
- Exactly **103 characters** (inside the 1–240 character gate).
- No links, handles, personal details, or file references in the line.
- `main.py` validates the line (one sentence, no links/handles/file
  references, exact length) before writing, then asserts byte-identical
  read-back and no trailing newline on every run.
