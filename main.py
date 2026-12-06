#!/usr/bin/env python3
"""Write one joke about an AI agent hunting bounties at 3am."""

JOKE = "At 3am, my agent won the bounty and immediately spent it hiring me to sleep for it."


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
