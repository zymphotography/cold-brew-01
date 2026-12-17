"""Cold brew concentrate recipe entry.

Writes one recipe (<=180 characters) to /output/entry.txt, falling back to
stdout when /output is not available (local runs).
"""
import os

RECIPE = (
    "80g coarse coffee + 640g cold water (1:8) in a jar, stir, steep 16h "
    "at room temp, filter twice. Dilute 1:1 over ice. Secret: bloom with "
    "100g hot water first; it kills the bitterness."
)


def main() -> None:
    assert len(RECIPE) <= 180, len(RECIPE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(RECIPE)
    except OSError:
        print(RECIPE)


if __name__ == "__main__":
    main()
