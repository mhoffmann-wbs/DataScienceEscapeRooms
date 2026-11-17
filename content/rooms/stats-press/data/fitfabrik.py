# FitFabrik's monthly figures, from the chain's own records. Loaded before your code runs.
# month: the calendar month; signups: people who joined that month; cancellations: memberships that
# ended that month.
import numpy as np
import pandas as pd

gym = pd.DataFrame({
    "month": [str(p) for p in pd.period_range("2023-01", "2025-12", freq="M")],
    "signups": [
    580, 336, 365, 310, 275, 202, 217, 184, 360, 300, 280, 292,
    511, 329, 337, 245, 273, 181, 163, 190, 321, 244, 237, 247,
    437, 283, 309, 237, 245, 162, 178, 144, 290, 230, 230, 233,
],
    "cancellations": [
    167, 172, 197, 189, 187, 159, 201, 186, 194, 165, 193, 164,
    206, 201, 208, 198, 219, 219, 206, 236, 237, 228, 266, 245,
    260, 254, 265, 300, 334, 307, 321, 331, 358, 386, 373, 378,
],
})

def _is_num(v):
    from numbers import Real
    return isinstance(v, Real) and not isinstance(v, bool) and v == v


def _is_bool(v):
    return isinstance(v, (bool, np.bool_))


def _verdict(problems):
    for p in problems:
        print(p)
    return "approved" if not problems else "rejected"


def _charts(kind):
    """The charts this run drew of one kind ("line" for show_plot, "columns" for show_bars)."""
    return [p for p in globals().get("__plots__", []) if p.get("kind") == kind]


def _first(values):
    return next((v for v in values if v is not None), None)


def _gym_check(members, peak, members_now, growing):
    """Page 5: members at the end of each month, their peak, the count now, and a chart of them."""
    problems = []
    try:
        series = [float(v) for v in list(members)]
    except Exception:
        series = None
    if series is None or len(series) != 36:
        problems.append("members should hold 36 numbers, the members at the end of each month. / members soll 36 Zahlen enthalten, die Mitglieder am Ende jedes Monats.")
    elif abs(series[-1] - 4107) > 0.5 or abs(max(series) - 5246) > 0.5:
        if abs(series[-1] - 1247) <= 0.5:
            problems.append("members starts from 0. FitFabrik had members before 2023. / members beginnt bei 0. FitFabrik hatte schon vor 2023 Mitglieder.")
        elif min(abs(series[-1] - 9957), abs(series[-1] - 12817)) <= 0.5:
            problems.append("members only adds up the sign-ups, like the ad. Members also leave. / members zählt nur die Anmeldungen zusammen, wie die Anzeige. Mitglieder gehen auch.")
        else:
            problems.append("members is off: the members at the end of each month, from the start of 2023. / members stimmt nicht: die Mitglieder am Ende jedes Monats, ab Anfang 2023.")
    if str(peak)[:7] != "2025-03":
        problems.append("peak is off: the month (e.g. \"2023-05\") at whose end FitFabrik had the most members. / peak stimmt nicht: der Monat (z. B. \"2023-05\"), an dessen Ende FitFabrik die meisten Mitglieder hatte.")
    if not _is_num(members_now) or abs(members_now - 4107) > 0.5:
        problems.append("members_now is off: FitFabrik's members at the end of December 2025. / members_now stimmt nicht: FitFabriks Mitglieder Ende Dezember 2025.")
    if not _is_bool(growing):
        problems.append("growing should be True or False. / growing soll True oder False sein.")
    elif growing:
        problems.append("growing is off: compare the members now with a year ago. / growing stimmt nicht: Vergleicht die Mitglieder jetzt mit denen vor einem Jahr.")
    if not problems and not any(len(s["values"]) == 36 and s["values"][-1] is not None and abs(s["values"][-1] - 4107) <= 0.5
               for p in _charts("line") for s in p["series"]):
        problems.append("Draw the honest chart: the members month by month, with show_plot. / Zeichnet das ehrliche Diagramm: die Mitglieder Monat für Monat, mit show_plot.")
    return _verdict(problems)
