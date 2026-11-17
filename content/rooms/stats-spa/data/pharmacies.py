# The spa administration's file: packs of headache tablets sold per month by the pharmacies of
# Brunnfeld and of Talheim, per 1,000 residents, July 2022 to June 2025. Loaded before your code runs.
# sales: month ("YYYY-MM"), town, packs.
import numpy as np
import pandas as pd

sales = pd.DataFrame({
    "month": [str(p) for p in pd.period_range("2022-07", "2025-06", freq="M")] * 2,
    "town": ["Brunnfeld"] * 36 + ["Talheim"] * 36,
    "packs": [
    90.4, 96.8, 102.0, 105.0, 111.5, 113.3, 113.7, 112.1, 107.2, 106.8, 97.6, 93.6,
    89.6, 89.9, 94.2, 101.5, 112.0, 114.9, 115.1, 114.1, 106.0, 107.7, 94.1, 93.3,
    66.9, 54.5, 62.5, 70.8, 79.6, 78.7, 84.8, 83.7, 79.8, 65.8, 68.7, 67.0,
    89.3, 87.4, 92.2, 92.1, 107.4, 114.9, 114.0, 101.5, 104.7, 99.7, 92.5, 92.7,
    82.8, 87.5, 95.8, 103.0, 106.5, 113.6, 113.6, 107.2, 109.9, 98.5, 89.1, 90.9,
    62.4, 61.5, 66.0, 69.6, 67.6, 81.4, 81.5, 71.5, 73.0, 66.4, 66.2, 59.0,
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


def _towns_check(brunnfeld_change, talheim_change, did, water_works):
    """The two towns: the change in each town, in percent, and the difference in differences, in packs."""
    problems = []
    for name, v, ref in (("brunnfeld_change", brunnfeld_change, -29.990263), ("talheim_change", talheim_change, -31.066422)):
        if not _is_num(v):
            problems.append(f"{name} must be a number. / {name} muss eine Zahl sein.")
        elif abs(v - ref / 100) < 0.001:
            problems.append(f"{name} should be in percent (like -12.5), not a share. / {name} soll in Prozent sein (wie -12.5), kein Anteil.")
        elif abs(v + ref) < 0.05:
            problems.append(f"{name} has the wrong sign: sales fell, so the change is negative. / {name} hat das falsche Vorzeichen: Die Verkäufe sind gefallen, die Änderung ist also negativ.")
        elif abs(v - ref) > 0.05:
            problems.append(f"{name} is off: the change of the mean monthly packs from the twelve months before the switch to the twelve months from it, in percent. / {name} stimmt nicht: die Änderung der mittleren Packungen pro Monat von den zwölf Monaten vor der Umstellung zu den zwölf Monaten ab ihr, in Prozent.")
    if not _is_num(did):
        problems.append("did must be a number. / did muss eine Zahl sein.")
    elif abs(did - 0.225000) > 0.02:
        if abs(did - -0.925000) <= 0.02:
            problems.append("did compares with all months before the switch. Take the twelve months before it. / did vergleicht mit allen Monaten vor der Umstellung. Nehmt die zwölf Monate davor.")
        else:
            problems.append("did is off: Brunnfeld's change in packs per month minus Talheim's change, both from the twelve months before the switch to the twelve months from it. / did stimmt nicht: Brunnfelds Änderung in Packungen pro Monat minus die Änderung in Talheim, beide von den zwölf Monaten vor der Umstellung zu den zwölf Monaten ab ihr.")
    if not _is_bool(water_works):
        problems.append("water_works should be True or False. / water_works soll True oder False sein.")
    elif water_works:
        problems.append("water_works is off: how does Brunnfeld's drop compare with the drop in a town without the water? / water_works stimmt nicht: Wie verhält sich Brunnfelds Rückgang zum Rückgang in einer Stadt ohne das Wasser?")
    return _verdict(problems)
