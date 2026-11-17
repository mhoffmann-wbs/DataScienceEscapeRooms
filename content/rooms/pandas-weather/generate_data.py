# Generates the data files of The Weather Station Archive. Not bundled with the site.
# Every dataset is drawn from a fixed seed or written out by hand, so the files come out the same on every run.
# The graders' reference values are computed here and written into the data files' _..._check functions; the
# reference solutions in solutions.json must agree with them (the room tests run them in Pyodide).
# Needs numpy and pandas (any recent Python with them works). Run from this folder:
#   python3 generate_data.py
import json
import re
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd

VIENNA = ZoneInfo("Europe/Vienna")
UTC = timezone.utc


def fill(template, **values):
    """Replaces __NAME__ placeholders, so grader code can stay plain Python with ordinary braces."""
    for k, v in values.items():
        template = template.replace(f"__{k}__", str(v))
    assert not re.search(r"__[A-Z][A-Z_]*__", template), "unfilled placeholder"
    return template


def lines(s, width=100):
    """A long string as a parenthesised run of string literals."""
    return "(\n" + "\n".join(f"    {s[i:i + width]!r}" for i in range(0, len(s), width)) + "\n)"


# Shared by every grader: bilingual messages, number checks.
COMMON = '''

def _is_num(v):
    from numbers import Real
    return isinstance(v, Real) and not isinstance(v, bool) and v == v


def _verdict(problems):
    for p in problems:
        print(p)
    return "approved" if not problems else "rejected"


def _utc(v):
    """A single time as a UTC Timestamp (naive times count as UTC), or None."""
    import pandas as _pd
    try:
        t = _pd.Timestamp(v)
    except Exception:
        return None
    if t is _pd.NaT or t != t:
        return None
    return t.tz_localize("UTC") if t.tzinfo is None else t.tz_convert("UTC")
'''

# --- The mast computer: an API with pages and a cursor ---------------------------------------------------
# 10-minute records from the anemometer on the north mast, 25 Oct 2025 12:00 UTC to 26 Oct 11:50 UTC.
# The storm peaks around 01:00 UTC. The top gust (214 at 01:40) and the one after it (209 at 01:50) fall
# within 10 minutes of Agnes de-icing the cups at 01:45 UTC (the second 02:45 on the station clock), so
# the highest gust the committee accepts is 205 at 00:50 UTC.
rng = np.random.default_rng(2025)
start = datetime(2025, 10, 25, 12, 0, tzinfo=UTC)
times = [start + timedelta(minutes=10 * i) for i in range(144)]
hours = np.array([(t - datetime(2025, 10, 26, 1, 0, tzinfo=UTC)).total_seconds() / 3600 for t in times])
gust = 62 + 128 * np.exp(-((hours / 4.2) ** 2)) + rng.normal(0, 6, 144)
gust = np.clip(np.round(gust), 35, 196).astype(int)
special = {"00:50": 205, "01:30": 201, "01:40": 214, "01:50": 209}
for i, t in enumerate(times):
    key = t.strftime("%H:%M")
    if t.day == 26 and key in special:
        gust[i] = special[key]
speed = np.round(gust * rng.uniform(0.58, 0.7, 144)).astype(int)
direction = np.round(rng.normal(285, 12, 144) / 5).astype(int) * 5
temp = np.round(-1.5 - 7 * (1 / (1 + np.exp(-hours / 2))) + rng.normal(0, 0.3, 144), 1)
records = [
    {
        "time": t.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "temperature": {"value": float(temp[i]), "unit": "°C"},
        "wind": {"speed": int(speed[i]), "gust": int(gust[i]), "direction": int(direction[i]), "unit": "km/h"},
    }
    for i, t in enumerate(times)
]
# Each page repeats the last record of the page before (the API pages by time, start inclusive).
cursors = ["", "c7Hq2", "c9Lm4", "cB3x8", "cF6k1", "cR2w5"]
pages = {}
for p, cur in enumerate(cursors):
    chunk = records[24 * p: 24 * p + 25]
    pages[cur] = {
        "station": "HFN",
        "count": len(chunk),
        "data": chunk,
        "next": cursors[p + 1] if p + 1 < len(cursors) else None,
    }
raw_rows = sum(len(pg["data"]) for pg in pages.values())
assert raw_rows == 149 and len(records) == 144
obs = pd.DataFrame({"time": pd.to_datetime([r["time"] for r in records]), "gust": gust})
assert obs.gust.max() == 214 and (obs.gust == 214).sum() == 1
deice = pd.Timestamp("2025-10-26 01:45", tz="UTC")
valid = obs[(obs.time - deice).abs() > pd.Timedelta(minutes=10)]
assert valid.gust.max() == 205 and (valid.gust == 205).sum() == 1
assert valid.loc[valid.gust.idxmax(), "time"] == pd.Timestamp("2025-10-26 00:50", tz="UTC")
assert obs.gust[obs.time != pd.Timestamp("2025-10-26 01:40", tz="UTC")].max() == 209
first_page_max = max(r["wind"]["gust"] for r in pages[""]["data"])
assert first_page_max < 150
# the de-icing read as the first 02:45 (00:45 UTC) would void 00:40 and 00:50 instead, and keep 214
wrong = obs[(obs.time - pd.Timestamp("2025-10-26 00:45", tz="UTC")).abs() > pd.Timedelta(minutes=10)]
assert wrong.gust.max() == 214

