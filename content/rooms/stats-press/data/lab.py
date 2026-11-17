# The harbour lab's daily water samples from the inner basin, May and June 2025. Loaded before your code runs.
# date; cells: algae cells per millilitre.
import numpy as np
import pandas as pd

samples = pd.DataFrame({
    "date": pd.date_range("2025-05-01", "2025-06-09").strftime("%Y-%m-%d"),
    "cells": [
    1180, 1770, 2440, 3310, 4940, 6390, 9840, 13260, 19710, 27650,
    37190, 55510, 77900, 105730, 166930, 224590, 292460, 416960, 505670, 580740,
    638890, 795650, 872410, 962920, 1128790, 1307240, 1418190, 1678670, 1851450, 2265200,
    2701960, 2868110, 3522440, 3800770, 4554940, 5156100, 5753820, 6794200, 7588010, 9284740,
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


def _algae_check(doubling_before, doubling_after, dosing_works):
    """Page 1: doubling times before and after the dosing, the verdict, and a chart on a log axis."""
    problems = []
    for name, value, want, tol in (("doubling_before", doubling_before, 2.002364, 0.04), ("doubling_after", doubling_after, 5.051310, 0.1)):
        if not _is_num(value):
            problems.append(f"{name} must be a number of days. / {name} muss eine Zahl von Tagen sein.")
        elif abs(value - want) > tol:
            problems.append(f"{name} is off: how many days the cells take to double, from a straight line through log2 of the counts. Check which days belong to which side. / {name} stimmt nicht: wie viele Tage die Zellen brauchen, um sich zu verdoppeln, aus einer Geraden durch log2 der Zahlen. Prüft, welche Tage auf welche Seite gehören.")
    if not _is_bool(dosing_works):
        problems.append("dosing_works should be True or False. / dosing_works soll True oder False sein.")
    elif not dosing_works:
        problems.append("dosing_works is off: compare how fast the bloom grows before and after the dosing. / dosing_works stimmt nicht: Vergleicht, wie schnell die Blüte vor und nach der Dosierung wächst.")
    if not problems and not any(p.get("logy") and any(len([v for v in s["values"] if v is not None]) >= 30 for s in p["series"]) for p in _charts("line")):
        problems.append("Draw the honest chart: the cell counts on a log axis, show_plot(..., logy=True). / Zeichnet das ehrliche Diagramm: die Zellzahlen auf einer logarithmischen Achse, show_plot(..., logy=True).")
    return _verdict(problems)
