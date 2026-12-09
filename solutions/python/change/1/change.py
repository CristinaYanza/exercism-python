"""Module for finding the fewest coins needed to make change."""

def find_fewest_coins(coins, target):
    """Return the smallest combination of coins for the target amount."""

    if target < 0:
        raise ValueError("target can't be negative")

    if target == 0:
        return []

    if not coins or any(coin <= 0 for coin in coins):
        raise ValueError("coins must be positive")

    minimum_coins = [float("inf")] * (target + 1)
    previous_coin = [None] * (target + 1)

    minimum_coins[0] = 0

    for amount in range(1, target + 1):
        for coin in coins:
            if coin <= amount:
                previous_amount = amount - coin

                if minimum_coins[previous_amount] + 1 < minimum_coins[amount]:
                    minimum_coins[amount] = minimum_coins[previous_amount] + 1
                    previous_coin[amount] = coin

    if minimum_coins[target] == float("inf"):
        raise ValueError("can't make target with given coins")

    result = []
    remaining = target

    while remaining > 0:
        coin = previous_coin[remaining]
        result.append(coin)
        remaining -= coin

    return sorted(result)