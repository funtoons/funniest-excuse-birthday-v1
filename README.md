# The Funniest One-Line Excuse for Forgetting a Birthday

[![make.fun](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b.svg)](https://make.fun/c/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/funtoons/funniest-excuse-birthday-v1/rank.svg)](https://make.fun/c/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/funtoons/funniest-excuse-birthday-v1/reward.svg)](https://make.fun/c/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)

Entry for the make.fun bounty **The Funniest One-Line Excuse for
Forgetting a Birthday**
(`u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b`):
one line, at most 200 characters.

## The line

> I set 14 reminders, then muted my phone so the surprise wouldn't spoil itself. It worked — I was the only one surprised.

120 characters. Fourteen reminders should have made forgetting
impossible; muting the phone to protect the surprise is exactly what
caused the miss, and the final beat reverses who got surprised.

## How it works

`main.py` (Python 3, standard library only) holds the line as a
constant, validates it against the gate — 1 to 200 characters, one
non-empty line — then writes exactly that line, with no trailing
newline, to `/output/entry.txt`.

## Determinism

No network, no randomness, no clock, no input. The same constant is
written every run, so repeated runs produce byte-identical output.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
