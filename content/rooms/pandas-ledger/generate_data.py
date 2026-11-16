# Generates data/ledger.py for The Inherited Ledger. Not bundled with the site.
# Standard library only. Run from this folder:  python3 generate_data.py
# After changing anything, rerun `npm run hash-answer -- pandas-ledger --write` and
# `npm run walkthrough -- pandas-ledger`, and update the numbers in the manifest's reveals and lock texts.
#
# The museum owns 141 paintings. Jonas pasted three inventory systems one under the other:
#   cards   the founding collection's card catalogue (1903-1989), typed up by volunteers in 1998:
#           no accents but the umlauts (a German typewriter), sometimes two spaces, dates d.m.Y,
#           values "12.500 €" / "8.450,50 €", "k. A." for none, sizes partly as "65 cm"
#   access  the Access database (1990-2015), on a laptop with US settings: dates m/d/Y,
#           values "12500,50" (decimal comma, no thousands separator), empty for none,
#           titles sometimes in capitals, stray spaces at the ends
#   web     the web collection system (2016 on): ISO dates, values "12,500.00", "n/a" for none
# Some paintings were entered again in a later system (re-entries), with that system's spelling.
# The insurer's schedule lists every painting but one: Kessler's second "Hafen bei Nacht" (1924).
import csv
import io
import random
import unicodedata
from datetime import date, timedelta

rng = random.Random(1903)
FOUNDED = date(1903, 10, 14)

# artist, first and last year painted
ARTISTS = [
    ("Anton Kessler", 1905, 1935), ("Ottilie Brückner", 1900, 1930), ("Émile Laurent", 1880, 1912),
    ("Paul Rösler", 1910, 1950), ("Hélène Duval", 1985, 2010), ("Marta Engel", 2008, 2022),
    ("Zoë Hartmann", 1960, 1995), ("Jiří Novák", 1950, 1980), ("Greta Lindholm", 1890, 1925),
    ("Heinrich Vogt", 1870, 1905), ("Clara Meinhardt", 1925, 1960), ("Jakob Sander", 1930, 1970),
    ("Ilse Wagner", 1955, 1990), ("Tomás Ferreira", 1990, 2015), ("Nora Albrecht", 2000, 2020),
    ("Kenji Mori", 1995, 2018), ("Friedrich Hamm", 1880, 1915),
]
TITLES = [
    "Mädchen am Fenster", "Bäume im Schnee", "Sonntag an der Weser", "Der Kanal im Herbst", "Blaue Stunde",
    "Bildnis einer Dame", "Fischmarkt", "Mühle im Moor", "Kornfeld bei Worpswede", "Die Brücke",
    "Leuchtturm", "Selbstbildnis", "Gewitter über der Heide", "Abend am Deich", "Rote Dächer",
    "Die Schwestern", "Hinterhof", "Garten im Juli", "Strand bei Ebbe", "Bahnhof bei Regen",
    "Komposition in Gelb", "Zwei Boote", "Wintermorgen", "Das Atelier", "Café Central",
    "Nach dem Regen", "Pappeln am Fluss", "Die Lesende", "Feierabend", "Marktplatz", "Stillleben mit Krug",
    "Am Hafenbecken", "Dünenlandschaft", "Kirschblüte", "Die Fähre", "Nebel über dem Moor", "Holzfäller",
    "Junge mit Drachen", "Sommerwiese", "Ohne Titel (Blau)", "Gelbe Vase", "Die Tänzerin", "Abendrot",
    "Schleuse", "Waldweg", "Fensterblick", "Badende", "Der Brief", "Werft", "Gewächshaus", "Nachtzug",
    "Spiegelung", "Querschnitt", "Kartenspieler", "Alte Eiche", "Heuernte", "Möwen", "Der Turm",
    "Regatta", "Raster I", "Raster II", "Lichtung", "Hafeneinfahrt", "Ziegelei", "Uferweg",
]
NOTES = ["restauriert 1977", "Rahmen beschädigt", "Leihgabe an Bremen 2009", "Firnis vergilbt",
         "im Depot", "Rückseite beschriftet", "Schenkung", "Provenienz geprüft", "neu gerahmt",
         "Riss unten links", "ausgestellt 2012", "Glas fehlt"]