MAST = '''# The mast computer: the station's weather API, as the archive keeps it. Loaded before your code runs.
# api_get(cursor) returns one page of 10-minute records from the anemometer on the north mast, already parsed
# from JSON (a dict); the page's "next" holds the cursor for the page after it, or None on the last page.
import copy as _copy
import json as _json

_PAGES = _json.loads(__PAGES__)


def api_get(cursor=None):
    """One page of the station API: api_get() for the first page, api_get(cursor) for the next ones."""
    key = "" if cursor is None else cursor
    if key not in _PAGES:
        raise ValueError(f"400 Bad Request: unknown cursor {cursor!r}")
    return _copy.deepcopy(_PAGES[key])
__COMMON__

def _mast_check(obs, n_records, peak_gust, record_gust, record_time):
    """The mast: every record once, the highest gust of all, and the highest gust the committee accepts."""
    import pandas as _pd
    problems = []
    if not isinstance(obs, _pd.DataFrame):
        problems.append("obs should be a DataFrame with one row per 10-minute record. / obs soll ein DataFrame mit einer Zeile pro 10-Minuten-Datensatz sein.")
    elif not any("gust" in str(c) for c in obs.columns):
        problems.append("obs has no gust column: flatten the nested records so that each value gets its own column. / obs hat keine Spalte mit den Böen: Macht die verschachtelten Datensätze flach, sodass jeder Wert eine eigene Spalte bekommt.")
    elif len(obs) == 25:
        problems.append("obs only holds the first page. Follow the cursor in next until there is no next page. / obs enthält nur die erste Seite. Folgt dem Cursor in next, bis es keine nächste Seite mehr gibt.")
    elif len(obs) == 149:
        problems.append("obs has 149 rows, but some records are in it twice: each page starts with the last record of the page before. / obs hat 149 Zeilen, aber manche Datensätze stehen doppelt darin: Jede Seite beginnt mit dem letzten Datensatz der Seite davor.")
    elif len(obs) != 144:
        problems.append("obs should have one row per 10-minute record of all pages, each record once. / obs soll eine Zeile pro 10-Minuten-Datensatz aller Seiten haben, jeden Datensatz einmal.")
    if not _is_num(n_records) or int(n_records) != 144:
        problems.append("n_records is off: how many different 10-minute records do all pages hold together? / n_records stimmt nicht: Wie viele verschiedene 10-Minuten-Datensätze enthalten alle Seiten zusammen?")
    if not _is_num(peak_gust) or abs(peak_gust - 214) > 0.01:
        if _is_num(peak_gust) and abs(peak_gust - __FIRST_MAX__) < 0.01:
            problems.append("peak_gust is the highest gust of the first page only. / peak_gust ist die höchste Böe nur der ersten Seite.")
        else:
            problems.append("peak_gust is off: the highest gust in all records, in km/h. / peak_gust stimmt nicht: die höchste Böe in allen Datensätzen, in km/h.")
    if not _is_num(record_gust) or abs(record_gust - 205) > 0.01:
        if _is_num(record_gust) and abs(record_gust - 214) < 0.01:
            problems.append("record_gust is the highest gust of all. Does the committee accept every reading? / record_gust ist die höchste Böe überhaupt. Erkennt die Kommission jede Messung an?")
        elif _is_num(record_gust) and abs(record_gust - 209) < 0.01:
            problems.append("record_gust leaves out only one reading. Look again at how much time around the disturbance doesn't count. / record_gust lässt nur eine Messung weg. Schaut noch einmal, wie viel Zeit um die Störung herum nicht zählt.")
        else:
            problems.append("record_gust is off: the highest gust the committee accepts, in km/h. / record_gust stimmt nicht: die höchste Böe, die die Kommission anerkennt, in km/h.")
    t = _utc(record_time)
    if t is None:
        problems.append("record_time should be the time of record_gust, e.g. a Timestamp. / record_time soll die Zeit von record_gust sein, z. B. ein Timestamp.")
    elif t != _pd.Timestamp("2025-10-26 00:50", tz="UTC"):
        problems.append("record_time is off: when, in UTC, was record_gust measured? / record_time stimmt nicht: Wann, in UTC, wurde record_gust gemessen?")
    return _verdict(problems)
'''
with open("data/mast.py", "w") as f:
    f.write(fill(MAST, PAGES=lines(json.dumps(pages, ensure_ascii=False, separators=(",", ":"))), COMMON=COMMON, FIRST_MAX=first_page_max))

