# Generates the data files of The Midnight Edition. Not bundled with the site.
# Every dataset is drawn from a fixed seed, so the files come out the same on every run. The graders'
# reference values are computed here and written into the data files' _..._check functions; the
# reference solutions in solutions.json must agree with them (the room tests run them).
# The graders also look at the charts a run drew (__plots__, filled by show_plot and show_bars), so a
# station is only solved once the team has drawn the honest chart.
# Needs numpy and pandas (any recent Python with them works). Run from this folder:
#   python3 generate_data.py
import numpy as np
import pandas as pd


def wrap(values, per_line, fmt=repr):
    """A Python list literal, wrapped."""
    values = [fmt(v) for v in values]
    lines = [", ".join(values[i:i + per_line]) for i in range(0, len(values), per_line)]
    return "[\n    " + ",\n    ".join(lines) + ",\n]"


def codes(values, per_line=80):
    """A string of single characters, wrapped (compact for long lists of one-letter codes)."""
    s = "".join(values)
    return "(\n" + "\n".join(f'    "{s[i:i + per_line]}"' for i in range(0, len(s), per_line)) + "\n)"


# Shared by every grader: bilingual messages, number checks, the charts the run drew.
COMMON = '''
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
'''

# --- Page 3: burglaries on a truncated axis ----------------------------------------------------
# The proof's bar chart starts its y axis at 400 (the clue), so 412 -> 431 looks like a jump.
rng = np.random.default_rng(31)
B23, B24, AXIS = 412, 431, 400
rows = []
for year, counts in ((2023, {"burglary": B23, "attempted burglary": 168, "car break-in": 297}),
                     (2024, {"burglary": B24, "attempted burglary": 151, "car break-in": 334})):
    days = pd.date_range(f"{year}-01-01", f"{year}-12-31")
    for offence, k in counts.items():
        # more burglaries in the dark months
        w = np.where(days.month.isin([1, 2, 10, 11, 12]), 1.5, 1.0)
        for d in rng.choice(days, k, p=w / w.sum()):
            rows.append((pd.Timestamp(d), offence))
rows.sort()
districts = ["Altstadt", "Neustadt", "Hafen", "Nordkai", "Lindenhof"]
reports = pd.DataFrame({"date": [d.strftime("%d.%m.%Y") for d, _ in rows], "offence": [o for _, o in rows],
                        "district": rng.choice(districts, len(rows), p=[0.12, 0.38, 0.2, 0.12, 0.18])})
year = pd.to_datetime(reports.date, format="%d.%m.%Y").dt.year
counts = reports[reports.offence == "burglary"].groupby(year).size()
assert list(counts) == [B23, B24]
LIE = ((B24 - AXIS) / (B23 - AXIS) - 1) / (B24 / B23 - 1)
# Typical slips the grader names: all offences, attempts counted as burglaries, the ratio of the bars.
ALL = reports.groupby(year).size()
WITH_ATTEMPTS = reports[reports.offence.str.contains("burglary")].groupby(year).size()
print(f"burglaries {list(counts)}, all {list(ALL)}, with attempts {list(WITH_ATTEMPTS)}, lie factor {LIE:.3f}, "
      f"bars {((B24 - AXIS) / (B23 - AXIS)):.3f}")

