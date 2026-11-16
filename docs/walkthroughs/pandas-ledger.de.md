# Das geerbte Inventar: Lösungsweg

<!-- Erzeugt mit `npm run walkthrough` aus dem Raum-Manifest und seinen Referenzlösungen. Nicht von Hand bearbeiten. -->

## Geschichte

> Montag, 7:15 Uhr, Städtisches Museum Wendeburg. Um 9:00 Uhr kommt Herr Haverkamp, der Prüfer der Nordstern Kunstversicherung, zur jährlichen Zählung. Seine Liste führt 140 Gemälde. Dr. Sommerfeld, die Direktorin, ist sicher, dass das Museum eins mehr besitzt, und ein unversichertes Gemälde ist genau das, was ein Prüfer nie als Erster finden sollte.
>
> Übers Wochenende hat Jonas, der Praktikant, die drei alten Inventarsysteme des Museums zu einem Register zusammengeführt: den Zettelkatalog der Gründungssammlung, 1998 von Ehrenamtlichen abgetippt; die Access-Datenbank, die das Museum von 1990 bis 2015 benutzt hat; und das Web-Sammlungssystem, das es seit 2016 benutzt. Er hat sie einfach untereinander kopiert, genau so, wie sie waren, und ist stolz nach Hause gegangen.
>
> Nehmt euch das Register vor, bevor der Prüfer kommt. Dieser Raum lädt Python mit pandas: Das erste Rätsel, das ihr öffnet, braucht einen Moment.

## Überblick

| # | Station | Übt | Braucht |
|---|---|---|---|
| 1 | Jonas' Laptop | Ein erster Blick auf eine neue Tabelle: `info()` und Datentypen, eine Zahlenspalte, die zu Text wurde, fehlende Werte pro Spalte und pro Zeile, unmögliche Werte, und warum `dropna()` auf alles den Großteil der Daten wegwirft. | von Anfang an offen |
| 2 | Der alte Access-Rechner | Zahlen, die als Text gespeichert sind: Währungszeichen, deutsche und englische Tausender- und Dezimaltrennzeichen in einer Spalte, Wörter für „kein Wert“, `pd.to_numeric(errors="coerce")` und eine Bereinigungsregel pro Quelle mit `.loc` und einer Maske. | von Anfang an offen |
| 3 | Die Eingangsbücher | Gemischte Datumsformate: `pd.to_datetime` mit einem ausdrücklichen `format=` pro Quelle, statt pandas raten zu lassen (Tag und Monat tauschen ohne Fehlermeldung), `errors="coerce"`, unlesbare Daten von fehlenden unterscheiden, und unmögliche Werte durch den Vergleich mit einem bekannten Datum finden. | 🔎 Die Bronzetafel, 🔎 Das IT-Memo |
| 4 | Die Depotregale | Duplikate, die nicht exakt gleich sind: ein sauberer Schlüssel mit `.str.strip()`, `.str.casefold()`, mehrfachen Leerzeichen per regulärem Ausdruck und Akzenten per `.str.normalize("NFKD")`; `duplicated(keep=False)`, um hinzuschauen, bevor `drop_duplicates(subset=…)` löscht; und den Schlüssel so wählen, dass echte Doppelgänger erhalten bleiben. | 1. Jonas' Laptop (sein Ergebnis), 🔎 Die Regel der Registrarin |
| 5 | Der Zettelkatalog | Fehlende Werte: löschen oder füllen? Nur die Zeilen löschen, die keine Daten sind (`dropna(subset=…)`), eine Lücke mit dem Median ihrer Gruppe füllen (`groupby(…).transform("median")`), ein Ersatzwert für Gruppen, aus denen sich nichts füllen lässt, und wie `sum()` NaN stillschweigend überspringt. | 2. Der alte Access-Rechner (sein Ergebnis), 1. Jonas' Laptop (sein Ergebnis), 🔎 Der Ordner der Versicherung |
| 6 | Der Laptop der Versicherung | Joins, die Zeilen vervielfachen: was `merge` mit einem Schlüssel macht, der nicht eindeutig ist, `validate="one_to_one"`, damit es laut scheitert, den vollständigen Schlüssel wählen, `how="left"` und `indicator=True`, um zu sehen, welche Zeilen einen Partner gefunden haben. | 🔒 1. Jonas' Laptop, 🔎 Die Regel der Registrarin |
| 7 | Der Safe der Direktorin (Abschluss-Schloss) | Alles zusammen: ein sauberer Schlüssel für zwei Quellen, die Namen verschieden schreiben, Duplikate vor einem Join entfernen, und ein Anti-Join mit `merge(how="left", validate="one_to_one", indicator=True)`, um zu finden, was eine Tabelle hat und der anderen fehlt. | 4. Die Depotregale (sein Ergebnis), 6. Der Laptop der Versicherung (sein Ergebnis), 🔒 5. Der Zettelkatalog, 🔎 Die Regel der Registrarin |

## Stationen

