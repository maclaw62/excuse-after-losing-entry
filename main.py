import os

EXCUSE = (
    "Boss, I didn't lose - I stress-tested the leaderboard's "
    "ability to recognise genius, and it failed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