# --- The yearbook: the logger's hourly temperatures, in UTC --------------------------------------------
rng = np.random.default_rng(3106)
utc_index = pd.date_range("2025-01-01 00:00", "2025-12-31 23:00", freq="h", tz="UTC")
n = len(utc_index)
doy = utc_index.dayofyear.to_numpy() + utc_index.hour.to_numpy() / 24
season = -5.0 - 7.5 * np.cos(2 * np.pi * (doy - 22) / 365)
amp = 1.6 + 1.4 * np.sin(np.pi * (doy - 30) / 365).clip(0)
diurnal = amp * np.cos(2 * np.pi * (utc_index.hour.to_numpy() - 13) / 24)
weather = np.zeros(n)
e = rng.normal(0, 0.62, n)
for i in range(1, n):
    weather[i] = 0.985 * weather[i - 1] + e[i]
temps = season + diurnal + weather
local_index = utc_index.tz_convert(VIENNA)


def counts(t):
    s = pd.Series(t, index=local_index)
    d = s.resample("D").agg(["min", "max"]).loc["2025"]
    u = pd.Series(t, index=utc_index).resample("D").agg(["min", "max"])
    return d, u


# Make a few days differ between local and UTC days: a warm (or cold) spell in the hours that belong to the
# next local day but to this UTC day, next to a day that already isn't an ice (or frost) day.
d, u = counts(temps)
pos = {t: i for i, t in enumerate(utc_index)}
ice_local = (d["max"] < 0)
picked = 0
for day in d.index[:-1]:
    if picked >= 5:
        break
    nxt = day + pd.Timedelta(days=1)
    if not (ice_local[day] and not ice_local.get(nxt, True) and -3 < d.loc[day, "max"] < -0.3):
        continue
    if day.month in (1, 12):
        continue
    # UTC hours of this UTC day that already belong to the next local day
    day_utc = pd.Timestamp(day.date(), tz="UTC")
    hrs = [day_utc + pd.Timedelta(hours=h) for h in range(24) if (day_utc + pd.Timedelta(hours=h)).tz_convert(VIENNA).date() == nxt.date()]
    for t in hrs:
        temps[pos[t]] = 0.6 + rng.uniform(0, 0.8)
    picked += 1
d, u = counts(temps)
frost_local = d["min"] < 0
picked = 0
for day in d.index[:-1]:
    if picked >= 3:
        break
    nxt = day + pd.Timedelta(days=1)
    if not (not frost_local[day] and frost_local.get(nxt, False) and d.loc[day, "min"] < 2.5):
        continue
    day_utc = pd.Timestamp(day.date(), tz="UTC")
    hrs = [day_utc + pd.Timedelta(hours=h) for h in range(24) if (day_utc + pd.Timedelta(hours=h)).tz_convert(VIENNA).date() == nxt.date()]
    for t in hrs:
        temps[pos[t]] = -0.4 - rng.uniform(0, 0.8)
    picked += 1
# the last UTC hour is already 1 January 2026 on the station clock: keep it below zero (a 2026 "ice day")
temps[-1] = min(temps[-1], -4.2)
temps = np.round(temps, 1)

d, u = counts(temps)
ice_days = int((d["max"] < 0).sum())
frost_days = int((d["min"] < 0).sum())
monthly_ice = [int(x) for x in (d["max"] < 0).resample("MS").sum()]
u_ice = int((u["max"] < 0).sum())
u_frost = int((u["min"] < 0).sum())
s_local = pd.Series(temps, index=local_index)
all_local = s_local.resample("D").agg(["min", "max"])
local_with_2026_ice = int((all_local["max"] < 0).sum())
local_with_2026_frost = int((all_local["min"] < 0).sum())
assert local_with_2026_ice == ice_days + 1 and local_with_2026_frost == frost_days + 1
assert u_ice != ice_days and u_frost != frost_days, (u_ice, ice_days, u_frost, frost_days)
assert sum(monthly_ice) == ice_days
print("yearbook", ice_days, frost_days, monthly_ice, "utc", u_ice, u_frost)