### 1. Jonas' Laptop

**Übt:** Ein erster Blick auf eine neue Tabelle: `info()` und Datentypen, eine Zahlenspalte, die zu Text wurde, fehlende Werte pro Spalte und pro Zeile, unmögliche Werte, und warum `dropna()` auf alles den Großteil der Daten wegwirft.  
**Braucht:** von Anfang an offen  
**Daten:** [ledger.py](../../content/rooms/pandas-ledger/data/ledger.py)

**Aufgabe:**

> Jonas' Laptop steht noch offen auf seinem Schreibtisch, mit dem Register, das er gebaut hat: `register.csv`, eine Zeile pro Eintrag aus einem der drei Systeme, und eine Spalte `system`, die sagt, aus welchem (`cards`, `access` oder `web`). Bevor irgendwer etwas bereinigt: Was hat pandas daraus gemacht?
>
> 1. Speichert die Spalten, die Zahlen enthalten sollten (Jahre, Maße, Geld), die pandas aber als Text gelesen hat, als Liste `text_cols`.
> 2. Speichert die Zahl der Zeilen, die gar keine Gemälde sind, ohne Künstler und ohne Titel, als `blank_rows`.
> 3. Speichert die Zahl der Zeilen mit einer Breite oder Höhe, die kein Gemälde haben kann, als `bad_sizes`.
> 4. Eine verlockende Abkürzung ist, jede Zeile mit einer Lücke wegzuwerfen. Speichert, wie viele Zeilen `register.dropna()` übrig ließe, als `survivors`.

<details><summary>Startcode</summary>

```python
import pandas as pd

register = pd.read_csv("register.csv")
print(register.head())

text_cols = []      # Spalten, die Zahlen enthalten sollten, aber als Text gelesen wurden
blank_rows = None   # Zeilen ohne Künstler und ohne Titel
bad_sizes = None    # Zeilen mit einer Breite oder Höhe, die kein Gemälde haben kann
survivors = None    # Zeilen, die register.dropna() übrig ließe
```

</details>

**Musterlösung:**

```python
import pandas as pd

register = pd.read_csv("register.csv")
register.info()

# value and height_cm hold text: "18.500 €", "60 cm"
text_cols = ["height_cm", "value"]

blank_rows = register[["artist", "title"]].isna().all(axis=1).sum()

height = pd.to_numeric(register["height_cm"], errors="coerce")
bad_sizes = ((register["width_cm"] <= 0) | (height <= 0)).sum()

survivors = len(register.dropna())
print(text_cols, blank_rows, bad_sizes, survivors)
```

**Geprüftes Ergebnis** (`[sorted(text_cols), int(blank_rows), int(bad_sizes), int(survivors)]`):

```json
[["height_cm", "value"], 9, 4, 56]
```

**Zeigt nach dem Lösen:**

> Das Register hat 168 Zeilen. `value` und `height_cm` sind Text, also kann noch nichts sie addieren. **9** Zeilen sind leere Karten, abgetippt von leeren oder zerrissenen Karteikarten, und **4** Zeilen haben eine Breite oder Höhe von null oder weniger. `dropna()` ließe nur **56** Zeilen übrig: Die meisten Lücken stecken in `note`, und die braucht niemand zum Zählen. Ob eine Lücke zählt, hängt an der Spalte, nicht an der Zeile.

**Hinweise:**

1. `register.info()` zeigt den Datentyp jeder Spalte und wie viele Werte sie wirklich hat. Eine Zahlenspalte mit einem einzigen `"60 cm"` darin wird als Text gelesen.
2. `register[["artist", "title"]].isna().all(axis=1)` ist True, wo beides fehlt. `pd.to_numeric(register["height_cm"], errors="coerce")` macht aus allem, was geht, Zahlen und aus dem Rest NaN; ein Maß von null oder weniger kann nicht stimmen.
3. `text_cols = ["height_cm", "value"]`, `blank_rows = register[["artist", "title"]].isna().all(axis=1).sum()`, `h = pd.to_numeric(register["height_cm"], errors="coerce")`, `bad_sizes = ((register["width_cm"] <= 0) \| (h <= 0)).sum()` und `survivors = len(register.dropna())`.

### 2. Der alte Access-Rechner

**Übt:** Zahlen, die als Text gespeichert sind: Währungszeichen, deutsche und englische Tausender- und Dezimaltrennzeichen in einer Spalte, Wörter für „kein Wert“, `pd.to_numeric(errors="coerce")` und eine Bereinigungsregel pro Quelle mit `.loc` und einer Maske.  
**Braucht:** von Anfang an offen  
**Daten:** [ledger.py](../../content/rooms/pandas-ledger/data/ledger.py)

**Aufgabe:**