off = {"burglary": "b", "attempted burglary": "a", "car break-in": "c"}
dist = {"Altstadt": "A", "Neustadt": "N", "Hafen": "H", "Nordkai": "K", "Lindenhof": "L"}
police = f'''# The police press office's log of reports, 2023 and 2024, one row per report. Loaded before your code runs.
# date: day of the report, as the police write it (day.month.year); offence: "burglary",
# "attempted burglary" or "car break-in"; district: where it happened.
import numpy as np
import pandas as pd

_off = {{"b": "burglary", "a": "attempted burglary", "c": "car break-in"}}
_dist = {{{", ".join(f'"{v}": "{k}"' for k, v in dist.items())}}}
reports = pd.DataFrame({{
    "date": {wrap(list(reports.date), 8)},
    "offence": [_off[c] for c in {codes([off[o] for o in reports.offence])}],
    "district": [_dist[c] for c in {codes([dist[d] for d in reports.district])}],
}})
{COMMON}

def _burglary_check(counts, lie_factor):
    """Page 3: burglaries per year, the proof's lie factor, and an honest bar chart."""
    problems = []
    try:
        got = {{int(k): int(v) for k, v in dict(counts).items()}}
    except Exception:
        got = None
    if got is None:
        problems.append("counts should map each year to its number of burglaries, e.g. a Series from groupby. / counts soll jedem Jahr seine Zahl an Einbrüchen zuordnen, z. B. eine Series aus groupby.")
    elif got.get(2023) != {B23} or got.get(2024) != {B24}:
        if got.get(2023) == {WITH_ATTEMPTS[2023]} and got.get(2024) == {WITH_ATTEMPTS[2024]}:
            problems.append("counts includes the attempts. The headline is about burglaries: offence \\"burglary\\". / counts enthält die Versuche. Die Schlagzeile handelt von Einbrüchen: offence \\"burglary\\".")
        elif got.get(2023) == {ALL[2023]} and got.get(2024) == {ALL[2024]}:
            problems.append("counts counts every report. Keep only the burglaries. / counts zählt jede Anzeige. Behaltet nur die Einbrüche.")
        else:
            problems.append("counts is off: the number of reports with offence \\"burglary\\" in 2023 and in 2024. Check how the dates are written. / counts stimmt nicht: die Zahl der Anzeigen mit offence \\"burglary\\" 2023 und 2024. Prüft, wie die Daten geschrieben sind.")
    if not _is_num(lie_factor):
        problems.append("lie_factor must be a number. / lie_factor muss eine Zahl sein.")
    elif abs(lie_factor - {LIE:.6f}) > 0.05:
        if abs(lie_factor - {(B24 - AXIS) / (B23 - AXIS):.6f}) <= 0.05:
            problems.append("lie_factor is how many times taller one bar is than the other. Compare the change as drawn with the change in the data, both as growth (new / old - 1). / lie_factor ist, wie viel Mal höher ein Balken ist als der andere. Vergleicht die gezeichnete Veränderung mit der in den Daten, beide als Wachstum (neu / alt - 1).")
        else:
            problems.append("lie_factor is off: the growth from 2023 to 2024 as the proof's bars show it, divided by the growth in the counts. / lie_factor stimmt nicht: das Wachstum von 2023 auf 2024, wie die Balken des Andrucks es zeigen, geteilt durch das Wachstum der Zahlen.")
    bars = [] if problems else [p for p in _charts("columns") if any([v for v in s["values"] if v is not None] == [{B23}, {B24}] for s in p["series"])]
    if problems:
        pass
    elif not bars:
        problems.append("Draw the honest chart: the two years' burglaries as bars with show_bars. / Zeichnet das ehrliche Diagramm: die Einbrüche der beiden Jahre als Balken mit show_bars.")
    elif all(p.get("ylim", [0])[0] > 0 for p in bars):
        problems.append("Your bars still start above 0, so their lengths don't compare. Let the axis start at 0. / Eure Balken beginnen noch über 0, ihre Längen lassen sich so nicht vergleichen. Lasst die Achse bei 0 beginnen.")
    return _verdict(problems)
'''

# --- Page 5: FitFabrik's cumulative sign-ups -------------------------------------------------
# Sign-ups keep coming (with a January rush), but cancellations overtake them in spring 2025:
# members peak in March 2025. The ad shows sign-ups added up, which can only rise.
START = 2860  # members on 1 January 2023 (the annual report clue)
months = pd.period_range("2023-01", "2025-12", freq="M")
rng = np.random.default_rng(55)
t = np.arange(len(months))
season = np.where(months.month == 1, 1.9, np.where(months.month.isin([2, 3, 9]), 1.25, np.where(months.month.isin([6, 7, 8]), 0.7, 1.0)))
signups = np.round((300 - 2.5 * t) * season + rng.normal(0, 12, len(t))).astype(int)
cancel = np.round(170 + 0.17 * t ** 2 + rng.normal(0, 12, len(t))).astype(int)
members = START + np.cumsum(signups - cancel)
peak_i = int(np.argmax(members))
second = np.sort(members)[-2]
print(f"gym: peak {months[peak_i]} with {members[peak_i]} (next best {second}), now {members[-1]}, "
      f"sign-ups total {signups.sum()}, cancellations {cancel.sum()}")
