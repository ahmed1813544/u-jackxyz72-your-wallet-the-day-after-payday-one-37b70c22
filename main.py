import os

LINE = (
    "Yesterday: a whole salary. Today: a bus token, a loyalty card, and the "
    "receipt for your $84 'quick treat' — after rent, two bills, and that "
    "gym app you swore you cancelled in March."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
