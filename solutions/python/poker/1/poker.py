"""Module to determine the best poker hand."""

from collections import Counter

CARD_VALUES = {
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5,
    "6": 6,
    "7": 7,
    "8": 8,
    "9": 9,
    "10": 10,
    "J": 11,
    "Q": 12,
    "K": 13,
    "A": 14,
}

def hand_score(hand):
    """Return a numerical score representing a poker hand."""

    cards = hand.split()

    values = sorted(
        [CARD_VALUES[card[:-1]] for card in cards],
        reverse=True
    )

    suits = [card[-1] for card in cards]

    counts = Counter(values)

    groups = sorted(
        [(count, value) for value, count in counts.items()],
        reverse=True
    )

    flush = len(set(suits)) == 1

    unique_values = sorted(set(values))

    if unique_values == [2, 3, 4, 5, 14]:
        straight = True
        straight_high = 5
    else:
        straight = (
            len(unique_values) == 5
            and unique_values[-1] - unique_values[0] == 4
        )
        straight_high = unique_values[-1]

    # 8: Straight flush
    if straight and flush:
        return (8, straight_high)

    # 7: Four of a kind
    if groups[0][0] == 4:
        return (7, groups[0][1], groups[1][1])

    # 6: Full house
    if groups[0][0] == 3 and groups[1][0] == 2:
        return (6, groups[0][1], groups[1][1])

    # 5: Flush
    if flush:
        return (5, *values)

    # 4: Straight
    if straight:
        return (4, straight_high)

    # 3: Three of a kind
    if groups[0][0] == 3:
        kickers = sorted(
            [value for value in values if value != groups[0][1]],
            reverse=True
        )
        return (3, groups[0][1], *kickers)

    # 2: Two pair
    if groups[0][0] == 2 and groups[1][0] == 2:
        return (
            2,
            groups[0][1],
            groups[1][1],
            groups[2][1]
        )

    # 1: One pair
    if groups[0][0] == 2:
        kickers = sorted(
            [value for value in values if value != groups[0][1]],
            reverse=True
        )
        return (1, groups[0][1], *kickers)

    # 0: High card
    return (0, *values)

def best_hands(hands):
    """Return all hands with the highest poker score."""

    if not hands:
        return []

    scores = [hand_score(hand) for hand in hands]

    highest_score = max(scores)

    return [
        hand
        for hand, score in zip(hands, scores)
        if score == highest_score
    ]