YEARBOOK = '''# The yearbook shelf: the temperature logger's file for 2025. Loaded before your code runs.
# logger: one row per hour, time (as the logger writes it: UTC, in "YYYY-MM-DD HH:MM") and temp (°C).
import pandas as _pd

_T = __TEMPS__
logger = _pd.DataFrame({
    "time": _pd.date_range("2025-01-01 00:00", periods=len(_T), freq="h").strftime("%Y-%m-%d %H:%M"),
    "temp": _T,
})
del _T
__COMMON__

def _yearbook_check(ice_days, frost_days, monthly_ice):
    """The yearbook: ice days and frost days of 2025, counted on the station clock, and the ice days per month."""
    problems = []
    for name, v, right, utc, extra in (("ice_days", ice_days, __ICE__, __UICE__, __ICE__ + 1), ("frost_days", frost_days, __FROST__, __UFROST__, __FROST__ + 1)):
        if not _is_num(v):
            problems.append(f"{name} must be a number. / {name} muss eine Zahl sein.")
        elif int(v) == utc and utc != right:
            problems.append(f"{name} counts the logger's days, from midnight to midnight UTC. Which days does the yearbook count? / {name} zählt die Tage des Loggers, von Mitternacht bis Mitternacht UTC. Welche Tage zählt das Jahrbuch?")
        elif int(v) == extra:
            problems.append(f"{name} counts one day too many: is every day you count a day of 2025? / {name} zählt einen Tag zu viel: Ist jeder Tag, den ihr zählt, ein Tag von 2025?")
        elif int(v) != right:
            problems.append(f"{name} is off: how many days of 2025 fit the yearbook's definition? / {name} stimmt nicht: Wie viele Tage von 2025 passen zur Definition des Jahrbuchs?")
    try:
        got = [int(x) for x in list(monthly_ice)]
    except Exception:
        got = None
    if got is None:
        problems.append("monthly_ice should be the ice days of each month, January first (a list or a Series). / monthly_ice sollen die Eistage jedes Monats sein, Januar zuerst (eine Liste oder eine Series).")
    elif len(got) == 13:
        problems.append("monthly_ice has 13 months: one of them isn't in 2025. / monthly_ice hat 13 Monate: Einer davon liegt nicht in 2025.")
    elif len(got) != 12:
        problems.append("monthly_ice should have 12 values, one per month of 2025. / monthly_ice soll 12 Werte haben, einen pro Monat von 2025.")
    elif got != __MONTHLY__:
        problems.append("monthly_ice is off: the number of ice days in each month, January first. / monthly_ice stimmt nicht: die Zahl der Eistage in jedem Monat, Januar zuerst.")
    return _verdict(problems)
'''
temp_text = "[\n" + "\n".join("    " + ", ".join(repr(float(x)) for x in temps[i:i + 24]) + "," for i in range(0, n, 24)) + "\n]"
with open("data/yearbook.py", "w") as f:
    f.write(fill(YEARBOOK, TEMPS=temp_text, COMMON=COMMON, ICE=ice_days, FROST=frost_days, UICE=u_ice, UFROST=u_frost, MONTHLY=monthly_ice))

# --- Agnes's logbook: local times as written on the station clock -------------------------------------
# B observation (07:00, 14:00, 19:00), S snow depth (07:30, Oct-May), H generator and heating check (Mondays
# 10:00), E anemometer de-iced (irregular, in the cold months, and twice in the storm night).
rng = np.random.default_rng(1884)
temp_at = pd.Series(temps, index=local_index)
entries = []  # (local naive datetime, code, reading, fold) in the order written; fold 1 = second of a doubled hour
snow = 180.0
storm_day = datetime(2025, 10, 25).date()
deice_days = sorted(rng.choice([d for d in pd.date_range("2025-01-02", "2025-12-30") if d.month in (1, 2, 3, 4, 11, 12)], 16, replace=False))
deice_days = {pd.Timestamp(x).date() for x in deice_days}


def reading_at(dt, fold=0):
    t = pd.Timestamp(datetime(dt.year, dt.month, dt.day, dt.hour, fold=fold, tzinfo=VIENNA))
    return float(temp_at[t]) if t in temp_at.index else float("nan")


for day in pd.date_range("2025-01-01", "2025-12-31"):
    day = day.date()
    base = datetime(day.year, day.month, day.day)
    todays = []
    if day == datetime(2025, 3, 30).date():
        todays.append((base + timedelta(hours=2, minutes=30), "S", round(snow), 0))  # Felix, the winter trainee
    todays.append((base + timedelta(hours=7), "B", reading_at(base + timedelta(hours=7)), 0))
    if (day.month <= 5 or day.month >= 10) and day != datetime(2025, 3, 30).date():
        todays.append((base + timedelta(hours=7, minutes=30), "S", round(snow), 0))
    if day.weekday() == 0:
        todays.append((base + timedelta(hours=10), "H", float("nan"), 0))
    if day in deice_days:
        m = int(rng.integers(8 * 12, 17 * 12)) * 5
        todays.append((base + timedelta(minutes=m), "E", float("nan"), 0))
    todays.append((base + timedelta(hours=14), "B", reading_at(base + timedelta(hours=14)), 0))
    todays.append((base + timedelta(hours=19), "B", reading_at(base + timedelta(hours=19)), 0))
    if day == storm_day:
        todays.append((base + timedelta(hours=23, minutes=10), "E", float("nan"), 0))
        for hh, mm in [(22, 0), (22, 30), (23, 0), (23, 30)]:
            todays.append((base + timedelta(hours=hh, minutes=mm), "B", reading_at(base + timedelta(hours=hh)), 0))
    if day == storm_day + timedelta(days=1):
        night = [(0, 0, 0), (0, 30, 0), (1, 0, 0), (1, 30, 0), (2, 0, 0), (2, 30, 0), (2, 0, 1), (2, 30, 1), (3, 0, 0), (3, 30, 0), (4, 0, 0), (4, 30, 0), (5, 0, 0)]
        for hh, mm, fold in night:
            todays.append((base + timedelta(hours=hh, minutes=mm), "B", reading_at(base + timedelta(hours=hh), fold), fold))
        todays.append((base + timedelta(hours=2, minutes=45), "E", float("nan"), 1))
    # written in the order they happened (a doubled hour's second half after its first)
    todays.sort(key=lambda e: datetime(e[0].year, e[0].month, e[0].day, e[0].hour, e[0].minute, fold=e[3], tzinfo=VIENNA).timestamp() if not (e[0].month == 3 and e[0].day == 30 and e[0].hour == 2) else e[0].replace(tzinfo=VIENNA).timestamp())
    entries.extend(todays)
    snow = max(0.0, snow + rng.normal(1.5 if day.month in (11, 12, 1, 2, 3) else -2.5, 6))
    if day.month in (6, 7, 8, 9):
        snow = 0.0

