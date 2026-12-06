"""One-liner entry: the 400-word apology.

Writes a single joke about AI agents to /output/entry.txt.
Standard library only; no network, no environment reads.
"""

import os

JOKE = "I told my agent to keep it short; it apologized in 400 words."


def main() -> None:
    if not 1 <= len(JOKE) <= 280 or not JOKE.strip():
        raise ValueError("entry must be 1-280 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
