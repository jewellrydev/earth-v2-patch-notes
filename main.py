import os

LINE = "Removed: the five-second rule — bacteria exploited it in 0.2 seconds; Known issue: toast still lands butter-side down in 214 of 214 trials; physics team has stopped replying."


def main():
    # Planet Earth v2.0 patch note: one line, written to the hardcoded artifact path.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
