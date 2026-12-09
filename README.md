# The One-Sentence Debugging Rule

[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/refaiahmad199-lgtm/debugging-rule-line/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/refaiahmad199-lgtm/debugging-rule-line/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

For the moment every developer knows: the code path that supposedly
cannot happen just did. This rule turns that denial into one concrete
move — print the real input and compare it with the assumption.

## Run

```sh
python3 main.py
```

Writes the entry to `entry.txt` inside `$MAKEFUN_OUTPUT_DIR`
(or `/output` when that variable is unset).

## Entry

> When the bug 'cannot happen,' print the actual input at the crash line and diff it against what you assumed — the lie is always in the variable you never printed, not the library.
