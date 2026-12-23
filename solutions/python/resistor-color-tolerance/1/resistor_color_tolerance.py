"""Decode resistor colors into a resistance label with tolerance."""

def label_decoder(colors):
    """Return the resistance value and its tolerance."""

    color_values = {
        "black": 0,
        "brown": 1,
        "red": 2,
        "orange": 3,
        "yellow": 4,
        "green": 5,
        "blue": 6,
        "violet": 7,
        "grey": 8,
        "white": 9
    }

    tolerances = {
        "grey": "0.05",
        "violet": "0.1",
        "blue": "0.25",
        "green": "0.5",
        "brown": "1",
        "red": "2",
        "gold": "5",
        "silver": "10"
    }

    if len(colors) == 1:
        value = 0
        tolerance = "0"

    elif len(colors) == 4:
        value = (
            color_values[colors[0]] * 10
            + color_values[colors[1]]
        )
        value *= 10 ** color_values[colors[2]]
        tolerance = tolerances[colors[3]]

    else:
        value = (
            color_values[colors[0]] * 100
            + color_values[colors[1]] * 10
            + color_values[colors[2]]
        )
        value *= 10 ** color_values[colors[3]]
        tolerance = tolerances[colors[4]]

    if value >= 1_000_000:
        value = value / 1_000_000
        unit = "megaohms"
    elif value >= 1_000:
        value = value / 1_000
        unit = "kiloohms"
    else:
        unit = "ohms"

    if tolerance == "0":
        return f"{value:g} {unit}"

    return f"{value:g} {unit} ±{tolerance}%"