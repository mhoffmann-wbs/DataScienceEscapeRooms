# The harbour budget, from the council's accounts, in thousands of euros. Loaded before your code runs.
# year; tax_revenue: what the harbour tax brought in; harbour_costs: dredging, quay repairs and the harbour office.
import numpy as np
import pandas as pd

budget = pd.DataFrame({
    "year": [2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025],
    "tax_revenue": [812, 826, 835, 851, 858, 871, 884, 902, 917, 931, 948],
    "harbour_costs": [296, 309, 318, 334, 351, 372, 403, 416, 433, 452, 475],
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


def _harbour_check(review_year):
    """Page 2: the year the harbour tax was due for review, and both lines indexed to 100 on one axis."""
    problems = []
    if not _is_num(review_year) or int(review_year) != review_year:
        problems.append("review_year should be a year, e.g. 2019. / review_year soll eine Jahreszahl sein, z. B. 2019.")
    elif review_year != 2021:
        problems.append("review_year is off: the first year in which the costs, indexed, stand at least as far above the revenue as the council's rule says. / review_year stimmt nicht: das erste Jahr, in dem die Kosten, indexiert, mindestens so weit über den Einnahmen liegen, wie die Regel des Rats sagt.")
    one_axis = [] if problems else [p for p in _charts("line") if not p.get("secondary") and len(p["series"]) >= 2]
    if problems:
        pass
    elif not one_axis:
        problems.append("Draw the honest chart: revenue and costs as two lines on one y axis, with show_plot. / Zeichnet das ehrliche Diagramm: Einnahmen und Kosten als zwei Linien auf einer y-Achse, mit show_plot.")
    elif not any(sum(1 for s in p["series"] if _first(s["values"]) is not None and abs(_first(s["values"]) - 100) < 0.5) >= 2 for p in one_axis):
        problems.append("On one axis, euros hide how fast the smaller line grows. Index both lines so they start at 100. / Auf einer Achse verstecken Euro, wie schnell die kleinere Linie wächst. Indexiert beide Linien, sodass sie bei 100 beginnen.")
    return _verdict(problems)
