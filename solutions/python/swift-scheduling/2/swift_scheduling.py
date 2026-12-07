"""Module for converting delivery descriptions into dates."""

from datetime import datetime, timedelta


def _set_time(date, hour):
    """Set the time of a date."""
    return date.replace(
        hour=hour, minute=0, second=0, microsecond=0
    )


def _asap_date(start):
    """Calculate the deadline for ASAP."""
    if start.hour < 13:
        return _set_time(start, 17)

    tomorrow = start + timedelta(days=1)
    return _set_time(tomorrow, 13)


def _eow_date(start):
    """Calculate the deadline for the end of the week."""
    if start.weekday() <= 2:
        days_until_deadline = 4 - start.weekday()
        deadline = start + timedelta(days=days_until_deadline)
        return _set_time(deadline, 17)

    days_until_deadline = 6 - start.weekday()
    deadline = start + timedelta(days=days_until_deadline)
    return _set_time(deadline, 20)


def _month_date(start, description):
    """Calculate the first workday of the requested month."""
    target_month = int(description[:-1])

    target_year = start.year
    if start.month >= target_month:
        target_year += 1

    deadline = datetime(target_year, target_month, 1, 8)

    while deadline.weekday() >= 5:
        deadline += timedelta(days=1)

    return deadline


def _quarter_date(start, description):
    """Calculate the last workday of the requested quarter."""
    target_quarter = int(description[1:])
    current_quarter = (start.month - 1) // 3 + 1

    target_year = start.year
    if current_quarter > target_quarter:
        target_year += 1

    last_month = target_quarter * 3

    if last_month == 12:
        deadline = datetime(target_year + 1, 1, 1, 8)
    else:
        deadline = datetime(target_year, last_month + 1, 1, 8)

    deadline -= timedelta(days=1)

    while deadline.weekday() >= 5:
        deadline -= timedelta(days=1)

    return deadline


def delivery_date(start, description):
    """Calculate the delivery date from a scheduling description."""
    start = datetime.fromisoformat(start)

    if description == "NOW":
        deadline = start + timedelta(hours=2)
    elif description == "ASAP":
        deadline = _asap_date(start)
    elif description == "EOW":
        deadline = _eow_date(start)
    elif description.endswith("M"):
        deadline = _month_date(start, description)
    elif description.startswith("Q"):
        deadline = _quarter_date(start, description)
    else:
        raise ValueError("Invalid delivery description.")

    return deadline.isoformat()