"""Write the fridge light's 3 a.m. one-liner to /output/entry.txt."""

import os

LINE = (
    "3 a.m.: I watched you eat Dad's labeled lasagna, mumble "
    "'quality control,' and rehearse blaming your brother\u2014who "
    "started labeling food because of you."
)


def main() -> None:
    # Gate guard: one line, 1-160 characters including the newline.
    assert LINE.count(chr(10)) == 0 and 1 <= len(LINE) + 1 <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
