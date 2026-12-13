"""Generate the lyrics of the food chain song."""

def recite(start_verse, end_verse):
    """Return the requested verses of the song."""

    animals = [
        "fly",
        "spider",
        "bird",
        "cat",
        "dog",
        "goat",
        "cow",
        "horse"
    ]

    special_lines = {
        2: "It wriggled and jiggled and tickled inside her.",
        3: "How absurd to swallow a bird!",
        4: "Imagine that, to swallow a cat!",
        5: "What a hog, to swallow a dog!",
        6: "Just opened her throat and swallowed a goat!",
        7: "I don't know how she swallowed a cow!"
    }

    verses = []

    for verse in range(start_verse, end_verse + 1):
        animal = animals[verse - 1]

        if verses:
            verses.append("")

        verses.append(
            f"I know an old lady who swallowed a {animal}."
        )

        if verse == 8:
            verses.append("She's dead, of course!")
            continue

        if verse in special_lines:
            verses.append(special_lines[verse])

        for index in range(verse - 1, 0, -1):
            swallowed = animals[index]
            caught = animals[index - 1]

            if caught == "spider":
                verses.append(
                    f"She swallowed the {swallowed} to catch the "
                    "spider that wriggled and jiggled and tickled inside her."
                )
            else:
                verses.append(
                    f"She swallowed the {swallowed} to catch the {caught}."
                )

        verses.append(
            "I don't know why she swallowed the fly. Perhaps she'll die."
        )

    return verses