def rand_date(lo, hi):
    return lo + timedelta(days=rng.randrange((hi - lo).days + 1))


def value_for(year):
    base = rng.choice([1800, 2500, 3200, 4800, 6500, 9000, 14000, 22000, 38000])
    v = base * rng.uniform(0.7, 1.4)
    return round(v) if rng.random() < 0.7 else round(v, 2) + rng.choice([0.5, 0.25, 0.8])


# --- the 141 paintings: dict(artist, title, year, acquired, width, height, value, home)
paintings = []
used = set()


def add(artist, title, year, acquired, home, value=None):
    assert (artist, title, year) not in used
    used.add((artist, title, year))
    w = rng.choice([30, 40, 46, 50, 55, 60, 65, 73, 80, 92, 100, 120, 150])
    h = rng.choice([24, 33, 38, 46, 50, 54, 60, 65, 73, 81, 100, 130])
    p = dict(artist=artist, title=title, year=year, acquired=acquired, width=float(w), height=float(h),
             value=value if value is not None else value_for(year), home=home)
    paintings.append(p)
    return p


# twins: same artist and title, painted in different years, both owned by the museum
harbour_1921 = add("Anton Kessler", "Hafen bei Nacht", 1921, date(1931, 6, 12), "cards", 18500)
harbour_1924 = add("Anton Kessler", "Hafen bei Nacht", 1924, date(1952, 3, 27), "cards", 21000)
add("Ottilie Brückner", "Stillleben mit Zitronen", 1911, date(1920, 5, 4), "cards", 7400)
add("Ottilie Brückner", "Stillleben mit Zitronen", 1913, date(1958, 9, 30), "cards", 6900)
duval_1998 = add("Hélène Duval", "Seerosen", 1998, date(2004, 2, 17), "access", 12800)
duval_2003 = add("Hélène Duval", "Seerosen", 2003, date(2018, 11, 5), "web", 15400)
engel_2017 = add("Marta Engel", "Ohne Titel", 2017, date(2019, 4, 8), "web", 4200)
engel_2019 = add("Marta Engel", "Ohne Titel", 2019, date(2021, 9, 23), "web", 5600)
# the founder's gifts in November and December 1903 (day <= 12, so a month-first reading moves them before the founding)
founders = [
    add("Heinrich Vogt", "Mühle im Moor", 1888, date(1903, 11, 3), "cards"),
    add("Friedrich Hamm", "Selbstbildnis", 1899, date(1903, 11, 7), "cards"),
    add("Greta Lindholm", "Bildnis einer Dame", 1901, date(1903, 12, 5), "cards"),
    add("Émile Laurent", "Le Port", 1894, date(1903, 12, 1), "cards"),
]
add("Lotte Behrens", "Kirschgarten", 1931, date(1960, 5, 18), "cards")

ERA = {"cards": (date(1904, 1, 10), date(1989, 12, 20)), "access": (date(1990, 1, 8), date(2015, 12, 18)),
       "web": (date(2016, 1, 12), date(2025, 10, 30))}
COUNTS = {"cards": 61, "access": 45, "web": 35}
titles = TITLES[:]
rng.shuffle(titles)
ti = 0
for home, n in COUNTS.items():
    lo, hi = ERA[home]
    while sum(p["home"] == home for p in paintings) < n:
        acquired = rand_date(lo, hi)
        artist, y0, y1 = rng.choice([a for a in ARTISTS if a[1] <= acquired.year])
        year = rng.randint(y0, min(y1, acquired.year))
        title = titles[ti % len(titles)]
        ti += 1
        if any(p["artist"] == artist and p["title"] == title for p in paintings):
            continue
        add(artist, title, year, acquired, home)
assert len(paintings) == 141

