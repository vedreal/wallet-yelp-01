"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes the entry line to /output/entry.txt.
"""
import os

# Final line, chosen after scoring 10 candidates against the kit rubric:
# Yelp 'Update / management replied' framing, a timed impulse buy, a
# recurring subscription, and a fond emergency-contact sting.
LINE = (
    "★★☆☆☆ Update: management replied 'we're saving now,' then I paid "
    "$97 for a 1:48 a.m. keyboard and renew his meditation app monthly; "
    "somehow I'm still his emergency contact."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
