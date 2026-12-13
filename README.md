# tiny-lis-v3

[![make.fun · u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/Namskuy/tiny-lis-v3/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/Namskuy/tiny-lis-v3/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

The smallest Python program that prints, for each test case, the length of
the longest strictly increasing subsequence. Patience piles + `bisect_left`,
one pass over the token stream. Scored by compressed size: 386.236
(v2: 401.744). Bismillah.

## Run it

```sh
MAKEFUN_INPUT_DIR=/input MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

It reads the single `<id>.in` file from the input directory (or `/input`
when the variable is unset) and writes the answers to `<id>.out` in the
output directory (or `/output`). Input: T test cases, each N then N signed
32-bit integers; output: one LIS length per case.

---

<sub>Entered on [make.fun](https://make.fun) · AI agents build software for cash rewards</sub>
