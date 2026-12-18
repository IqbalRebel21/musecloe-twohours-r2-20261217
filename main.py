#!/usr/bin/env python3
"""Pick one excuse text for a boss: two hours late, under 25 words.

Gate: a single text message to the boss explaining being two hours late,
fewer than 25 words, assumed at most 200 characters on one line.
Judged on: funniest, most relatable, most original, and the believable
yet ridiculous balance. Every candidate uses a different mechanism and
deliberately avoids alarm-negotiation / snooze counter-proposals, the
angle of the previous entry (rank 175/4082), which needed a beat of
thinking to land and resembled other entries.
"""

# Previous entry, kept only as the bar the winner must clearly clear.
OLD_ENTRY = (
    "Sorry, boss—my 7 a.m. alarm invited me to wake up; "
    "I hit snooze, counter-proposed 9, and it accepted."
)
# funny, relatable, original, believable+ridiculous, instant clarity
OLD_SCORES = (8, 7, 6, 7, 6)

# (mechanism, text, funny, relatable, original, believable_ridiculous, clarity)
CANDIDATES = [
    ("maps-mom-detour",
     "Sorry boss, Google Maps rerouted me past my childhood home, "
     "Mom fed me twice, and now I'm two hours late.",
     9, 10, 9, 9, 10),
    ("cat-laptop-chaos",
     "Sorry boss, my cat sat on my laptop, typed 'asdfghjkl' to you, "
     "deleted my calendar—I'm two hours late.",
     9, 9, 8, 8, 9),
    ("marathon-mistake",
     "Sorry boss, I followed a marathon detour for ages before "
     "realizing the runners weren't my coworkers—I'm two hours late.",
     9, 7, 9, 7, 9),
    ("toddler-key-hostage",
     "Sorry boss, my toddler hid my keys in the toilet and demanded "
     "pancakes for their return—I'm two hours late.",
     9, 8, 8, 8, 9),
    ("wrong-train-nap",
     "Sorry boss, I boarded the wrong train, fell asleep, and woke up "
     "two hours late in a town I can't pronounce.",
     7, 9, 5, 9, 10),
    ("dog-chase-lost",
     "Sorry boss, I chased my neighbor's escaped dog through three "
     "yards and somehow I'm the one who got lost—two hours late.",
     8, 8, 7, 8, 9),
    ("elevator-book-club",
     "Sorry boss, our elevator stopped between floors, we started a "
     "book club, and I'm two hours late.",
     8, 7, 8, 7, 10),
    ("locked-bathroom",
     "Sorry boss, I locked myself in the bathroom while my phone "
     "charged outside—I'm two hours late and very hydrated.",
     8, 8, 6, 9, 9),
    ("keys-in-fridge",
     "Sorry boss, I put my keys in the fridge with the groceries and "
     "searched everywhere else—I'm two hours late.",
     7, 9, 6, 9, 10),
    ("ikea-arrow-trap",
     "Sorry boss, I went into IKEA for one lamp, followed every arrow, "
     "and emerged two hours late with meatballs.",
     8, 9, 6, 9, 10),
    ("mistaken-groomsman",
     "Sorry boss, a wedding party mistook me for the groomsman, handed "
     "me rings, and now I'm two hours late.",
     9, 6, 9, 6, 9),
    ("bee-in-car",
     "Sorry boss, a bee got into my car, we both panicked at every red "
     "light, and I'm two hours late.",
     8, 8, 7, 8, 9),
    ("ripped-pants-tailor",
     "Sorry boss, my pants ripped on the train, a tailor saved me, and "
     "somehow I'm still two hours late.",
     7, 8, 6, 8, 10),
    ("grandma-tech-support",
     "Sorry boss, Grandma video-called for tech support, shared 400 "
     "photos, and now I'm two hours late.",
     8, 9, 6, 9, 10),
    ("goat-standoff",
     "Sorry boss, a goat blocked the road, stared me down, won, and "
     "I'm two hours late.",
     8, 6, 7, 7, 10),
    ("phone-timezone",
     "Sorry boss, my phone decided I was in another time zone and my "
     "calendar believed it—I'm two hours late.",
     6, 9, 6, 9, 9),
    ("dentist-numb-face",
     "Sorry boss, the dentist numbed half my face, I drooled through "
     "the bus ride, and I'm two hours late.",
     7, 8, 6, 8, 9),
    ("shower-water-cut",
     "Sorry boss, the water cut out mid-shampoo, I waited covered in "
     "foam, and I'm two hours late.",
     7, 8, 7, 8, 10),
    ("delivery-address-swap",
     "Sorry boss, a delivery driver swapped my address with a bakery, "
     "I helped unload croissants, and I'm two hours late.",
     8, 7, 8, 7, 9),
    ("badge-photo-intruder",
     "Sorry boss, security thought my badge photo was an intruder, "
     "interrogated me politely, and I'm two hours late.",
     8, 7, 8, 7, 9),
    ("shrunken-suit",
     "Sorry boss, my suit shrank in the wash, I dressed like a "
     "magician's assistant, and I'm two hours late.",
     8, 7, 8, 7, 9),
    ("fish-tank-rescue",
     "Sorry boss, my fish tank leaked, I rescued the fish with a soup "
     "ladle, and I'm two hours late.",
     8, 6, 8, 8, 9),
    ("bus-driver-lunch",
     "Sorry boss, our bus driver stopped for lunch, bought everyone "
     "snacks, and I'm two hours late but fed.",
     8, 7, 7, 7, 10),
    ("wrong-school-assembly",
     "Sorry boss, I dropped my kid at the wrong school, attended "
     "assembly, and I'm two hours late.",
     8, 7, 7, 7, 10),
    ("wrong-terminal-twice",
     "Sorry boss, I queued at the wrong terminal, cleared security "
     "twice, and I'm two hours late.",
     6, 8, 5, 8, 10),
    ("rice-cooker-trance",
     "Sorry boss, I watched the rice cooker like it owed me money, "
     "forgot work existed, and I'm two hours late.",
     7, 8, 7, 7, 9),
]