# missing valuations in the card catalogue: one per artist with at least three cards, and Lotte Behrens's
# only painting, which has no other valued card to take a median from
cards_p = [p for p in paintings if p["home"] == "cards"]
lone = next(p for p in cards_p if p["artist"] == "Lotte Behrens")
lone["no_value_cards"] = True
by_artist = {}
for p in cards_p:
    by_artist.setdefault(p["artist"], []).append(p)
for artist, ps in sorted(by_artist.items()):
    if len(ps) >= 3:
        rng.choice([p for p in ps if p is not harbour_1924])["no_value_cards"] = True

# --- re-entries: (painting, system it was entered again in)
pool = [p for p in cards_p if p is not harbour_1924 and p["artist"] != "Lotte Behrens"]
rng.shuffle(pool)
accented = [p for p in pool if p["artist"] in ("Émile Laurent", "Jiří Novák", "Zoë Hartmann")]
plain = [p for p in pool if p not in accented]
reentries = [(harbour_1921, "access"), (founders[1], "access"), (founders[2], "access")]
reentries += [(p, "access") for p in accented[:3]]
reentries += [(p, "access") for p in plain if p not in founders][:6]
reentries += [(p, "web") for p in plain[-2:]]
access_p = [p for p in paintings if p["home"] == "access" and p is not duval_1998]
reentries += [(p, "web") for p in access_p[:4]]
assert len({id(p) for p, _ in reentries}) == len(reentries)


def strip_accents(s):
    keep = {"ä", "ö", "ü", "Ä", "Ö", "Ü"}
    return "".join(c if c in keep else unicodedata.normalize("NFKD", c).encode("ascii", "ignore").decode() for c in s)


def de_number(v):
    whole, cents = divmod(round(v * 100), 100)
    s = f"{whole:,}".replace(",", ".")
    return f"{s},{cents:02d} €" if cents else f"{s} €"


rows = []


def row(p, system, kind=None):
    """One register row for painting p as `system` spelled it; its place in the system comes later."""
    key = p["acquired"] if p["home"] == system else rand_date(*ERA[system])
    artist, title = p["artist"], p["title"]
    acquired, value, note = p["acquired"], p["value"], ""
    height = p["height"]
    if system == "cards":
        artist, title = strip_accents(artist), strip_accents(title)
        if kind == "spaces" or (kind is None and rng.random() < 0.15 and " " in title):
            i = [j for j, c in enumerate(title) if c == " "]
            j = rng.choice(i)
            title = title[:j] + " " + title[j:]
        acq = f"{acquired.day}.{acquired.month}.{acquired.year}"
        val = "k. A." if p.get("no_value_cards") else de_number(value)
        h = f"{height:g} cm" if rng.random() < 0.2 else f"{height:g}"
    elif system == "access":
        if kind == "case":
            title = title.upper()
        elif kind == "ends":
            artist = artist + " "
            title = " " + title if rng.random() < 0.5 else title + "  "
        elif kind is None:
            if rng.random() < 0.3:
                title = title.upper()
            if rng.random() < 0.3:
                artist = artist + " "
        acq = f"{acquired.month}/{acquired.day}/{acquired.year}"
        if p.get("no_value_access"):
            val = ""
        else:
            whole, cents = divmod(round(value * 100), 100)
            val = f"{whole},{cents:02d}" if cents else f"{whole}"
        h = f"{height:g}"
    else:
        acq = acquired.isoformat()
        val = "n/a" if p.get("no_value_web") else f"{value:,.2f}"
        h = f"{height:g}"
    if rng.random() < 0.35:
        note = rng.choice(NOTES)
    rows.append(dict(system=system, _key=key, artist=artist, title=title, year=p["year"], acquired=acq,
                     width_cm=f"{p['width']:g}", height_cm=h, value=val, note=note, _p=p))


for p in paintings:
    if p["home"] == "cards":
        row(p, "cards")
kinds = ["case", "ends", "case", "ends", "case", "ends", "case", "ends", None, "ends", "case", None, None, None, None]
for (p, system), kind in zip([r for r in reentries if r[1] == "access"], kinds):
    row(p, "access", kind)
for p in paintings:
    if p["home"] == "access":
        row(p, "access")
for p, system in reentries:
    if system == "web":
        row(p, "web")