> Auf dem beigen Rechner im Archiv läuft noch die Access-Datenbank, und die Schätzwerte des Museums sind jahrelang durch sie gegangen. Im Register ist `value` Text, und jedes System hat Geld auf seine eigene Art geschrieben. Was ist der Teil der Sammlung in jedem System wert?
>
> Macht aus `value` Zahlen in Euro, als neue Spalte `register["value_eur"]`, mit NaN, wo es keinen Schätzwert gibt. Speichert die Summe pro System als `by_system` (eine Series mit `system` als Index) und die Zahl der Zeilen ohne Schätzwert als `n_unvalued`.

<details><summary>Startcode</summary>

```python
import pandas as pd

register = pd.read_csv("register.csv")
for system in ["cards", "access", "web"]:
    print(system, register.loc[register["system"] == system, "value"].unique()[:8])

# register["value_eur"] = ...   (Euro als Zahlen, NaN, wo es keinen Schätzwert gibt)

by_system = None    # Summe der Schätzwerte pro System
n_unvalued = None   # Zeilen ohne Schätzwert
```

</details>

**Musterlösung:**

```python
import pandas as pd

register = pd.read_csv("register.csv")
for system in ["cards", "access", "web"]:
    print(system, register.loc[register["system"] == system, "value"].unique()[:8])

value = register["value"]
cards = register["system"] == "cards"     # "8.450,50 €", "k. A."
access = register["system"] == "access"   # "8450,50", empty
web = register["system"] == "web"         # "8,450.50", "n/a"

register["value_eur"] = float("nan")
register.loc[cards, "value_eur"] = pd.to_numeric(
    value[cards].str.replace(" €", "").str.replace(".", "").str.replace(",", "."), errors="coerce")
register.loc[access, "value_eur"] = pd.to_numeric(value[access].str.replace(",", "."), errors="coerce")
register.loc[web, "value_eur"] = pd.to_numeric(value[web].str.replace(",", ""), errors="coerce")

by_system = register.groupby("system")["value_eur"].sum()
n_unvalued = register["value_eur"].isna().sum()
print(by_system.round(2))
print(n_unvalued)
```

**Geprüftes Ergebnis** (`[round(float(by_system[s])) for s in ["access", "cards", "web"]] + [int(n_unvalued)]`):

```json
[479174, 768210, 422732, 26]
```

**Zeigt nach dem Lösen:**

> Die Zeilen des Zettelkatalogs ergeben **768.210 €**, die der Access-Datenbank 479.174 € und die des Websystems 422.732 €. **26** Zeilen haben keinen Schätzwert. `8.450,50 €` und `8,450.50` sind derselbe Betrag; mit der falschen Regel gelesen, wird einer davon stillschweigend zu 8,45 €.

**Hinweise:**

1. Gebt ein paar Werte aus jedem System aus. Schaut, was die Tausender trennt, was die Cent trennt und was für „kein Schätzwert“ steht. Eine Regel für alle drei Systeme macht mindestens eins davon falsch, ganz ohne Fehlermeldung.
2. Bereinigt jedes System mit seiner eigenen Regel: `cards = register["system"] == "cards"`, dann `register.loc[cards, "value_eur"] = pd.to_numeric(…, errors="coerce")`. `errors="coerce"` macht aus `k. A.`, leeren Zellen und `n/a` NaN.
3. Karten: `.str.replace(" €", "").str.replace(".", "").str.replace(",", ".")`. Access: `.str.replace(",", ".")`. Web: `.str.replace(",", "")`. Dann `by_system = register.groupby("system")["value_eur"].sum()` und `n_unvalued = register["value_eur"].isna().sum()`.

### 3. Die Eingangsbücher

**Übt:** Gemischte Datumsformate: `pd.to_datetime` mit einem ausdrücklichen `format=` pro Quelle, statt pandas raten zu lassen (Tag und Monat tauschen ohne Fehlermeldung), `errors="coerce"`, unlesbare Daten von fehlenden unterscheiden, und unmögliche Werte durch den Vergleich mit einem bekannten Datum finden.  
**Braucht:** 🔎 Die Bronzetafel, 🔎 Das IT-Memo  
**Daten:** [ledger.py](../../content/rooms/pandas-ledger/data/ledger.py)

**Aufgabe:**

> Jedes Gemälde, das ins Museum kam, wurde in die Eingangsbücher auf diesem Pult eingetragen, und jedes System hat das Erwerbsdatum auf seine eigene Art übernommen. Manche Daten im Register können nicht stimmen. Wie viele?
>
> 1. Macht aus `acquired` echte Daten, als neue Spalte `register["acquired_on"]`. Ein Datum, das sich nicht lesen lässt, wird NaT.
> 2. Speichert die Zahl der Zeilen, in denen ein Datum steht, das sich nicht lesen lässt, als `n_unreadable`.
> 3. Speichert die Zahl der Zeilen, deren Datum behauptet, das Museum habe das Gemälde erworben, bevor es das Museum gab, als `n_before`.

<details><summary>Startcode</summary>

