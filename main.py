import os

LINE = (
    "Dad's cornbread: heat the cast-iron skillet till it smokes, swirl "
    "in bacon fat, and pour the batter in so it sizzles into a "
    "shattering crust — he claimed the first corner as cook's tax."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
