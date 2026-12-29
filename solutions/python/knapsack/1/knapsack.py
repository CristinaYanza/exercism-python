"""Solve the knapsack problem using dynamic programming."""

def maximum_value(maximum_weight, items):
    """Return the maximum value that fits within the weight limit."""
    values = [0] * (maximum_weight + 1)

    for item in items:
        weight = item["weight"]
        value = item["value"]

        for current_weight in range(maximum_weight, weight - 1, -1):
            previous_value = values[current_weight - weight]
            new_value = previous_value + value

            values[current_weight] = max(
                values[current_weight],
                new_value
            )

    return values[maximum_weight]
