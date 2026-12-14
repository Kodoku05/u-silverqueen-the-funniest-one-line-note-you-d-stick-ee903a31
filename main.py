import os

NOTE = (
    "You drooled on my pillow again, so legally this coffee is mine "
    "— kidding, it's yours. Morning, love."
)


# One line, stuck to the mirror before the coffee dispute starts.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NOTE + "\n")


if __name__ == "__main__":
    main()
