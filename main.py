"""Sum the squares of the even integers in /input/<id>.in.

The input is one line of space-separated integers.  Values may be
negative and may have up to 1000 digits, and there may be up to
500,000 of them, so all arithmetic uses Python's exact integers.
The result is written to /output/<id>.out followed by a newline.
"""

import os
import sys

# ASCII codes for the even decimal digits: 0, 2, 4, 6, 8.
_EVEN_LAST_DIGITS = frozenset((48, 50, 52, 54, 56))


def solve(input_dir="/input", output_dir="/output"):
    """Process every ``<id>.in`` file found in ``input_dir``."""
    # Defensive: never let the default int<->str digit cap truncate a
    # conversion, however large an even value or the final sum gets.
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)

    try:
        names = sorted(os.listdir(input_dir))
    except FileNotFoundError:
        return

    os.makedirs(output_dir, exist_ok=True)

    for name in names:
        if not name.endswith(".in"):
            continue

        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()

        total = 0
        for token in data.split():
            # Evenness depends only on the last decimal digit.  Checking
            # it first avoids converting huge odd integers at all; the
            # sign of a negative token does not affect this test.
            if token[-1] in _EVEN_LAST_DIGITS:
                value = int(token)
                total += value * value

        output_name = name[:-3] + ".out"
        with open(os.path.join(output_dir, output_name), "wb") as handle:
            handle.write(str(total).encode("ascii") + b"\n")


def main():
    solve()


if __name__ == "__main__":
    main()
