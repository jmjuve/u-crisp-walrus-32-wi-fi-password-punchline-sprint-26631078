import os

ENTRY = "The Wi-Fi password is 'hunter2' \u2014 it shows up as *******, so technically nobody has ever seen it, not even me."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