```python
import pandas as pd

register = pd.read_csv("register.csv")
print(register.groupby("system")["acquired"].head(3))

# register["acquired_on"] = ...   (echte Daten, NaT, wo sich ein Datum nicht lesen lässt)

n_unreadable = None   # Zeilen mit einem Datum, das sich nicht lesen lässt
n_before = None       # Zeilen mit einem Datum vor der Gründung des Museums
```

</details>

**Musterlösung:**

```python
import pandas as pd

register = pd.read_csv("register.csv")

# each system wrote dates its own way; the Access laptop had US settings (month first)
formats = {"cards": "%d.%m.%Y", "access": "%m/%d/%Y", "web": "%Y-%m-%d"}
register["acquired_on"] = pd.NaT
for system, fmt in formats.items():
    rows = register["system"] == system
    register.loc[rows, "acquired_on"] = pd.to_datetime(register.loc[rows, "acquired"], format=fmt, errors="coerce")

unreadable = register["acquired_on"].isna() & register["acquired"].notna()
print(register.loc[unreadable, ["system", "acquired"]])
n_unreadable = unreadable.sum()

founded = pd.Timestamp("1903-10-14")   # the plaque in the hall
before = register["acquired_on"] < founded
print(register.loc[before, ["system", "artist", "title", "year", "acquired"]])
n_before = before.sum()
print(n_unreadable, n_before)
```

**Geprüftes Ergebnis** (`[int(n_unreadable), int(n_before)]`):

```json
[5, 6]
```

**Zeigt nach dem Lösen:**

> **5** Daten lassen sich gar nicht lesen (`um 1920`, `Schenkung 1931`, `unbekannt` …): Sie bleiben NaT und kommen auf die Liste der Registrarin. **6** Zeilen behaupten, das Museum habe ein Gemälde gekauft, bevor es das Museum gab; meist hat jemand ein Jahr aus der Geschichte des Bildes ins falsche Feld getippt. Diese Daten sind falsch, die Gemälde aber echt: Leert das Datum, werft nicht das Gemälde weg.
>
> Ohne Format gelesen hätte pandas geraten: Die Schenkungen des Gründers vom November 1903 werden zu März, und die Zahl verschiebt sich ohne eine einzige Fehlermeldung.

**Hinweise:**

1. Das Gründungsdatum steht auf der Bronzetafel in der Eingangshalle, und die IT hat ein Memo beim alten Rechner im Archiv hinterlassen. `pd.to_datetime(…, format=…, errors="coerce")` liest ein Format und macht aus allem anderen NaT.
2. Lest jedes System mit seinem eigenen Format: `rows = register["system"] == "cards"`, dann `register.loc[rows, "acquired_on"] = pd.to_datetime(register.loc[rows, "acquired"], format="%d.%m.%Y", errors="coerce")`. Ein Datum, das NaT ist, obwohl `acquired` nicht leer ist, ließ sich nicht lesen: `register["acquired_on"].isna() & register["acquired"].notna()`.
3. Beginnt mit `register["acquired_on"] = pd.NaT` und füllt die Spalte pro System: Karten `"%d.%m.%Y"`, Access `"%m/%d/%Y"`, Web `"%Y-%m-%d"`. Dann `n_before = (register["acquired_on"] < pd.Timestamp("1903-10-14")).sum()`.

### 4. Die Depotregale

**Übt:** Duplikate, die nicht exakt gleich sind: ein sauberer Schlüssel mit `.str.strip()`, `.str.casefold()`, mehrfachen Leerzeichen per regulärem Ausdruck und Akzenten per `.str.normalize("NFKD")`; `duplicated(keep=False)`, um hinzuschauen, bevor `drop_duplicates(subset=…)` löscht; und den Schlüssel so wählen, dass echte Doppelgänger erhalten bleiben.  
**Braucht:** 1. Jonas' Laptop (sein Ergebnis), 🔎 Die Regel der Registrarin  
**Daten:** [ledger.py](../../content/rooms/pandas-ledger/data/ledger.py)

**Aufgabe:**

> Im Depot hängt jedes Gemälde an einem Schiebegitter, genau einmal. Im Register tauchen manche zwei- oder dreimal auf: neu eingetragen, als ein neueres System kam, von jemand anderem getippt. Wie viele verschiedene Gemälde beschreibt das Register?
>
> Baut `paintings`, eine Tabelle mit einer Zeile pro Gemälde und den Spalten des Registers, und speichert, wie viele es sind, als `n_paintings`.

<details><summary>Startcode</summary>

```python
import pandas as pd

register = pd.read_csv("register.csv")
print(len(register), "Zeilen")
print(register.sort_values("title")[["system", "artist", "title", "year"]].head(20))

paintings = None     # eine Zeile pro Gemälde
n_paintings = None   # wie viele Gemälde das sind
```

</details>

**Musterlösung:**