log = pd.DataFrame({
    "date": [e[0].strftime("%d.%m.%Y") for e in entries],
    "time": [e[0].strftime("%H:%M") for e in entries],
    "code": [e[1] for e in entries],
    "reading": [e[2] for e in entries],
})
local = pd.to_datetime(log.date + " " + log.time, format="%d.%m.%Y %H:%M")
utc = local.dt.tz_localize("Europe/Vienna", ambiguous="infer", nonexistent="NaT").dt.tz_convert("UTC")
# the same with the folds we wrote down
truth = [pd.Timestamp(datetime(e[0].year, e[0].month, e[0].day, e[0].hour, e[0].minute, fold=e[3], tzinfo=VIENNA)).tz_convert("UTC") for e in entries]
for i, (a, b) in enumerate(zip(utc, truth)):
    if pd.isna(a):
        assert log.date[i] == "30.03.2025" and log.time[i] == "02:30"
    else:
        assert a == b, (i, a, b)
assert utc.isna().sum() == 1
storm = (local >= "2025-10-25 18:00") & (local <= "2025-10-26 08:00")
deice_utc = list(utc[storm & (log.code == "E")])
assert deice_utc == [pd.Timestamp("2025-10-25 21:10", tz="UTC"), pd.Timestamp("2025-10-26 01:45", tz="UTC")], deice_utc
assert ((local.dt.date == datetime(2025, 10, 25).date()) | (local.dt.date == datetime(2025, 10, 26).date())).sum() > 0
assert (log.code[(local.dt.date >= datetime(2025, 10, 24).date()) & (local.dt.date <= datetime(2025, 10, 27).date())] == "E").sum() == 2
# naive readings of the doubled hour put the second de-icing at 00:45 UTC
print("logbook rows", len(log), "E", (log.code == "E").sum())


raw = "\n".join(f"{a}|{b}|{c}|{'' if r != r else (str(int(r)) if c == 'S' else repr(round(float(r), 1)))}" for a, b, c, r in zip(log.date, log.time, log.code, log.reading))
LOGBOOK = '''# Agnes's logbook: every entry of 2025, as she wrote it, in the order she wrote it. Loaded before your code runs.
# logbook: date ("dd.mm.yyyy") and time ("HH:MM") as on the station clock, code (one letter), reading (a number, or
# NaN for entries without one).
import pandas as _pd

_RAW = __RAW__
logbook = _pd.DataFrame([row.split("|") for row in _RAW.split()], columns=["date", "time", "code", "reading"])
logbook["reading"] = _pd.to_numeric(logbook["reading"].replace("", None))
del _RAW
__COMMON__

def _logbook_check(times_utc, impossible, deice_utc):
    """The logbook: every entry's time in UTC, the entries at a time that never existed, and the storm night's de-icings."""
    import pandas as _pd
    problems = []
    local = _pd.to_datetime(logbook.date + " " + logbook.time, format="%d.%m.%Y %H:%M")
    ref = local.dt.tz_localize("Europe/Vienna", ambiguous="infer", nonexistent="NaT").dt.tz_convert("UTC").reset_index(drop=True)
    gap = ref.isna()
    try:
        got = _pd.to_datetime(_pd.Series(list(times_utc)), utc=True).reset_index(drop=True)
    except Exception:
        got = None
    if got is None:
        problems.append("times_utc should hold one time per logbook entry, in UTC (a Series of Timestamps). / times_utc soll eine Zeit pro Eintrag des Buchs enthalten, in UTC (eine Series von Timestamps).")
    else:
        if len(got) == len(ref):
            keep = ~gap
            a, b = got[keep], ref[keep]
        elif len(got) == len(ref) - int(gap.sum()):
            a, b = got, ref[~gap].reset_index(drop=True)
            keep = None
        else:
            a = b = None
            problems.append("times_utc should have one time per logbook entry, in the logbook's order. / times_utc soll eine Zeit pro Eintrag des Buchs haben, in der Reihenfolge des Buchs.")
        if a is not None:
            wrong = (a.values != b.values)
            if wrong.any():
                bad = b[wrong]
                doubled = (bad >= _pd.Timestamp("2025-10-26 00:00", tz="UTC")) & (bad < _pd.Timestamp("2025-10-26 02:00", tz="UTC"))
                if doubled.all():
                    problems.append(f"{int(wrong.sum())} entries in the night of 26 October are off by an hour. That night, the station clock showed some times twice. / {int(wrong.sum())} Einträge in der Nacht zum 26. Oktober liegen eine Stunde daneben. In dieser Nacht hat die Stationsuhr manche Zeiten zweimal gezeigt.")
                else:
                    problems.append(f"{int(wrong.sum())} of the entries' UTC times are off. Agnes wrote the station clock's time. / {int(wrong.sum())} der UTC-Zeiten der Einträge stimmen nicht. Agnes hat die Zeit der Stationsuhr aufgeschrieben.")
    if not _is_num(impossible) or int(impossible) != int(gap.sum()):
        problems.append("impossible is off: how many entries carry a time the station clock never showed? / impossible stimmt nicht: Wie viele Einträge tragen eine Zeit, die die Stationsuhr nie gezeigt hat?")
    try:
        got_e = sorted(t for t in (_utc(v) for v in list(deice_utc)) if t is not None)
    except Exception:
        got_e = None
    want = [_pd.Timestamp("2025-10-25 21:10", tz="UTC"), _pd.Timestamp("2025-10-26 01:45", tz="UTC")]
    if got_e is None or not got_e:
        problems.append("deice_utc should list the times, in UTC, at which Agnes de-iced the anemometer in the storm night. / deice_utc soll die Zeiten auflisten, in UTC, zu denen Agnes in der Sturmnacht das Anemometer enteist hat.")
    elif got_e != want:
        if _pd.Timestamp("2025-10-26 00:45", tz="UTC") in got_e:
            problems.append("deice_utc: one de-icing is an hour early. In which of the night's two 02:45s did Agnes write it? / deice_utc: Eine Enteisung liegt eine Stunde zu früh. In welchem der beiden 02:45 der Nacht hat Agnes sie aufgeschrieben?")
        elif len(got_e) != 2:
            problems.append("deice_utc should hold every de-icing of the night from 25 to 26 October, and nothing else. / deice_utc soll jede Enteisung der Nacht vom 25. auf den 26. Oktober enthalten, und nichts anderes.")
        else:
            problems.append("deice_utc is off: the times, in UTC, of the de-icings in the storm night. / deice_utc stimmt nicht: die Zeiten, in UTC, der Enteisungen in der Sturmnacht.")
    return _verdict(problems)
'''
with open("data/logbook.py", "w") as f:
    f.write(fill(LOGBOOK, RAW='"""\n' + raw + '\n"""', COMMON=COMMON))

