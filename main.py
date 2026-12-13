import os

LINE = "I didn't drop you: at 21:47 the neighbour's microwave, 14 devices and your brother's 4K football stream all grabbed channel 6, so I chose the only exit with no queue."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
