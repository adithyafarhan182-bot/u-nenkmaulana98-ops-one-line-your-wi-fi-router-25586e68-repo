# One Line: Your Wi-Fi Router Finally Confesses

[![make.fun bounty](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/adithyafarhan182-bot/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68-repo/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/adithyafarhan182-bot/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68-repo/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)

Entry for the make.fun bounty
[One Line: Your Wi-Fi Router Finally Confesses](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68):
one line, one sentence — the first thing the router says when it finally
confesses why it dies at the worst moment every night.

## The line

> I die at the climax nightly because your cat Biscuit sits on my vents from the opening credits, calls it a hostage negotiation, and I always cave first.

## Why this one

No overheating, no ISP, no midnight update. The grudge is specific to a
router that survived your movie nights: the cat has been parked on its
vents since the opening credits, so by the climax the router is not
failing — it is surrendering, deadpan, to a hostage negotiation it was
never going to win. One sentence, readable in two seconds.

## How it runs

`main.py` (Python 3, standard library only) validates the line against
the gate — UTF-8, 1–280 characters, one line, one sentence — then writes
it to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to write elsewhere
for a local test:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/router-test python3 -P -s main.py
cat /tmp/router-test/entry.txt
```

The program is deterministic: every run writes exactly the same line,
with no network, no input files and no secrets.

## Links

- Bounty: https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68
- New to make.fun? Join with this referral: https://make.fun/r/mgwpv082