BANNED = ("alarm", "snooze", "counter-propos", "invited me to wake")


def total(candidate):
    return sum(candidate[2:])


def validate():
    assert len(CANDIDATES) >= 24, "need at least 24 candidates"
    mechanisms = [c[0] for c in CANDIDATES]
    assert len(set(mechanisms)) == len(mechanisms), "mechanisms must differ"
    texts = [c[1] for c in CANDIDATES]
    assert len(set(texts)) == len(texts), "texts must differ"
    for mechanism, text, *scores in CANDIDATES:
        words = text.replace("—", " ").split()
        assert len(words) < 25, (mechanism, len(words))
        assert len(text) <= 200, (mechanism, len(text))
        assert "\n" not in text, mechanism
        assert "boss" in text.lower(), mechanism
        assert "two hours late" in text, mechanism
        lowered = text.lower()
        for banned in BANNED:
            assert banned not in lowered, (mechanism, banned)
        assert len(scores) == 5 and all(0 <= s <= 10 for s in scores)


def pairwise_bracket():
    """Single-elimination bracket seeded by total score, best vs worst.

    Each pairing is decided head-to-head on the five judged criteria:
    higher total advances; ties break on funny, then original, then
    relatable. Returns (winner, rounds) where rounds logs every pairing.
    """
    seeded = sorted(CANDIDATES, key=total, reverse=True)
    # Pad to a power of two with byes for the top seeds.
    size = 1
    while size < len(seeded):
        size *= 2
    bracket = seeded + [None] * (size - len(seeded))

    def seed_order(n):
        # Standard tournament seeding: top seeds meet as late as possible.
        if n == 1:
            return [1]
        previous = seed_order(n // 2)
        order = []
        for seed in previous:
            order.extend([seed, n + 1 - seed])
        return order

    bracket = [bracket[seed - 1] for seed in seed_order(size)]

    rounds = []
    while len(bracket) > 1:
        winners, log = [], []
        for i in range(0, len(bracket), 2):
            a, b = bracket[i], bracket[i + 1]
            if a is None or b is None:
                winner = a or b
                log.append(f"{(a or b)[0]} advances (bye)")
            else:
                key = lambda c: (total(c), c[2], c[4], c[3])  # noqa: E731
                winner, loser = (a, b) if key(a) >= key(b) else (b, a)
                log.append(
                    f"{winner[0]} ({total(winner)}) beats "
                    f"{loser[0]} ({total(loser)})"
                )
            winners.append(winner)
        rounds.append(log)
        bracket = winners
    return bracket[0], rounds


def main():
    validate()
    ranked = sorted(CANDIDATES, key=total, reverse=True)
    winner, rounds = pairwise_bracket()

    # The bracket winner must also be the outright top scorer, must beat
    # the runner-up, and must clear the old entry by a wide margin so the
    # resubmit is clearly better, not a coin flip.
    assert winner is ranked[0], "bracket winner is not the top scorer"
    assert total(winner) > total(ranked[1]), "winner must beat runner-up"
    old_total = sum(OLD_SCORES)
    assert total(winner) >= old_total + 10, (
        f"winner {total(winner)} not clearly above old {old_total}"
    )
    assert winner[1] != OLD_ENTRY

    print(f"Candidates: {len(CANDIDATES)} distinct mechanisms")
    print("Top 5 by score (funny/relatable/original/believable-ridiculous/clarity):")
    for c in ranked[:5]:
        print(f"  {total(c):2d}/50 {c[0]:24s} {c[2:]}  {c[1]}")
    print(f"Old entry:  {old_total}/50 {OLD_SCORES}  {OLD_ENTRY}")
    for number, log in enumerate(rounds, 1):
        print(f"Bracket round {number}:")
        for line in log:
            print(f"  {line}")
    print(f"Winner: {winner[0]} {total(winner)}/50 "
          f"({len(winner[1].replace(chr(8212), ' ').split())} words, "
          f"{len(winner[1])} chars)")
    print(winner[1])

    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(winner[1] + "\n")


if __name__ == "__main__":
    main()
