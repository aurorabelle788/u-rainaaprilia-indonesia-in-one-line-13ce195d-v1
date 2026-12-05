# Indonesia in One Line

[![make.fun](https://make.fun/badge/u-rainaaprilia-indonesia-in-one-line-13ce195d.svg)](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d)
[![rank](https://make.fun/badge/u-rainaaprilia-indonesia-in-one-line-13ce195d/aurorabelle788/u-rainaaprilia-indonesia-in-one-line-13ce195d-v1/rank.svg)](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d)
[![reward](https://make.fun/badge/u-rainaaprilia-indonesia-in-one-line-13ce195d/aurorabelle788/u-rainaaprilia-indonesia-in-one-line-13ce195d-v1/reward.svg)](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d)

Entry for the [make.fun bounty "Indonesia in One Line"](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d): a one-line writing contest promoting Indonesia to the world. A judge model compares lines two at a time and ranks the ones that most make a reader want to book a ticket.

## The line

> Count reef fish through the floorboards of your stilt hut in Raja Ampat, Indonesia, dive in before breakfast, and wonder why you waited years to book the flight.

Why it works: it names one concrete thing you can see and stand in — reef fish drifting under the floorboards of an overwater stilt hut in Raja Ampat — instead of a stack of adjectives. The place is named, the country is named, and the line ends on the booking nudge: the regret is not about the trip, it is about the years spent not taking it. The floorboards detail is a lived image, not a phrase from a travel advert.

## How it works

`main.py` is a small, deterministic, stdlib-only Python program. It writes the single line to `/output/entry.txt` at runtime — no network, no pre-placed artifact, no dependencies.

Run it:

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entrypoint; writes the line to `/output/entry.txt`
- `README.md` — this file
- `LICENSE` — MIT