```python
import pandas as pd

register = pd.read_csv("register.csv")


def clean(s):
    """One spelling for every way the three systems wrote a name."""
    return (s.str.normalize("NFKD").str.encode("ascii", "ignore").str.decode("ascii")
             .str.replace(r"\s+", " ", regex=True).str.strip().str.casefold())


paintings = register.dropna(subset=["title"]).copy()   # blank cards aren't paintings
paintings["artist_key"] = clean(paintings["artist"])
paintings["title_key"] = clean(paintings["title"])

# a painting is its artist, its title and its year (the registrar's rule)
twice = paintings.duplicated(subset=["artist_key", "title_key", "year"], keep=False)
print(paintings.loc[twice, ["system", "artist", "title", "year"]].sort_values("year"))

paintings = paintings.drop_duplicates(subset=["artist_key", "title_key", "year"])
n_paintings = len(paintings)
print(n_paintings)
```

**Geprüftes Ergebnis** (`_twins_check(paintings, n_paintings)`):

```json
"ok"
```

**Zeigt nach dem Lösen:**

> Das Register beschreibt **141** Gemälde. 18 Zeilen waren zweite Einträge eines schon verzeichneten Gemäldes, anders geschrieben: in Großbuchstaben, mit überzähligen Leerzeichen oder ohne die Akzente, die eine Schreibmaschine aus den 1950ern nicht hatte. Und das Museum besitzt wirklich vier Paare von Gemälden mit demselben Künstler und demselben Titel, in verschiedenen Jahren gemalt: Ein Schlüssel ohne Jahr hätte sie zusammengelegt.

**Hinweise:**

1. Die Regel der Registrarin hängt gerahmt in ihrem Büro. Vergleicht Zeilen, die sich ähneln, z. B. `register[register["title"].str.contains("Werft", case=False, na=False)]`: Was unterscheidet sie?
2. Baut saubere Schlüssel für Künstler und Titel: `.str.strip()`, `.str.casefold()`, `.str.replace(r"\s+", " ", regex=True)` und für Akzente `.str.normalize("NFKD").str.encode("ascii", "ignore").str.decode("ascii")`. Leere Zeilen sind keine Gemälde, und `drop_duplicates` würde eine davon behalten.
3. `paintings = register.dropna(subset=["title"]).copy()`, dann `paintings["artist_key"] = …` und `paintings["title_key"] = …` mit allen vier Schritten, `paintings = paintings.drop_duplicates(subset=["artist_key", "title_key", "year"])` und `n_paintings = len(paintings)`.

### 5. Der Zettelkatalog

**Übt:** Fehlende Werte: löschen oder füllen? Nur die Zeilen löschen, die keine Daten sind (`dropna(subset=…)`), eine Lücke mit dem Median ihrer Gruppe füllen (`groupby(…).transform("median")`), ein Ersatzwert für Gruppen, aus denen sich nichts füllen lässt, und wie `sum()` NaN stillschweigend überspringt.  
**Braucht:** 2. Der alte Access-Rechner (sein Ergebnis), 1. Jonas' Laptop (sein Ergebnis), 🔎 Der Ordner der Versicherung  
**Daten:** [ledger.py](../../content/rooms/pandas-ledger/data/ledger.py)

**Aufgabe:**

> Der Zettelkatalog aus Eiche enthält die Gründungssammlung, die Gemälde, die vor 1990 ins Museum kamen. Sie haben ihre eigene Versicherungspolice, und Herr Haverkamp will dafür eine einzige Zahl. Manche Karten haben keinen Schätzwert, und ein Gemälde ohne Schätzwert ist trotzdem ein Gemälde, keins, das nichts wert ist.
>
> Speichert die Summe, die die Police der Gründungssammlung decken muss, in Euro, als `sum_insured`.

<details><summary>Startcode</summary>

```python
import pandas as pd

register = pd.read_csv("register.csv")

sum_insured = None   # was die Police der Gründungssammlung decken muss, in Euro
```

</details>

**Musterlösung:**

```python
import pandas as pd

register = pd.read_csv("register.csv")

# the founding collection: the card catalogue's rows, without the blank cards
cards = register[register["system"] == "cards"].dropna(subset=["title"]).copy()
cards["value_eur"] = pd.to_numeric(
    cards["value"].str.replace(" €", "").str.replace(".", "").str.replace(",", "."), errors="coerce")
print(cards["value_eur"].isna().sum(), "cards without a valuation")

# conditions § 4: the median of the artist's other paintings, else a flat 5,000
median_by_artist = cards.groupby("artist")["value_eur"].transform("median")
insured = cards["value_eur"].fillna(median_by_artist).fillna(5000)

sum_insured = insured.sum()
print(round(sum_insured, 2))
```

**Geprüftes Ergebnis** (`round(float(sum_insured))`):

```json
876041
```

**Zeigt nach dem Lösen:**

> Die Police der Gründungssammlung muss **876.041 €** decken. Neun Gemälde hatten keinen Schätzwert: Acht bekamen den Median der übrigen Karten ihres Künstlers, und das einzige Gemälde von Lotte Behrens die Pauschale. So summiert, wie sie waren, hätten sie als nichts gezählt: `sum()` überspringt NaN ohne ein Wort.

**Hinweise:**

