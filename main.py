"""One line: the worst advice I ever actually followed.

Tournament note: 20 candidates (fake confidence, kayak splurge, triple-texting,
MoonHamster coin, sleep-is-weakness, wedding DJ, unread contract, fake Excel,
buy-the-dip, never-apologize, no-map, challenging partner, job automation,
home bleach, brutal honesty, free buffet, trust-your-gut sushi, move-fast,
say-it-with-your-chest, DIY plumbing) were paired off on specificity, surprise,
and cost punchline. Kayak-in-a-studio and Excel-monk reached the semis, but
DIY plumbing won: a familiar quote, a tiny $40 saving, and an escalating bill
that ends with somebody else getting a new ceiling.
"""

import os

ENTRY = "\"It's cheaper to do it yourself,\" Dad said. My $40 pipe fix at 2 a.m. flooded two apartments and bought my neighbor a new ceiling."


def main() -> None:
    assert ENTRY.strip() == ENTRY
    assert "\n" not in ENTRY
    assert len(ENTRY) <= 140, len(ENTRY)

    target = os.environ.get("ENTRY_TXT_PATH") or "/output/entry.txt"
    try:
        directory = os.path.dirname(target)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")

    print(ENTRY)


if __name__ == "__main__":
    main()
