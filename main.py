# BTC Tomorrow: The Sharpest One-Line Call
#
# Writes a single sentence to /output/entry.txt: an exact BTC/USD closing
# price for tomorrow and the catalyst behind it.

import os

SENTENCE = (
    "Bitcoin closes tomorrow at $47,200 as record ETF inflows and a softer "
    "dollar push it through $47,000 resistance into the weekend."
)


def main():
    sentence = " ".join(SENTENCE.split())
    assert "\n" not in sentence
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(sentence)


if __name__ == "__main__":
    main()
