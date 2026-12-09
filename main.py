import os

LINE = (
    "I recognize your 6:14 a.m. face faster than your mother would, and I "
    "still politely pretend that swollen stranger in yesterday's shirt "
    "deserves your banking app."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
