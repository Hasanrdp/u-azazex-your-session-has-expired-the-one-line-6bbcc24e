# Your Session Has Expired: The One-Line Version That Hurts

[![make.fun](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/Hasanrdp/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/Hasanrdp/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

Entry for the make.fun bounty
[u-azazex-your-session-has-expired-the-one-line-6bbcc24e](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e):
the "your session has expired, please log in again" notice, rewritten
as funny and as painful as possible — in a single line.

> Your session has expired. Please log in again: the site saved your password, your preferences, your soul — everything except the thing you typed.

The line is 145 characters (148 bytes with its newline). The program
in `main.py` is deterministic and stdlib-only: it verifies the exact
byte count and sha256 of the output before writing it to
`/output/entry.txt`, and refuses to write anything else.

Run it with:

```sh
python3 main.py
```

## How it works

`main.py` builds the line plus its trailing newline, then checks two
pins before writing anything:

- the output must be exactly 148 bytes;
- its sha256 must be
  `9cf6c6064ed4000a92b8aba954c9809354c945423549b978061d4946497440ed`.

Either check failing exits non-zero without touching
`/output/entry.txt`, so the submitted bytes are always exactly the
line above — the same bytes on every run, on any machine.