for p in paintings:
    if p["home"] == "web":
        row(p, "web")

# blank cards: typed up from torn or empty cards; not paintings
blanks = []
for _ in range(9):
    blanks.append(dict(system="cards", _key=rand_date(*ERA["cards"]), artist="", title="", year="", acquired="",
                       width_cm="", height_cm="", value="", note=rng.choice(["Karte leer", "unleserlich", "", "Karte zerrissen", ""]), _p=None))
rows += blanks

# missing valuations elsewhere
access_rows = [r for r in rows if r["system"] == "access"]
for r in rng.sample(access_rows, 5):
    r["value"] = ""
web_rows = [r for r in rows if r["system"] == "web" and r["_p"] not in (engel_2017, engel_2019, duval_2003)]
for r in rng.sample(web_rows, 3):
    r["value"] = "n/a"

# acquisition dates: typos (the year painted typed into the date), unreadable ones and two forgotten ones
painting_rows = [r for r in rows if r["_p"] is not None]
founder_ids = {id(p) for p in founders}
safe = [r for r in painting_rows if id(r["_p"]) not in founder_ids and r["_p"] not in (harbour_1921, harbour_1924)]
rng.shuffle(safe)
typos = {"cards": 3, "access": 2, "web": 1}
for system, n in typos.items():
    for r in [r for r in safe if r["system"] == system][:n]:
        y = r["year"] if r["year"] < 1903 else rng.randint(1880, 1902)
        d = date(y, rng.randint(1, 12), rng.randint(1, 28))
        r["acquired"] = {"cards": f"{d.day}.{d.month}.{d.year}", "access": f"{d.month}/{d.day}/{d.year}", "web": d.isoformat()}[system]
        safe.remove(r)
for r, text in zip([r for r in safe if r["system"] == "cards"][:3], ["um 1920", "Schenkung 1931", "1946?"]):
    r["acquired"] = text
    safe.remove(r)
for r, text in zip([r for r in safe if r["system"] == "access"][:2], ["unbekannt", "00/00/1988"]):
    r["acquired"] = text
    safe.remove(r)
for r in [r for r in safe if r["system"] == "cards"][:2]:
    r["acquired"] = ""
    safe.remove(r)

# impossible sizes
r1, r2, r3, r4 = [r for r in safe if r["system"] == "cards"][:2] + [r for r in safe if r["system"] in ("access", "web")][:2]
r1["width_cm"] = "-" + r1["width_cm"]
r2["height_cm"] = "-72"
r3["width_cm"] = "-" + r3["width_cm"]
r4["width_cm"] = "0"

# each system in the order its rows were entered, numbered its own way
ordered = []
for system, inv in [("cards", lambda k: f"K {k}"), ("access", lambda k: f"A-{k + 450:04d}"),
                    ("web", lambda k: f"W-{k:04d}")]:
    rs = sorted([r for r in rows if r["system"] == system], key=lambda r: r["_key"])
    for k, r in enumerate(rs, 1):
        r["inv_no"] = inv(k)
    ordered += rs
rows = ordered

COLS = ["system", "inv_no", "artist", "title", "year", "acquired", "width_cm", "height_cm", "value", "note"]


def to_csv(rs, cols):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=cols, extrasaction="ignore", lineterminator="\n")
    w.writeheader()
    for r in rs:
        w.writerow(r)
    return buf.getvalue()


register_csv = to_csv(rows, COLS)

# the insurer's schedule: every painting but Kessler's 1924 harbour, spelled properly, in its own order
sched = []
for p in paintings:
    if p is harbour_1924:
        continue
    s = p["value"] if not p.get("no_value_cards") else 5000
    sched.append(dict(artist=p["artist"], title=p["title"], year=p["year"], sum_insured=int(round(s, -2))))
sched.sort(key=lambda r: (r["artist"].split()[-1], r["year"], r["title"]))
schedule_csv = to_csv(sched, ["artist", "title", "year", "sum_insured"])

