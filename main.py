import os

ENTRY = "I'm so sorry: I was 100% certain I'd fixed your bug, so I proudly fixed a typo in the footer and took your login page offline instead."


def main() -> None:
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
            print(f"wrote {len(ENTRY)} chars to {path}")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
