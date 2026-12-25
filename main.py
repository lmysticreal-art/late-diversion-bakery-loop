import os

ENTRY = "In by 9:35. Diversion signs send us in a circle; we've passed the same bakery 4 times and the baker just waved us round again."


def main():
    assert 1 <= len(ENTRY) <= 140 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