# Graders for the depot racks and the director's safe. They work the reference out from the files
# themselves, so no answer is written down in the data file.
GRADERS = r'''

def _ledger_norm(s):
    return (s.astype("str").str.normalize("NFKD").str.encode("ascii", "ignore").str.decode("ascii")
            .str.replace(r"\s+", " ", regex=True).str.strip().str.casefold())


def _ledger_keys(df):
    """The (artist, title, year) of each row of df, spelled the same way whatever system wrote it."""
    import pandas as pd
    if not isinstance(df, pd.DataFrame) or not {"artist", "title", "year"} <= set(df.columns):
        return None
    years = pd.to_numeric(df["year"], errors="coerce").fillna(-1).astype(int)
    return list(zip(_ledger_norm(df["artist"]), _ledger_norm(df["title"]), years))


def _ledger_reference():
    """The paintings the museum owns, and those the schedule misses."""
    import pandas as pd
    register = pd.read_csv("register.csv")
    schedule = pd.read_csv("schedule.csv")
    owned = set(_ledger_keys(register.dropna(subset=["title"])))
    return owned, owned - set(_ledger_keys(schedule))


def _ledger_paintings_ok(paintings):
    keys = _ledger_keys(paintings)
    if keys is None:
        print("`paintings` should be a table (DataFrame) with the columns `artist`, `title` and `year`.")
        print("`paintings` sollte eine Tabelle (DataFrame) mit den Spalten `artist`, `title` und `year` sein.")
        return False
    owned, _ = _ledger_reference()
    if len(keys) != len(owned) or set(keys) != owned:
        print("`paintings` doesn't have exactly one row per painting yet.")
        print("`paintings` hat noch nicht genau eine Zeile pro Gemälde.")
        return False
    return True


def _twins_check(paintings, n_paintings):
    if not _ledger_paintings_ok(paintings):
        return "not yet"
    if n_paintings is None or int(n_paintings) != len(paintings):
        print("`n_paintings` should be the number of rows of `paintings`.")
        print("`n_paintings` sollte die Zahl der Zeilen von `paintings` sein.")
        return "not yet"
    return "ok"


def _inspector_check(paintings, uninsured):
    import pandas as pd
    if not _ledger_paintings_ok(paintings):
        return "not yet"
    if isinstance(uninsured, pd.Series):
        uninsured = uninsured.to_frame().T
    if not isinstance(uninsured, pd.DataFrame):
        print("`uninsured` should be the rows (a DataFrame) of the paintings the schedule doesn't list.")
        print("`uninsured` sollte die Zeilen (ein DataFrame) der Gemälde sein, die die Liste nicht enthält.")
        return "not yet"
    _, missing = _ledger_reference()
    found = []
    for _, row in uninsured.iterrows():
        texts = set(_ledger_norm(pd.Series([v for v in row if isinstance(v, str)], dtype="str")))
        numbers = {int(v) for v in pd.to_numeric(pd.Series(list(row), dtype="object"), errors="coerce").dropna()}
        found.append(next((k for k in missing if k[0] in texts and k[1] in texts and k[2] in numbers), None))
    if len(found) != len(missing) or set(found) != missing:
        print("`uninsured` doesn't hold exactly the paintings the schedule is missing, with their artist, title and year.")
        print("`uninsured` enthält noch nicht genau die Gemälde, die der Liste fehlen, mit Künstler, Titel und Jahr.")
        return "not yet"
    return "approved"
'''

with open("data/ledger.py", "w", encoding="utf-8") as f:
    f.write("# Museum Wendeburg, Monday morning. Writes the inventory files, so your code can read them\n")
    f.write("# with pd.read_csv(...). Loaded before your code runs.\n\n")
    f.write('with open("register.csv", "w", encoding="utf-8") as _f:\n    _f.write("""\\\n')
    f.write(register_csv)
    f.write('""")\n\n')
    f.write('with open("schedule.csv", "w", encoding="utf-8") as _f:\n    _f.write("""\\\n')
    f.write(schedule_csv)
    f.write('""")\n')
    f.write(GRADERS)

print(len(rows), "register rows,", len(sched), "schedule rows,", len(paintings), "paintings")
