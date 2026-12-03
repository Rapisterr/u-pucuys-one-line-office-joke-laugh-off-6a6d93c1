"""One-line office joke: writes the joke to /output/entry.txt and prints it.

The sealed scorer reads /output/entry.txt (UTF-8, 1-200 characters).
The program writes exactly one line there and prints the same line, so the
entry is valid whether the grader reads the file or the stdout.
"""

import os

JOKE = 'Our standup lasts fifteen minutes, which is exactly how long nine adults can say "same as yesterday" like hostages.'


def main():
    if not 1 <= len(JOKE) <= 200:
        raise ValueError("joke must be 1-200 characters, got %d" % len(JOKE))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