1. Die Bedingungen der Versicherung stehen im blauen Ordner im Besprechungsraum. Der Zettelkatalog schreibt Geld so wie beim alten Access-Rechner.
2. Behaltet die Zeilen des Zettelkatalogs, die Gemälde sind: `dropna(subset=["title"])` löscht nur die leeren Karten, nicht jede Zeile mit leerer `note`. Macht aus `value` Zahlen, dann gibt `cards.groupby("artist")["value_eur"].transform("median")` jeder Zeile den Median ihres Künstlers.
3. `cards = register[register["system"] == "cards"].dropna(subset=["title"]).copy()`, die Werte wie beim Access-Rechner, dann `sum_insured = cards["value_eur"].fillna(median_by_artist).fillna(5000).sum()`.

### 6. Der Laptop der Versicherung

**Übt:** Joins, die Zeilen vervielfachen: was `merge` mit einem Schlüssel macht, der nicht eindeutig ist, `validate="one_to_one"`, damit es laut scheitert, den vollständigen Schlüssel wählen, `how="left"` und `indicator=True`, um zu sehen, welche Zeilen einen Partner gefunden haben.  
**Braucht:** 🔒 1. Jonas' Laptop, 🔎 Die Regel der Registrarin  
**Daten:** [ledger.py](../../content/rooms/pandas-ledger/data/ledger.py)

**Zahlenschloss** (öffnet mit `9456`):

> Der Laptop der Versicherung ist gesperrt. Auf dem Deckel klebt ein Zettel in Jonas' Handschrift: „PIN = die leeren Zeilen in meinem Register, dann die unmöglichen Maße, dann die Zeilen, die `dropna()` überleben. (Nicht Herrn Haverkamp verraten.)“

**Aufgabe:**

> Herr Haverkamp hat seinen Laptop mit der Liste der Versicherung vorausgeschickt, `schedule.csv`: eine Zeile pro versichertem Gemälde, mit seiner `sum_insured`. Jonas hat versucht, sie an die Gemälde des Websystems zu hängen, und hatte danach mehr Gemälde als vorher. Was hält die Versicherung wirklich für die Gemälde des Websystems?
>
> Hängt `sum_insured` aus der Liste an die Zeilen des Websystems. Speichert das Ergebnis als `web_insured`, mit genau einer Zeile pro Web-Zeile, und die Versicherungssumme über alle als `web_total`.

<details><summary>Startcode</summary>

```python
import pandas as pd

register = pd.read_csv("register.csv")
schedule = pd.read_csv("schedule.csv")
web = register[register["system"] == "web"]

# Jonas' Versuch
web_insured = web.merge(schedule, on=["artist", "title"])
print(len(web), "Web-Zeilen ->", len(web_insured), "Zeilen nach dem Merge")

web_total = None   # die Versicherungssumme über die Zeilen des Websystems
```

</details>

**Musterlösung:**

```python
import pandas as pd

register = pd.read_csv("register.csv")
schedule = pd.read_csv("schedule.csv")
web = register[register["system"] == "web"]

# artist and title alone aren't unique: the museum owns some titles twice
try:
    web.merge(schedule, on=["artist", "title"], validate="one_to_one")
except pd.errors.MergeError as error:
    print(error)

web_insured = web.merge(schedule, on=["artist", "title", "year"], how="left",
                        validate="one_to_one", indicator=True)
print(len(web), "->", len(web_insured))
print(web_insured["_merge"].value_counts())

web_total = web_insured["sum_insured"].sum()
print(web_total)
```

**Geprüftes Ergebnis** (`[len(web_insured), round(float(web_total))]`):

```json
[41, 424300]
```

**Zeigt nach dem Lösen:**

> 41 Web-Zeilen hinein, 41 Zeilen heraus, und die Versicherung hält **424.300 €** für sie. Jonas' Merge hat nur über Künstler und Titel gesucht: Marta Engels zwei „Ohne Titel“ und Hélène Duvals „Seerosen“ fanden je zwei Zeilen in der Liste, und aus 41 Zeilen wurden stillschweigend 44, mit 22.600 €, die es nicht gibt. `validate="one_to_one"` hätte das mit einem `MergeError` gestoppt.

**Hinweise:**

1. Die Regel der Registrarin in ihrem Büro sagt, was ein Gemälde ausmacht. `validate="one_to_one"` lässt `merge` einen Fehler werfen, statt still Zeilen zu vervielfachen.
2. Merged über alle drei Spalten, die ein Gemälde ausmachen, mit `how="left"`, damit keine Web-Zeile verloren geht, und `validate="one_to_one"`. `indicator=True` fügt eine Spalte `_merge` hinzu, die sagt, welche Zeilen einen Partner gefunden haben.
3. `web_insured = web.merge(schedule, on=["artist", "title", "year"], how="left", validate="one_to_one")`, dann `web_total = web_insured["sum_insured"].sum()`.

### 7. Der Safe der Direktorin (Abschluss-Schloss)