assert str(months[peak_i]) == "2025-03" and members[peak_i] - second >= 15
PEAK, PEAK_N, NOW = str(months[peak_i]), int(members[peak_i]), int(members[-1])
fitfabrik = f'''# FitFabrik's monthly figures, from the chain's own records. Loaded before your code runs.
# month: the calendar month; signups: people who joined that month; cancellations: memberships that
# ended that month.
import numpy as np
import pandas as pd

gym = pd.DataFrame({{
    "month": [str(p) for p in pd.period_range("2023-01", "2025-12", freq="M")],
    "signups": {wrap([int(v) for v in signups], 12)},
    "cancellations": {wrap([int(v) for v in cancel], 12)},
}})
{COMMON}

def _gym_check(members, peak, members_now, growing):
    """Page 5: members at the end of each month, their peak, the count now, and a chart of them."""
    problems = []
    try:
        series = [float(v) for v in list(members)]
    except Exception:
        series = None
    if series is None or len(series) != 36:
        problems.append("members should hold 36 numbers, the members at the end of each month. / members soll 36 Zahlen enthalten, die Mitglieder am Ende jedes Monats.")
    elif abs(series[-1] - {NOW}) > 0.5 or abs(max(series) - {PEAK_N}) > 0.5:
        if abs(series[-1] - {NOW - START}) <= 0.5:
            problems.append("members starts from 0. FitFabrik had members before 2023. / members beginnt bei 0. FitFabrik hatte schon vor 2023 Mitglieder.")
        elif min(abs(series[-1] - {int(signups.sum())}), abs(series[-1] - {int(signups.sum()) + START})) <= 0.5:
            problems.append("members only adds up the sign-ups, like the ad. Members also leave. / members zählt nur die Anmeldungen zusammen, wie die Anzeige. Mitglieder gehen auch.")
        else:
            problems.append("members is off: the members at the end of each month, from the start of 2023. / members stimmt nicht: die Mitglieder am Ende jedes Monats, ab Anfang 2023.")
    if str(peak)[:7] != "{PEAK}":
        problems.append("peak is off: the month (e.g. \\"2023-05\\") at whose end FitFabrik had the most members. / peak stimmt nicht: der Monat (z. B. \\"2023-05\\"), an dessen Ende FitFabrik die meisten Mitglieder hatte.")
    if not _is_num(members_now) or abs(members_now - {NOW}) > 0.5:
        problems.append("members_now is off: FitFabrik's members at the end of December 2025. / members_now stimmt nicht: FitFabriks Mitglieder Ende Dezember 2025.")
    if not _is_bool(growing):
        problems.append("growing should be True or False. / growing soll True oder False sein.")
    elif growing:
        problems.append("growing is off: compare the members now with a year ago. / growing stimmt nicht: Vergleicht die Mitglieder jetzt mit denen vor einem Jahr.")
    if not problems and not any(len(s["values"]) == 36 and s["values"][-1] is not None and abs(s["values"][-1] - {NOW}) <= 0.5
               for p in _charts("line") for s in p["series"]):
        problems.append("Draw the honest chart: the members month by month, with show_plot. / Zeichnet das ehrliche Diagramm: die Mitglieder Monat für Monat, mit show_plot.")
    return _verdict(problems)
'''

# --- Page 4: the flu, counted per district ----------------------------------------------------
# Neustadt has the most cases because most people live there; per resident, the Altstadt is hit hardest.
POP = {"Altstadt": 9600, "Neustadt": 48200, "Hafen": 31500, "Nordkai": 14100, "Lindenhof": 22800}
CASES = {"Altstadt": 394, "Neustadt": 1478, "Hafen": 853, "Nordkai": 402, "Lindenhof": 551}
rng = np.random.default_rng(77)
rows = []
for d, k in CASES.items():
    weeks = rng.choice(np.arange(1, 13), k, p=np.bincount(np.clip(rng.normal(6, 2.2, 4000).round().astype(int), 1, 12), minlength=13)[1:] / 4000)
    ages = np.clip(rng.gamma(2.2, 17, k), 0, 97).astype(int)
    rows += [(int(w), d, int(a)) for w, a in zip(weeks, ages)]
