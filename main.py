import os

LINE = (
    "Spread mayo outside two sourdough slices, fill edge-to-edge with 80g "
    "grated sharp cheddar and Gruyère, griddle on low 3 minutes a side, "
    "cover 30 seconds to steam-melt, rest 1 minute, then slice."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