**Übt:** Alles zusammen: ein sauberer Schlüssel für zwei Quellen, die Namen verschieden schreiben, Duplikate vor einem Join entfernen, und ein Anti-Join mit `merge(how="left", validate="one_to_one", indicator=True)`, um zu finden, was eine Tabelle hat und der anderen fehlt.  
**Braucht:** 4. Die Depotregale (sein Ergebnis), 6. Der Laptop der Versicherung (sein Ergebnis), 🔒 5. Der Zettelkatalog, 🔎 Die Regel der Registrarin  
**Daten:** [ledger.py](../../content/rooms/pandas-ledger/data/ledger.py)

**Zahlenschloss** (öffnet mit `6876`):

> Der Safe von Dr. Sommerfeld hat ein vierstelliges Zahlenschloss. Ihr Zettel an der Tür: „Code: wie viele Zeilen im Register behaupten, wir hätten ein Gemälde erworben, bevor es das Museum gab, dann was die Police der Gründungssammlung decken muss, in tausend Euro.“

**Aufgabe:**

> Im Safe liegt das Formular von Herrn Haverkamp, mit einer einzigen Frage: „Jedes Gemälde im Besitz des Museums ist in unserer Liste verzeichnet. Ja / Nein. Wenn nein, welches?“ Es ist 8:50 Uhr. Welches Gemälde besitzt das Museum, das die Versicherung nicht deckt?
>
> 1. Baut `paintings` aus dem Register: eine Zeile pro Gemälde, das dem Museum gehört.
> 2. Findet die Gemälde in `paintings`, die nicht in `schedule.csv` stehen, und speichert ihre Zeilen als `uninsured`.

<details><summary>Startcode</summary>

```python
import pandas as pd

register = pd.read_csv("register.csv")
schedule = pd.read_csv("schedule.csv")

paintings = None   # eine Zeile pro Gemälde, das dem Museum gehört
uninsured = None   # die Zeile(n) der Gemälde, die die Liste nicht enthält
```

</details>

**Musterlösung:**

```python
import pandas as pd

register = pd.read_csv("register.csv")
schedule = pd.read_csv("schedule.csv")


def clean(s):
    return (s.str.normalize("NFKD").str.encode("ascii", "ignore").str.decode("ascii")
             .str.replace(r"\s+", " ", regex=True).str.strip().str.casefold())


# one row per painting, as at the depot racks
paintings = register.dropna(subset=["title"]).copy()
paintings["artist_key"] = clean(paintings["artist"])
paintings["title_key"] = clean(paintings["title"])
paintings = paintings.drop_duplicates(subset=["artist_key", "title_key", "year"])

# the same keys for the insurer's spelling
schedule["artist_key"] = clean(schedule["artist"])
schedule["title_key"] = clean(schedule["title"])

check = paintings.merge(schedule, on=["artist_key", "title_key", "year"], how="left",
                        validate="one_to_one", indicator=True, suffixes=("", "_insurer"))
print(check["_merge"].value_counts())

uninsured = check[check["_merge"] == "left_only"]
print(uninsured[["system", "inv_no", "artist", "title", "year", "acquired"]])
```

**Geprüftes Ergebnis** (`_inspector_check(paintings, uninsured)`):

```json
"approved"
```

**Zeigt nach dem Lösen:**

> 8:58 Uhr. Eine Zeile: **Anton Kessler, „Hafen bei Nacht“, 1924**. Das Museum besitzt zwei von Kesslers nächtlichen Häfen. Der von 1921 hängt in der Eingangshalle, der von 1924 hängt seit 1952 im Depot. Als die Liste aufgestellt wurde, hat jemand die Gemälde über Künstler und Titel zugeordnet, der zweite Hafen fand die Zeile des ersten, und niemand hat gemerkt, dass er keine eigene hatte.
>
> Um 9:00 Uhr kommt Herr Haverkamp herein. Dr. Sommerfeld reicht ihm das Formular mit „Nein: Kessler, Hafen bei Nacht, 1924“, ein Register mit 141 Gemälden und die Liste der Registrarin mit Daten und Maßen, die zu prüfen sind. Er liest es zweimal. „In zwanzig Jahren“, sagt er, „hat noch kein Museum sein eigenes fehlendes Gemälde vor mir gefunden.“

**Hinweise:**

1. Beide Seiten brauchen denselben sauberen Schlüssel: Die Liste schreibt Namen korrekt, das Register auf drei verschiedene Arten. Die Regel der Registrarin in ihrem Büro sagt, welche Spalten den Schlüssel bilden, und die Depotregale zeigen, wie man ihn bereinigt.
2. Baut `paintings` wie bei den Depotregalen, gebt `schedule` dieselben `artist_key` und `title_key`, dann merged mit `how="left"`, `validate="one_to_one"` und `indicator=True`. Zeilen mit `_merge == "left_only"` haben in der Liste keinen Partner gefunden.
3. `m = paintings.merge(schedule, on=["artist_key", "title_key", "year"], how="left", validate="one_to_one", indicator=True, suffixes=("", "_insurer"))` und `uninsured = m[m["_merge"] == "left_only"]`.

