"""Estimate the probability of shared birthdays."""

import random
from datetime import date, datetime, timedelta


def shared_birthday(birthdates):
    """Check whether at least two people share a birthday."""
    birthdays = set()

    for birthdate in birthdates:
        if isinstance(birthdate, str):
            birthdate = datetime.strptime(
                birthdate, "%Y-%m-%d"
            ).date()

        birthday = (birthdate.month, birthdate.day)

        if birthday in birthdays:
            return True

        birthdays.add(birthday)

    return False


def random_birthdates(number):
    """Generate random birthdates without leap years."""
    start_date = date(1900, 1, 1)

    birthdates = []

    for _ in range(number):
        random_day = random.randint(0, 364)
        birthdate = start_date + timedelta(days=random_day)
        birthdates.append(birthdate)

    return birthdates


def estimated_probability_of_shared_birthday(number):
    """Estimate the percentage of shared birthdays."""
    simulations = 10000
    shared_birthdays = 0

    for _ in range(simulations):
        birthdates = random_birthdates(number)

        if shared_birthday(birthdates):
            shared_birthdays += 1

    return shared_birthdays / simulations * 100