rng.shuffle(rows)
rows.sort(key=lambda r: r[0])
flu = pd.DataFrame(rows, columns=["week", "district", "age"])
rates = {d: CASES[d] / POP[d] * 1000 for d in POP}
WORST = max(rates, key=rates.get)
print("flu per 1,000:", {d: round(r, 2) for d, r in rates.items()}, "worst", WORST, "most cases", max(CASES, key=CASES.get))
assert WORST == "Altstadt" and int(rates["Altstadt"]) == 41
health = f'''# The health office's flu reports for this winter, weeks 1 to 12, one row per confirmed case.
# Loaded before your code runs. week: week of the report; district: where the patient lives; age.
import numpy as np
import pandas as pd

_dist = {{{", ".join(f'"{c}": "{d}"' for d, c in dist.items())}}}
flu = pd.DataFrame({{
    "week": {wrap([r[0] for r in rows], 30)},
    "district": [_dist[c] for c in {codes([dist[r[1]] for r in rows])}],
    "age": {wrap([r[2] for r in rows], 24)},
}})
{COMMON}
_RATES = {{{", ".join(f'"{d}": {r:.6f}' for d, r in rates.items())}}}


def _flu_check(rates, worst):
    """Page 4: cases per 1,000 residents per district, the worst district, and a bar chart of the rates."""
    problems = []
    try:
        got = {{str(k): float(v) for k, v in dict(rates).items()}}
    except Exception:
        got = None
    if got is None or set(got) != set(_RATES):
        problems.append("rates should map each of the five districts to its cases per 1,000 residents. / rates soll jedem der fünf Stadtteile seine Fälle pro 1.000 Einwohner zuordnen.")
    elif any(abs(got[d] - r) > 0.05 for d, r in _RATES.items()):
        if all(abs(got[d] - r / 1000) <= 0.0001 for d, r in _RATES.items()):
            problems.append("rates are per resident. The headline needs them per 1,000 residents. / rates sind pro Einwohner. Die Schlagzeile braucht sie pro 1.000 Einwohner.")
        else:
            problems.append("rates is off: each district's cases divided by its residents, times 1,000. / rates stimmt nicht: die Fälle jedes Stadtteils geteilt durch seine Einwohner, mal 1.000.")
    if str(worst).strip().casefold() != "{WORST.casefold()}":
        problems.append("worst is off: the district with the most cases per resident. / worst stimmt nicht: der Stadtteil mit den meisten Fällen pro Einwohner.")
    want = sorted(_RATES.values())
    drawn = bool(problems)
    for p in _charts("columns"):
        for s in p["series"]:
            v = sorted(x for x in s["values"] if x is not None)
            if len(v) == 5 and v[-1] > 0 and all(abs(a / v[-1] - b / want[-1]) < 0.01 for a, b in zip(v, want)):
                drawn = True
    if not drawn:
        problems.append("Draw the honest chart: the five districts' rates as bars, with show_bars. / Zeichnet das ehrliche Diagramm: die Raten der fünf Stadtteile als Balken, mit show_bars.")
    return _verdict(problems)
'''

# --- Page 2: the harbour budget on two y axes --------------------------------------------------
# Each axis of the council's chart is fitted to its own line, so any two rising lines look alike.
# Indexed to 2015 = 100, the costs pull away; the council's rule (a clue) triggers at 25 points.
years = list(range(2015, 2026))
revenue = [812, 826, 835, 851, 858, 871, 884, 902, 917, 931, 948]
costs = [296, 309, 318, 334, 351, 372, 403, 416, 433, 452, 475]
idx_r = [r / revenue[0] * 100 for r in revenue]
idx_c = [c / costs[0] * 100 for c in costs]
gap = [c - r for c, r in zip(idx_c, idx_r)]
REVIEW = next(y for y, g in zip(years, gap) if g >= 25)
print("harbour gap by year:", {y: round(g, 1) for y, g in zip(years, gap)}, "review", REVIEW)
assert REVIEW == 2021 and abs(gap[REVIEW - 2015] - 25) > 1 and abs(gap[REVIEW - 2016] - 25) > 1
council = f'''# The harbour budget, from the council's accounts, in thousands of euros. Loaded before your code runs.
# year; tax_revenue: what the harbour tax brought in; harbour_costs: dredging, quay repairs and the harbour office.
import numpy as np
import pandas as pd

budget = pd.DataFrame({{
    "year": {years},
    "tax_revenue": {revenue},
    "harbour_costs": {costs},
}})
{COMMON}

def _harbour_check(review_year):
    """Page 2: the year the harbour tax was due for review, and both lines indexed to 100 on one axis."""
    problems = []
    if not _is_num(review_year) or int(review_year) != review_year:
        problems.append("review_year should be a year, e.g. 2019. / review_year soll eine Jahreszahl sein, z. B. 2019.")
    elif review_year != {REVIEW}:
        problems.append("review_year is off: the first year in which the costs, indexed, stand at least as far above the revenue as the council's rule says. / review_year stimmt nicht: das erste Jahr, in dem die Kosten, indexiert, mindestens so weit über den Einnahmen liegen, wie die Regel des Rats sagt.")
    one_axis = [] if problems else [p for p in _charts("line") if not p.get("secondary") and len(p["series"]) >= 2]
    if problems:
        pass
    elif not one_axis:
        problems.append("Draw the honest chart: revenue and costs as two lines on one y axis, with show_plot. / Zeichnet das ehrliche Diagramm: Einnahmen und Kosten als zwei Linien auf einer y-Achse, mit show_plot.")
    elif not any(sum(1 for s in p["series"] if _first(s["values"]) is not None and abs(_first(s["values"]) - 100) < 0.5) >= 2 for p in one_axis):
        problems.append("On one axis, euros hide how fast the smaller line grows. Index both lines so they start at 100. / Auf einer Achse verstecken Euro, wie schnell die kleinere Linie wächst. Indexiert beide Linien, sodass sie bei 100 beginnen.")
    return _verdict(problems)
'''

