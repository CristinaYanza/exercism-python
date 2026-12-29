"""Simulate a game of Camicia."""

from collections import deque


PENALTIES = {
    "J": 1,
    "Q": 2,
    "K": 3,
    "A": 4,
}


def simulate_game(player_a, player_b):
    """Simulate the game and return its status, cards and tricks."""
    players = [deque(player_a), deque(player_b)]

    played_cards = 0
    tricks = 0
    seen_states = set()
    starter = 0
    total_cards = len(player_a) + len(player_b)

    while True:
        state = (
            tuple(
                card if card in PENALTIES else "N"
                for card in players[0]
            ),
            tuple(
                card if card in PENALTIES else "N"
                for card in players[1]
            ),
        )

        if state in seen_states:
            return {
                "status": "loop",
                "cards": played_cards,
                "tricks": tricks,
            }

        seen_states.add(state)

        pile = deque()
        current_player = starter
        last_face_player = None
        penalty = 0

        while True:
            if not players[current_player]:
                winner = 1 - current_player
                players[winner].extend(pile)
                tricks += 1
                starter = winner

                if len(players[winner]) == total_cards:
                    return {
                        "status": "finished",
                        "cards": played_cards,
                        "tricks": tricks,
                    }

                break

            card = players[current_player].popleft()
            pile.append(card)
            played_cards += 1

            if card in PENALTIES:
                last_face_player = current_player
                penalty = PENALTIES[card]
                current_player = 1 - current_player

            elif penalty > 0:
                penalty -= 1

                if penalty == 0:
                    winner = last_face_player
                    players[winner].extend(pile)
                    tricks += 1
                    starter = winner

                    if len(players[winner]) == total_cards:
                        return {
                            "status": "finished",
                            "cards": played_cards,
                            "tricks": tricks,
                        }

                    break

            else:
                current_player = 1 - current_player