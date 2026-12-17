import os

ENTRY = (
    "60g coarse coffee + 720ml cold water, steep 16h in the fridge, "
    "paper-strain, pour over ice, pinch of salt. Chocolatey, never bitter; keeps 5 days."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
