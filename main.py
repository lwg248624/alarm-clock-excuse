import os

LINE = ("I DID ring at seven — you threw me across the room, "
        "so I took it as a sign from the universe that we both deserved five more minutes.")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