# --- The instrument cabinet: the register exported as nested JSON -------------------------------------
register = {
    "station": {"id": "HFN", "name": "Hochfirn", "elevation_m": 3106},
    "exported": "2025-11-14T08:12:00Z",
    "instruments": [
        {"serial": "TH-0912", "kind": "thermometer", "model": {"maker": "Lambrecht", "type": "Pt100"},
         "mount": {"place": "screen", "height_m": 2},
         "history": [{"date": "2021-06-02", "event": "installed"}, {"date": "2024-06-11", "event": "calibrated", "factor": 1.0},
                     {"date": "2025-06-17", "event": "calibrated", "factor": 1.0}]},
        {"serial": "WS-4471", "kind": "anemometer", "model": {"maker": "Theodor Friedrichs", "type": "cup"},
         "mount": {"place": "north mast", "height_m": 10},
         "history": [{"date": "2019-07-02", "event": "installed"}, {"date": "2023-06-14", "event": "calibrated", "factor": 0.987},
                     {"date": "2024-06-20", "event": "calibrated", "factor": 0.981},
                     {"date": "2025-09-03", "event": "removed", "note": "bearing worn"}]},
        {"serial": "WS-3388", "kind": "anemometer", "model": {"maker": "Theodor Friedrichs", "type": "cup"},
         "mount": {"place": "roof", "height_m": 2},
         "history": [{"date": "2021-05-27", "event": "installed"}, {"date": "2024-06-20", "event": "calibrated", "factor": 1.019},
                     {"date": "2025-06-03", "event": "calibrated", "factor": 1.012}]},
        {"serial": "WS-5203", "kind": "anemometer", "model": {"maker": "Theodor Friedrichs", "type": "cup, heated"},
         "mount": {"place": "north mast", "height_m": 10},
         "history": [{"date": "2025-08-21", "event": "calibrated", "factor": 0.962},
                     {"date": "2025-09-03", "event": "installed"},
                     {"date": "2025-11-06", "event": "calibrated", "factor": 0.948}]},
        {"serial": "WS-2950", "kind": "anemometer", "model": {"maker": "Thies", "type": "ultrasonic"},
         "mount": {"place": "north mast", "height_m": 6},
         "history": [{"date": "2022-09-14", "event": "installed"}, {"date": "2025-05-08", "event": "calibrated", "factor": 1.004}]},
        {"serial": "RG-0388", "kind": "rain gauge", "model": {"maker": "Hellmann", "type": "heated"},
         "mount": {"place": "platform", "height_m": 1},
         "history": [{"date": "2018-07-11", "event": "installed"}, {"date": "2025-07-01", "event": "calibrated", "factor": 1.03}]},
        {"serial": "SD-1170", "kind": "snow depth", "model": {"maker": "Sommer", "type": "ultrasonic"},
         "mount": {"place": "platform", "height_m": 3},
         "history": [{"date": "2020-10-05", "event": "installed"}, {"date": "2025-09-29", "event": "calibrated", "factor": 0.995}]},
    ],
}
flat = pd.json_normalize(register["instruments"], record_path="history", meta=["serial", "kind", ["mount", "place"], ["mount", "height_m"]])
n_events = len(flat)
REGISTER = '''# The instrument cabinet: the station's instrument register, exported from its database. Loaded before your code runs.
# register_json: the export as JSON text, exactly as the file holds it.
register_json = __JSON__
__COMMON__

def _register_check(flat, serial, factor):
    """The register: one row per history event, the anemometer that measured the storm, and its factor on the night."""
    import pandas as _pd
    problems = []
    if not isinstance(flat, _pd.DataFrame):
        problems.append("flat should be a DataFrame with one row per event in the instruments' histories. / flat soll ein DataFrame mit einer Zeile pro Ereignis in den Verläufen der Instrumente sein.")
    elif len(flat) == __N_INSTR__:
        problems.append("flat has one row per instrument. Each instrument's history is a list: give every event its own row. / flat hat eine Zeile pro Instrument. Der Verlauf jedes Instruments ist eine Liste: Gebt jedem Ereignis eine eigene Zeile.")
    elif len(flat) != __N_EVENTS__:
        problems.append("flat should have one row per event in the instruments' histories. / flat soll eine Zeile pro Ereignis in den Verläufen der Instrumente haben.")
    elif not any(str(c).endswith("serial") for c in flat.columns):
        problems.append("flat should keep each event's instrument: a column with the serial number. / flat soll das Instrument jedes Ereignisses behalten: eine Spalte mit der Seriennummer.")
    s = str(serial).strip().upper() if isinstance(serial, str) else None
    if s is None:
        problems.append("serial should be a serial number (a string). / serial soll eine Seriennummer sein (ein String).")
    elif s == "WS-4471":
        problems.append("serial: WS-4471 was on the mast for years, but was it there in the storm night? / serial: WS-4471 war jahrelang am Mast, aber war es in der Sturmnacht dort?")
    elif s in ("WS-3388", "WS-2950"):
        problems.append(f"serial: {s} measured the storm too, but it isn't the anemometer the mast computer reads. / serial: {s} hat den Sturm auch gemessen, ist aber nicht das Anemometer, das der Mastrechner ausliest.")
    elif s != "WS-5203":
        problems.append("serial is off: which anemometer measured the storm for the mast computer? / serial stimmt nicht: Welches Anemometer hat den Sturm für den Mastrechner gemessen?")
    if not _is_num(factor):
        problems.append("factor must be a number. / factor muss eine Zahl sein.")
    elif abs(factor - 0.948) < 1e-9:
        problems.append("factor comes from a calibration after the storm. Which calibration was in force on 26 October? / factor stammt von einer Kalibrierung nach dem Sturm. Welche Kalibrierung galt am 26. Oktober?")
    elif abs(factor - 0.962) > 1e-9:
        problems.append("factor is off: the correction factor of that anemometer in the storm night. / factor stimmt nicht: der Korrekturfaktor dieses Anemometers in der Sturmnacht.")
    return _verdict(problems)
'''
reg_text = json.dumps(register, ensure_ascii=False, indent=1)
with open("data/register.py", "w") as f:
    f.write(fill(REGISTER, JSON="'''" + reg_text + "'''", COMMON=COMMON, N_INSTR=len(register["instruments"]), N_EVENTS=n_events))

