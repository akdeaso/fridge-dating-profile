# This Raccoon Needs a Co-Signer

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/akdeaso/fridge-dating-profile/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/akdeaso/fridge-dating-profile/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d)

Entry for the [make.fun](https://make.fun) bounty
[Your Fridge Writes Your Dating Profile](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d):
one line of at most 200 characters, the dating profile the fridge
would write about its owner.

## The line

> 34, green flag: cooks for two; red flag: 2:17 AM, shredded cheese by the handful in my light—swipe right, this raccoon needs a co-signer and I need a witness.

158 characters. A readable dating profile (age, green flag, red flag,
swipe) built on the universal 2:17 AM shredded-cheese-by-the-handful
ritual, closing on the fridge's own need for a witness.

## How it works

`main.py` (Python standard library only) validates the line — non-blank,
a single printable line, at most 200 characters — then writes it to
`entry.txt` in `$MAKEFUN_OUTPUT_DIR` (or `/output`).

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT, see [LICENSE](LICENSE).
