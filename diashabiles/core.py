"""Business days in Mexico using the statutory holidays of the Ley Federal del Trabajo, art. 74."""
from datetime import date, timedelta


def _nth_monday(year: int, month: int, n: int) -> date:
    d = date(year, month, 1)
    d += timedelta(days=(7 - d.weekday()) % 7)
    return d + timedelta(weeks=n - 1)


def holidays(year: int) -> dict:
    """Return {date: name} of statutory holidays for a year."""
    h = {
        date(year, 1, 1): "Año Nuevo",
        _nth_monday(year, 2, 1): "Dia de la Constitucion",
        _nth_monday(year, 3, 3): "Natalicio de Benito Juarez",
        date(year, 5, 1): "Dia del Trabajo",
        date(year, 9, 16): "Independencia",
        _nth_monday(year, 11, 3): "Revolucion Mexicana",
        date(year, 12, 25): "Navidad",
    }
    # Transmision del Poder Ejecutivo Federal: Oct 1 every six years (2024, 2030, ...).
    if year >= 2024 and (year - 2024) % 6 == 0:
        h[date(year, 10, 1)] = "Transmision del Poder Ejecutivo"
    return h


def is_business_day(d: date) -> bool:
    return d.weekday() < 5 and d not in holidays(d.year)


def add_business_days(start: date, n: int) -> date:
    """Move n business days forward (or backward if n < 0). Start day is not counted."""
    step = 1 if n >= 0 else -1
    d, left = start, abs(n)
    while left:
        d += timedelta(days=step)
        if is_business_day(d):
            left -= 1
    return d


def business_days_between(a: date, b: date) -> int:
    """Count business days in (a, b], i.e. excluding a and including b."""
    if b < a:
        return -business_days_between(b, a)
    d, count = a, 0
    while d < b:
        d += timedelta(days=1)
        if is_business_day(d):
            count += 1
    return count