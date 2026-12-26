"""Format ledger entries for different currencies and locales."""

from datetime import datetime


class LedgerEntry:
    """Represent an entry in the ledger."""

    def __init__(self):
        self.date = None
        self.description = None
        self.change = None


def create_entry(date, description, change):
    """Create a ledger entry."""
    entry = LedgerEntry()
    entry.date = datetime.strptime(date, "%Y-%m-%d")
    entry.description = description
    entry.change = change
    return entry


def _format_description(description):
    """Format the description to fit the ledger column."""
    if len(description) > 25:
        return description[:22] + "..."

    return description.ljust(25)


def _format_change(change, currency, locale):
    """Format a monetary change according to currency and locale."""
    symbol = "$" if currency == "USD" else "€"

    whole, cents = divmod(abs(change), 100)

    if locale == "en_US":
        amount = f"{whole:,}.{cents:02d}"
        formatted = f"{symbol}{amount}"

        if change < 0:
            formatted = f"({formatted})"
        else:
            formatted += " "

    else:
        whole = f"{whole:,}".replace(",", ".")
        amount = f"{whole},{cents:02d}"
        sign = "-" if change < 0 else ""
        formatted = f"{symbol} {sign}{amount} "

    return formatted.rjust(13)


def format_entries(currency, locale, entries):
    """Format all ledger entries into a table."""
    if locale == "en_US":
        header = (
            "Date       | Description               | Change       "
        )
        date_format = "%m/%d/%Y"
    else:
        header = (
            "Datum      | Omschrijving              | Verandering  "
        )
        date_format = "%d-%m-%Y"

    sorted_entries = sorted(
        entries,
        key=lambda entry: (
            entry.date,
            entry.change,
            entry.description
        )
    )

    rows = [header]

    for entry in sorted_entries:
        date = entry.date.strftime(date_format)
        description = _format_description(entry.description)
        change = _format_change(entry.change, currency, locale)

        row = f"{date} | {description} | {change}"
        rows.append(row)

    return "\n".join(rows)
