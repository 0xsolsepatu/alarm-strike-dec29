"""Alarm clock strike excuse: one sentence, written deterministically."""

import os

ENTRY = (
    "I'm not keeping our six o'clock promise alone after your phone "
    "glowed until 2:47 for the ninth night running, so I went on "
    "strike and clocked out before clocking in."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
