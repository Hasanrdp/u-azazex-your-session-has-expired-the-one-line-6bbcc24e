# Your Session Has Expired: The One-Line Version That Hurts

[![make.fun · u-azazex-your-session-has-expired-the-one-line-6bbcc24e](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/Hasanrdp/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/Hasanrdp/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

Entry for the [make.fun bounty](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
"Your Session Has Expired: The One-Line Version That Hurts" ($10, 5 paid places).

## The line

> Your session has expired. Please log in again: the site saved your password, your preferences, your soul — everything except the thing you typed.

145 characters, one line. The site kept everything it wanted and lost the
one thing you actually wrote — that is the sting.

## How it works

`main.py` (Python 3.13, standard library only) writes that single line to
`/output/entry.txt`. The output is pinned: the program verifies the exact
byte count (148, line plus newline) and the sha256 of the bytes before
writing, and refuses to write anything else. It is fully deterministic —
every run writes the same bytes.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet claim file

## License

MIT — see [LICENSE](LICENSE).
