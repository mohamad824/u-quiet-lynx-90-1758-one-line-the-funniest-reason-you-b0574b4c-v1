import os

LINE = (
    "I'm late because I locked myself out, climbed in the "
    "kitchen window, and landed shoes-first in yesterday's lasagna."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
