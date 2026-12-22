"""Module to calculate meetup dates."""

import calendar
from datetime import date


# Exception personalizada para fechas que no existen.
class MeetupDayException(ValueError):
    """Exception raised when the requested meetup date does not exist."""

    def __init__(self, message):
        super().__init__(message)
        self.message = message


def meetup(year, month, week, day_of_week):
    """Find the date of a meetup based on the requested week and weekday."""

    # Diccionario para convertir los días a números.
    days = {
        "Monday": 0,
        "Tuesday": 1,
        "Wednesday": 2,
        "Thursday": 3,
        "Friday": 4,
        "Saturday": 5,
        "Sunday": 6
    }

    # Verificar que el día de la semana sea válido.
    if day_of_week not in days:
        raise MeetupDayException("That day does not exist.")

    # Obtener la cantidad de días del mes.
    total_days = calendar.monthrange(year, month)[1]

    # Buscar todas las fechas que coinciden con el día solicitado.
    matching_dates = []

    for day in range(1, total_days + 1):
        current_date = date(year, month, day)

        if current_date.weekday() == days[day_of_week]:
            matching_dates.append(current_date)

    # Buscar el día correspondiente a "teenth".
    if week == "teenth":
        for current_date in matching_dates:
            if 13 <= current_date.day <= 19:
                return current_date

    # Obtener el último día de la semana del mes.
    elif week == "last":
        return matching_dates[-1]

    # Buscar la semana solicitada.
    elif week in {"first", "second", "third", "fourth", "fifth"}:
        positions = {
            "first": 0,
            "second": 1,
            "third": 2,
            "fourth": 3,
            "fifth": 4
        }

        position = positions[week]

        if position < len(matching_dates):
            return matching_dates[position]

    # Lanzar una excepción si la fecha no existe.
    raise MeetupDayException("That day does not exist.")
