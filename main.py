# SPDX-License-Identifier: MIT
import os

# Golden Grand Decigram: 120g, 21.6g fragrance + 98.4g alcohol.
# Vanilla heaviest 3.6g, bergamot smallest 0.3g. Checkpoints 8.7/18.6/21.6.
RECIPE = (
    "Golden Grand Decigram, a J'adore-inspired perfume for one "
    "120g bottle, cosmetic-grade oils only, never food extracts. "
    "Weigh on a 0.1g scale into 98.4g perfumer's alcohol, base "
    "first: vanilla 3.6g, musk 2.4g, cedar 1.6g, blackberry 1.1g; "
    "scale checkpoint 8.7g, reweigh if it misses. Heart next: "
    "jasmine 2.7g, rose 2.2g, lily-of-the-valley 1.3g, tuberose "
    "0.9g, freesia 0.8g, plum 0.8g, orchid 0.7g, violet 0.5g; "
    "checkpoint 18.6g. Top last: pear 0.9g, magnolia 0.6g, melon "
    "0.4g, peach 0.4g, mandarin 0.4g, bergamot 0.3g, smallest "
    "because it shouts; checkpoint 21.6g fragrance. If any "
    "supplier IFRA limit is lower, cut that note to the limit and "
    "top up with alcohol. Cap, shake daily the first week, cure "
    "cool and dark 28 days; paper-test day 7 and 21, pear first, "
    "jasmine-rose heart, vanilla-musk trail. Patch test one spray "
    "on your inner forearm, wait 24 hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