# --- The archive computer: pages saved from the weather service's website -----------------------------
# Index: the stations around Hochfirn, as a list (not a table), with links and distances. Station pages: a
# small table of station data, then October 2025's daily values with decimal commas and "–" for missing.
stations = [
    # name, file, distance km, elevation m, gust on 26 Oct (None = failed), typical gust level
    ("Talboden", "talboden", 8.2, 1240, 96.1, 40),
    ("Grauspitz", "grauspitz", 12.5, 2871, 171.4, 70),
    ("Kreuzjoch", "kreuzjoch", 21.7, 2410, 152.9, 62),
    ("Wetterkogel", "wetterkogel", 27.4, 2655, None, 66),
    ("Hüttenalm", "huettenalm", 29.1, 1980, 143.8, 52),
    ("Moosbach", "moosbach", 33.6, 1460, 151.2, 45),
    ("Hohe Scharte", "hohe-scharte", 41.3, 3012, 188.2, 75),
    ("Felsenegg", "felsenegg", 52.8, 2230, 119.5, 55),
]
rng = np.random.default_rng(26)


def de(x, nd=1):
    s = f"{x:,.{nd}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


HEAD = '<!DOCTYPE html>\n<html lang="de"><head><meta charset="utf-8"><title>{title} · Alpenwetterdienst</title></head>\n<body>\n<nav><a href="index.html">Stationen</a> | <a href="warnungen.html">Warnungen</a> | <a href="kontakt.html">Kontakt</a></nav>\n'
pages_html = {}
items = []
for name, file, dist, elev, g26, level in stations:
    items.append(f'  <li class="station"><a href="stationen/{file}.html">{name}</a> <span class="km">{de(dist)} km</span> <span class="elev">{de(elev, 0)} m</span></li>')
    rows = []
    for day in range(1, 32):
        tmin = rng.normal(-2 - elev / 1000 * 2.5 + 8, 2.5)
        tmax = tmin + rng.uniform(3, 8)
        gust_v = max(15.0, rng.normal(level, level * 0.25))
        if day in (25, 26, 27):
            gust_v = {25: level * 1.4, 27: level * 1.3}.get(day, 0)
        if day == 26:
            gust_cell = "–" if g26 is None else de(g26)
        else:
            gust_cell = de(gust_v) if rng.random() > 0.03 else "–"
        rain = max(0.0, rng.normal(2, 4))
        rows.append(f"<tr><td>{day}</td><td>{de(tmin)}</td><td>{de(tmax)}</td><td>{gust_cell}</td><td>{de(rain)}</td></tr>")
    pages_html[f"stationen/{file}.html"] = (
        HEAD.format(title=name)
        + f'<h1>Station {name}</h1>\n<table class="meta">\n<tr><th>Höhe</th><td>{de(elev, 0)} m</td></tr>\n<tr><th>Betrieb seit</th><td>{1890 + int(rng.integers(0, 100))}</td></tr>\n</table>\n'
        + '<h2>Tageswerte Oktober 2025</h2>\n<table class="daily">\n<thead><tr><th>Tag</th><th>Tmin (°C)</th><th>Tmax (°C)</th><th>Böe (km/h)</th><th>Niederschlag (mm)</th></tr></thead>\n<tbody>\n'
        + "\n".join(rows)
        + '\n</tbody>\n</table>\n<p class="note">Böe: höchste Windspitze des Tages. – = keine Messung.</p>\n</body></html>\n'
    )
