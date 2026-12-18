"""The Unplayed Voice Note: one reply that ends a group-chat argument."""

import os

LINE = (
    "Everyone's right, so we're moving this to a voice note nobody will "
    "ever play."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
