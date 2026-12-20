# First-to-Pass Even-Square Sum

[![make.fun · u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/Ezreal23/even-square-sum/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/Ezreal23/even-square-sum/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Reads `/input/<id>.in`, which contains one line of space-separated
integers. The integers may be negative, may have up to 1000 digits,
and there may be up to 500,000 of them. The program writes the exact
sum of the squares of the even integers, followed by a newline, to
`/output/<id>.out`.

## Approach

- The input is read as bytes and split on whitespace.
- A token is even exactly when its last decimal digit is `0`, `2`,
  `4`, `6`, or `8`, so odd integers — however large — are skipped
  without being converted.
- Even tokens are converted with Python's arbitrary-precision `int`
  and accumulated exactly; negative evens square to positive values,
  and `0` contributes nothing.

## Usage

```sh
python3 -P -s main.py
```

Standard library only; no network access.
