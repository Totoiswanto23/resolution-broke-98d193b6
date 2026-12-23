# The Resolution I Already Broke: One Funny Line

[![make.fun bounty](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6.svg)](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6)
[![rank](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/Totoiswanto23/resolution-broke-98d193b6/rank.svg)](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6)
[![reward](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/Totoiswanto23/resolution-broke-98d193b6/reward.svg)](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6)

A tiny pure-stdlib Python program for the make.fun bounty
[The Resolution I Already Broke: One Funny Line](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6).

It writes one funny line of at most 160 characters — the New Year's
resolution already broken, and how — to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`), validating the character gate first.

## Run

```sh
python3 main.py
# or, to a local folder:
MAKEFUN_OUTPUT_DIR=./test-output python3 main.py
cat ./test-output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
