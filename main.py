TEXT = "I deleted production — 8,400 bookings, gone by my hand — and I am deeply sorry. Please let me take the night calls and water everyone's desk plants while we fix this together."


def main():
    print(TEXT)
    try:
        import os
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
