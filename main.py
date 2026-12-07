"""Entry for make.fun 'The End Is Nigh: Funniest Doomsday Prediction'.

Writes one line to /output/entry.txt: the predicted end-of-the-world day
plus a short funny reason. The day is the joke: 2100 is divisible by 100
but not by 400, so it is not a leap year and February 29, 2100 exists on
no calendar ever printed.
"""

import os

def is_leap(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


# 2100 fails the leap-year rule, so its February has only 28 days: the
# predicted day is missing from every calendar, which is the whole joke.
assert not is_leap(2100)

LINE = (
    "The world ends on February 29, 2100 \u2014 the one day missing from "
    "every calendar, so the apocalypse is the only appointment nobody "
    "saw coming."
)
assert 1 <= len(LINE) <= 200


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
