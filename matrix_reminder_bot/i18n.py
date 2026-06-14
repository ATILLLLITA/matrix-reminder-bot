from datetime import timedelta


def _plural_uk(value: int, one: str, few: str, many: str) -> str:
    value = abs(value)
    if value % 10 == 1 and value % 100 != 11:
        return one
    if 2 <= value % 10 <= 4 and not 12 <= value % 100 <= 14:
        return few
    return many


def format_delta_uk(delta: timedelta) -> str:
    seconds = max(1, int(delta.total_seconds()))
    units = (
        (7 * 24 * 60 * 60, "тиждень", "тижні", "тижнів"),
        (24 * 60 * 60, "день", "дні", "днів"),
        (60 * 60, "годину", "години", "годин"),
        (60, "хвилину", "хвилини", "хвилин"),
        (1, "секунду", "секунди", "секунд"),
    )
    for unit_seconds, one, few, many in units:
        value = seconds // unit_seconds
        if value:
            return f"{value} {_plural_uk(value, one, few, many)}"
    return "1 секунду"


def humanize_uk(arrow_time) -> str:
    try:
        return arrow_time.humanize(locale="uk")
    except Exception:
        return arrow_time.humanize()