# --- Page 1: the algae bloom on a log axis ----------------------------------------------------
# Cells double every 2 days until the copper dosing on 19 May (a clue), then every 5 days. On a linear
# axis the curve keeps steepening after the dosing; on a log axis the line visibly bends flatter.
days = pd.date_range("2025-05-01", "2025-06-09")
DOSE = pd.Timestamp("2025-05-19")
rng = np.random.default_rng(19)
log2 = []
level = np.log2(1200)
for d in days:
    log2.append(level)
    level += 1 / 2 if d < DOSE - pd.Timedelta(days=1) else 1 / 5
cells = np.round(2 ** (np.array(log2) + rng.normal(0, 0.06, len(days))), -1).astype(int)
x = np.arange(len(days))
before = days < DOSE
DB = 1 / np.polyfit(x[before], np.log2(cells[before]), 1)[0]
DA = 1 / np.polyfit(x[~before], np.log2(cells[~before]), 1)[0]
# The same fits with the dosing day on the other side, and fits on the raw counts (no log).
DB2 = 1 / np.polyfit(x[days <= DOSE], np.log2(cells[days <= DOSE]), 1)[0]
DA2 = 1 / np.polyfit(x[days > DOSE], np.log2(cells[days > DOSE]), 1)[0]
print(f"algae: doubling before {DB:.3f} ({DB2:.3f}), after {DA:.3f} ({DA2:.3f}), last count {cells[-1]}")
assert round(DA) == 5 and round(DA2) == 5 and round(DB) == 2 and round(DB2) == 2
lab = f'''# The harbour lab's daily water samples from the inner basin, May and June 2025. Loaded before your code runs.
# date; cells: algae cells per millilitre.
import numpy as np
import pandas as pd

samples = pd.DataFrame({{
    "date": pd.date_range("2025-05-01", "2025-06-09").strftime("%Y-%m-%d"),
    "cells": {wrap([int(v) for v in cells], 10)},
}})
{COMMON}

def _algae_check(doubling_before, doubling_after, dosing_works):
    """Page 1: doubling times before and after the dosing, the verdict, and a chart on a log axis."""
    problems = []
    for name, value, want, tol in (("doubling_before", doubling_before, {DB:.6f}, 0.04), ("doubling_after", doubling_after, {DA:.6f}, 0.1)):
        if not _is_num(value):
            problems.append(f"{{name}} must be a number of days. / {{name}} muss eine Zahl von Tagen sein.")
        elif abs(value - want) > tol:
            problems.append(f"{{name}} is off: how many days the cells take to double, from a straight line through log2 of the counts. Check which days belong to which side. / {{name}} stimmt nicht: wie viele Tage die Zellen brauchen, um sich zu verdoppeln, aus einer Geraden durch log2 der Zahlen. Prüft, welche Tage auf welche Seite gehören.")
    if not _is_bool(dosing_works):
        problems.append("dosing_works should be True or False. / dosing_works soll True oder False sein.")
    elif not dosing_works:
        problems.append("dosing_works is off: compare how fast the bloom grows before and after the dosing. / dosing_works stimmt nicht: Vergleicht, wie schnell die Blüte vor und nach der Dosierung wächst.")
    if not problems and not any(p.get("logy") and any(len([v for v in s["values"] if v is not None]) >= 30 for s in p["series"]) for p in _charts("line")):
        problems.append("Draw the honest chart: the cell counts on a log axis, show_plot(..., logy=True). / Zeichnet das ehrliche Diagramm: die Zellzahlen auf einer logarithmischen Achse, show_plot(..., logy=True).")
    return _verdict(problems)
'''

for name, src in (("police", police), ("fitfabrik", fitfabrik), ("health", health), ("council", council), ("lab", lab)):
    with open(f"data/{name}.py", "w") as f:
        f.write(src)
print(f"press code: {round(LIE)}{round(DA)}{REVIEW % 100}; harbour PIN: {PEAK[5:]}{int(rates[WORST])}")