## Hinweise im Raum

### 🔎 Die Bronzetafel

*Gebraucht von: 3. Die Eingangsbücher*

> Eine Bronzetafel neben dem Eingang, von hundert Jahren Händen blank poliert:
>
> **STÄDTISCHES MUSEUM WENDEBURG**
> Gegründet durch Beschluss des Stadtrats
> am **14. Oktober 1903**.
> *Von den Bürgern, für die Bürger.*

### 🔎 Das IT-Memo

*Gebraucht von: 3. Die Eingangsbücher*

> Ein vergilbtes Memo, über dem alten Rechner an die Wand geklebt:
>
> „**Betr.: die Access-Datenbank.** Der Rechner, auf dem unsere Datenbank läuft, kam von unserem Partnermuseum in Boston und hat noch amerikanische Ländereinstellungen. Access schreibt deshalb jedes Datum **mit dem Monat zuerst**: 3/12/2004 ist der zwölfte März, nicht der dritte Dezember. Bitte nicht von Hand ‚korrigieren‘. — K. Wendt, IT, Frühjahr 2004“

### 🔎 Die Regel der Registrarin

*Gebraucht von: 4. Die Depotregale, 6. Der Laptop der Versicherung, 7. Der Safe der Direktorin*

> Gerahmt über dem Schreibtisch der Registrarin, auf einer alten Schreibmaschine getippt:
>
> **Ein Gemälde ist sein Künstler, sein Titel und das Jahr, in dem es gemalt wurde.**
> Zwei Gemälde können Künstler und Titel teilen. Alle drei teilen sie nie.
> Inventarnummern gehören dem System, das sie vergeben hat: Karten, Access und das Websystem haben jedes von vorn gezählt.
> — I. Brandt, Registrarin

### 🔎 Der Ordner der Versicherung

*Gebraucht von: 5. Der Zettelkatalog*

> Ein blauer Ordner mit dem Nordstern-Logo auf dem Beistelltisch, aufgeschlagen bei der Police für die Gründungssammlung:
>
> **Police 1903-A: die Gründungssammlung**
> § 4 Bewertung
> (1) Ein Gemälde ist mit seinem verzeichneten Schätzwert versichert.
> (2) Ein Gemälde ohne Schätzwert ist mit dem **Median** der Schätzwerte der übrigen Gemälde desselben Künstlers unter dieser Police versichert.
> (3) Hat kein anderes Gemälde dieses Künstlers unter dieser Police einen Schätzwert, ist es pauschal mit **5.000 €** versichert.

## Handbuch im Raum: 📖 Das Handbuch der Registrarin

**Ein erster Blick:** [`df.info()`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.info.html), [`df.isna()`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.isna.html), [`df.dropna(subset=[…])`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.dropna.html), [`s.sum(), s.mean(), s.count()`](https://pandas.pydata.org/docs/user_guide/missing_data.html)

**Text zu Zahlen, Lücken zu Werten:** [`pd.to_numeric(s, errors="coerce")`](https://pandas.pydata.org/docs/reference/api/pandas.to_numeric.html), [`s.str.replace(old, new)`](https://pandas.pydata.org/docs/reference/api/pandas.Series.str.replace.html), [`df.loc[mask, col] = …`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.loc.html), [`s.fillna(value)`](https://pandas.pydata.org/docs/reference/api/pandas.Series.fillna.html), [`df.groupby(col)[c].transform("median")`](https://pandas.pydata.org/docs/reference/api/pandas.api.typing.DataFrameGroupBy.transform.html)

**Datumsangaben:** [`pd.to_datetime(s, format=…, errors="coerce")`](https://pandas.pydata.org/docs/reference/api/pandas.to_datetime.html), [`%d %m %Y`](https://docs.python.org/3/library/datetime.html#format-codes), [`pd.Timestamp("YYYY-MM-DD")`](https://pandas.pydata.org/docs/reference/api/pandas.Timestamp.html)

**Duplikate, die nicht exakt gleich sind:** [`s.str.strip()`](https://pandas.pydata.org/docs/reference/api/pandas.Series.str.strip.html), [`s.str.casefold()`](https://pandas.pydata.org/docs/reference/api/pandas.Series.str.casefold.html), [`s.str.normalize("NFKD")`](https://pandas.pydata.org/docs/reference/api/pandas.Series.str.normalize.html), [`df.duplicated(subset=[…], keep=False)`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.duplicated.html), [`df.drop_duplicates(subset=[…])`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.drop_duplicates.html)

**Zusammenführen:** [`left.merge(right, on=[…], how="left")`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.merge.html), [`merge(…, validate="one_to_one")`](https://pandas.pydata.org/docs/reference/api/pandas.errors.MergeError.html), [`merge(…, indicator=True)`](https://pandas.pydata.org/docs/user_guide/merging.html)