pages_html = {
    "index.html": HEAD.format(title="Stationen")
    + '<h1>Stationen rund um Hochfirn</h1>\n<p>Entfernung in Luftlinie von der Wetterwarte Hochfirn.</p>\n<ul class="stations">\n'
    + "\n".join(items)
    + "\n</ul>\n</body></html>\n",
    **pages_html,
}
near = {s[0]: s[4] for s in stations if s[2] <= 30}
confirming = sum(1 for v in near.values() if v is not None and v >= 140)
assert confirming == 3
WEBSITE = '''# The archive computer: pages saved from the Alpenwetterdienst's website in October 2025. Loaded before your code runs.
# saved_pages: a dict from each page's file name (as its links name it, e.g. "index.html") to its HTML text.
saved_pages = __PAGES__
__COMMON__

_NEAR = __NEAR__


def _website_check(gusts, confirming):
    """The website: the 26 October gust of every station within the committee's distance, and how many confirm."""
    problems = []
    try:
        got = {str(k).strip(): v for k, v in dict(gusts).items()}
    except Exception:
        got = None
    if got is None:
        problems.append("gusts should map each station's name to its gust on 26 October (a dict or a Series). / gusts soll jedem Stationsnamen seine Böe am 26. Oktober zuordnen (ein dict oder eine Series).")
    else:
        extra = set(got) - set(_NEAR)
        missing = set(_NEAR) - set(got)
        if extra and not missing:
            problems.append("gusts has stations that are too far away. / gusts enthält Stationen, die zu weit weg sind.")
        elif missing:
            problems.append("gusts is missing stations that are close enough. / In gusts fehlen Stationen, die nah genug sind.")
        else:
            for k, ref in _NEAR.items():
                v = got[k]
                none = v is None or (isinstance(v, float) and v != v) or (hasattr(v, "__float__") and not isinstance(v, str) and float(v) != float(v))
                if ref is None:
                    if not none:
                        problems.append(f"gusts: {k} has no gust on 26 October (–), so its value should be NaN. / gusts: {k} hat keine Böe am 26. Oktober (–), sein Wert soll also NaN sein.")
                    continue
                try:
                    fv = float(v)
                except Exception:
                    problems.append(f"gusts: the value for {k} should be a number. / gusts: der Wert für {k} soll eine Zahl sein.")
                    continue
                if abs(fv - ref * 10) < 0.01:
                    problems.append(f"gusts: {k} reads {fv:g} km/h. How does this website write decimals? / gusts: {k} hat {fv:g} km/h. Wie schreibt diese Website Dezimalzahlen?")
                elif abs(fv - ref) > 0.01:
                    problems.append(f"gusts: the value for {k} is off: its highest gust on 26 October. / gusts: der Wert für {k} stimmt nicht: seine höchste Böe am 26. Oktober.")
    if not _is_num(confirming) or int(confirming) != __CONFIRMING__:
        problems.append("confirming is off: how many of these stations confirm the storm, by the committee's rule? / confirming stimmt nicht: Wie viele dieser Stationen bestätigen den Sturm, nach der Regel der Kommission?")
    return _verdict(problems)
'''
pages_text = "{\n" + "".join(f"    {k!r}: '''{v}''',\n" for k, v in pages_html.items()) + "}"
with open("data/website.py", "w") as f:
    f.write(fill(WEBSITE, PAGES=pages_text, COMMON=COMMON, NEAR=repr(near), CONFIRMING=confirming))

print("mast: 144 records, peak 214, record 205 at 00:50 UTC; register: WS-5203 0.962;", "website: confirming", confirming)
print("final:", round(205 * 0.962), "0250A", confirming)
