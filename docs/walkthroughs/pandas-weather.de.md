# Das Archiv der Wetterstation: Lösungsweg

<!-- Erzeugt mit `npm run walkthrough` aus dem Raum-Manifest und seinen Referenzlösungen. Nicht von Hand bearbeiten. -->

## Geschichte

> Wetterwarte Hochfirn, 3.106 m hoch in den österreichischen Alpen, eine Nacht im November. Seit 140 Jahren lebt hier oben ein Beobachter; im Frühjahr wird die Station automatisch, und Agnes Moser, die letzte Beobachterin, geht in Pension.
>
> In der Nacht vom 25. auf den 26. Oktober, der Nacht der Zeitumstellung, zog Sturm Kassandra über den Gipfel, und der Mastrechner zeigte eine Böe von 214 km/h. Der Landesrekord liegt bei 196 km/h.
>
> Morgen um 8:00 entscheidet die Rekordkommission des Wetterdienstes, und sie will das Rekordformular noch heute Nacht, per Funk. Agnes musste vor der nächsten Front mit der letzten Gondel ins Tal. Euch, den Praktikanten des Wetterdienstes, hat sie ihr Archiv hinterlassen: den Mastrechner, ihr Beobachtungsbuch, das Instrumentenregister, das Jahr des Loggers und gespeicherte Seiten der Website des Dienstes. Die Sturmtür ist für die Nacht verriegelt; die Talstation schickt euch die erste Gondel hinauf, sobald das Formular durch ist.
>
> Dieser Raum lädt Python mit pandas, BeautifulSoup und lxml: Das erste Rätsel, das ihr öffnet, braucht einen Moment.

## Überblick

| # | Station | Übt | Braucht |
|---|---|---|---|
| 1 | Der Instrumentenschrank | Verschachteltes JSON: json.loads, pd.json_normalize mit record_path und meta (verschachtelte Schlüssel als Spalten mit Punkt), Einträge nach Datum auswählen | 🔎 Das Foto des Nordmasts |
| 2 | Das Jahrbuchregal | resample auf Tage und Monate mit min, max und sum, vorher UTC in Ortszeit umrechnen, damit Tage nach der Stationsuhr laufen, Auswahl per Text mit .loc["2025"] | 🔎 Das Jahrbuch des letzten Jahres |
| 3 | Agnes' Beobachtungsbuch | Ortszeit und UTC: tz_localize und tz_convert, Sommerzeit, die fehlende Stunde im Frühling (nonexistent="NaT") und die doppelte Stunde im Herbst (ambiguous="infer") | 🔎 Die Codekarte |
| 4 | Der Mastrechner | Eine API mit Seiten: einem next-Cursor in einer while-Schleife folgen, pd.json_normalize auf verschachtelte Datensätze, Duplikate an Seitengrenzen, Zeitstempel in UTC, ein Zeitfenster mit pd.Timedelta ausschließen | 3. Agnes' Beobachtungsbuch (sein Ergebnis), 🔎 Der Brief der Kommission |
| 5 | Der Archivrechner | Gespeicherte Webseiten: BeautifulSoup mit select, Links und Text aus einer Liste, die pd.read_html nicht lesen kann, pd.read_html mit match, decimal=",", thousands="." und na_values für deutsche Zahlenformate | 2. Das Jahrbuchregal (sein Ergebnis), 🔒 2. Das Jahrbuchregal, 🔎 Die Karte an der Archivwand |
| 6 | Das Funkgerät (Abschluss-Schloss) | Die Quellen der Nacht zusammenführen: ein Kalibrierfaktor auf einen Rohwert angewandt, eine UTC-Zeit auf der Stationsuhr in der doppelten Stunde, und die Bestätigung der Nachbarn | 4. Der Mastrechner (sein Ergebnis), 1. Der Instrumentenschrank (sein Ergebnis), 5. Der Archivrechner (sein Ergebnis), 🔎 Der Brief der Kommission |

**Abschluss-Code:** `197 0250A 3`

## Stationen

### 1. Der Instrumentenschrank

**Übt:** Verschachteltes JSON: json.loads, pd.json_normalize mit record_path und meta (verschachtelte Schlüssel als Spalten mit Punkt), Einträge nach Datum auswählen  
**Braucht:** 🔎 Das Foto des Nordmasts  
**Daten:** [register.py](../../content/rooms/pandas-weather/data/register.py)

**Aufgabe:**

> Ein hoher Schrank mit Ersatzschalen, Windfahnen und Werkzeugkisten, auf seinem Brett ein Laptop mit dem Instrumentenregister der Station, aus seiner Datenbank als JSON exportiert. Welches Anemometer hat den Sturm gemessen, und mit welchem Korrekturfaktor?
>
> `register_json` ist der Export als Text. Jedes Instrument hat verschachtelte Angaben (`model`, `mount`) und eine `history`: eine Liste von Ereignissen, etwa installed (eingebaut), removed (ausgebaut) oder calibrated (kalibriert) mit einem `factor`. Der Faktor einer Kalibrierung gilt von ihrem Datum bis zur nächsten Kalibrierung.
>
> 1. Macht aus den Verläufen eine Tabelle mit einer Zeile pro Ereignis, die Seriennummer, Art und Montage jedes Instruments behält: `flat`.
> 2. Speichert die Seriennummer des Anemometers, das den Sturm für den Mastrechner gemessen hat, als `serial`.
> 3. Speichert seinen Korrekturfaktor in der Sturmnacht als `factor`.

<details><summary>Startcode</summary>

```python
import json
import pandas as pd

register = json.loads(register_json)
print(register["instruments"][0])

flat = None     # eine Zeile pro Ereignis, mit Seriennummer, Art und Montage des Instruments
serial = None   # das Anemometer, das den Sturm für den Mastrechner gemessen hat
factor = None   # sein Korrekturfaktor in der Sturmnacht
```

</details>

**Musterlösung:**

```python
import json
import pandas as pd

register = json.loads(register_json)
flat = pd.json_normalize(register["instruments"], record_path="history",
                         meta=["serial", "kind", ["mount", "place"], ["mount", "height_m"]])
flat["date"] = pd.to_datetime(flat["date"])
print(flat)

# the mast computer reads the anemometer at the top of the north mast (the photo)
top = flat[(flat["kind"] == "anemometer") & (flat["mount.place"] == "north mast") & (flat["mount.height_m"] == 10)]
storm = pd.Timestamp("2025-10-26")
installed = top[top["event"] == "installed"].groupby("serial")["date"].max()
removed = top[top["event"] == "removed"].groupby("serial")["date"].max()
on_mast = [s for s in installed.index if installed[s] <= storm and not (s in removed.index and removed[s] <= storm)]
serial = on_mast[0]
cal = top[(top["serial"] == serial) & (top["event"] == "calibrated") & (top["date"] <= storm)]
factor = cal.sort_values("date")["factor"].iloc[-1]
print(serial, factor)
```

**Geprüftes Ergebnis** (`_register_check(flat, serial, factor)`):

```json
"approved"
```

**Zeigt nach dem Lösen:**

> Oben am Nordmast in der Sturmnacht: **WS-5203**, ein beheiztes Schalenanemometer, eingebaut am 3. September, nachdem das Lager von WS-4471 verschlissen war. Seine Kalibrierung im Windkanal vom 21. August gibt einen Korrekturfaktor von **0,962**: Es misst ein wenig zu hoch. (Die 0,948 vom 6. November kamen nach dem Sturm.)

**Hinweise:**

1. Neben dem Schrank hängt ein Foto des Nordmasts: Darauf steht, welches Anemometer der Mastrechner ausliest. `pd.json_normalize(register["instruments"], record_path="history", meta=["serial", "kind"])` gibt eine Zeile pro Ereignis.
2. Verschachtelte Schlüssel kommen als Listen in `meta`: `["mount", "place"]` und `["mount", "height_m"]` werden zu den Spalten `mount.place` und `mount.height_m`. An dieser Stelle des Masts waren zwei Anemometer: Welches war am 26. Oktober 2025 eingebaut und noch nicht wieder ausgebaut?
3. WS-4471 wurde am 3. September 2025 ausgebaut und WS-5203 am selben Tag eingebaut. Die Kalibrierungen von WS-5203: 21. August (0,962) und 6. November (0,948, nach dem Sturm). Also `serial = "WS-5203"` und `factor = 0.962`.

### 2. Das Jahrbuchregal

**Übt:** resample auf Tage und Monate mit min, max und sum, vorher UTC in Ortszeit umrechnen, damit Tage nach der Stationsuhr laufen, Auswahl per Text mit .loc["2025"]  
**Braucht:** 🔎 Das Jahrbuch des letzten Jahres  
**Daten:** [yearbook.py](../../content/rooms/pandas-weather/data/yearbook.py)

**Aufgabe:**

> Ein Regal gebundener Jahrbücher, eines für jedes Jahr seit 1886, und am Ende eine Lücke für 2025. Die Kommission will die Jahrbuchzeile der Station für 2025 mit der Akte. Wie viele Eistage und Frosttage hatte Hochfirn 2025?
>
> `logger` ist die Datei des Temperaturloggers für 2025: eine Zeile pro Stunde, ihre `time`, wie der Logger sie schreibt, in UTC, und `temp` in °C.
>
> 1. Speichert die Zahl der Eistage 2025 als `ice_days` und die der Frosttage als `frost_days`.
> 2. Speichert die Eistage jedes Monats, Januar zuerst, als `monthly_ice`.

<details><summary>Startcode</summary>

```python
import pandas as pd

print(logger.head())

ice_days = None      # Eistage 2025
frost_days = None    # Frosttage 2025
monthly_ice = None   # Eistage pro Monat, Januar zuerst
```

</details>

**Musterlösung:**

```python
import pandas as pd

t = pd.to_datetime(logger["time"]).dt.tz_localize("UTC").dt.tz_convert("Europe/Vienna")
temp = logger.set_index(t)["temp"]
# the yearbook counts calendar days on the station clock
daily = temp.resample("D").agg(["min", "max"]).loc["2025"]
ice = daily["max"] < 0
ice_days = int(ice.sum())
frost_days = int((daily["min"] < 0).sum())
monthly_ice = ice.resample("MS").sum()
print(ice_days, frost_days, list(monthly_ice))
```

**Geprüftes Ergebnis** (`_yearbook_check(ice_days, frost_days, monthly_ice)`):

```json
"approved"
```

**Zeigt nach dem Lösen:**

> Hochfirns 2025 fürs Jahrbuch: **204** Eistage, an denen der Gipfel nie getaut hat, und 340 Frosttage; selbst der Juli hatte zwei Eistage. In den UTC-Tagen des Loggers gezählt wären es 199 und 346 gewesen: In ein paar Nächten fiel eine warme oder kalte Phase um Mitternacht auf die andere Seite der Grenze.

**Hinweise:**

1. Das Jahrbuch des letzten Jahres liegt aufgeschlagen auf dem Lesepult am Fenster: Sein Vorwort definiert beide Arten von Tagen, und welche Tage das Jahrbuch zählt. `resample` braucht einen DatetimeIndex: `temp = logger.set_index(pd.to_datetime(logger["time"]))["temp"]`.
2. Die Tage des Jahrbuchs laufen nach der Stationsuhr, nicht in UTC: Rechnet zuerst um mit `.dt.tz_localize("UTC").dt.tz_convert("Europe/Vienna")`. Dann `daily = temp.resample("D").agg(["min", "max"])`. Die letzte Stunde des Loggers ist auf der Stationsuhr schon der 1. Januar 2026: Behaltet `daily.loc["2025"]`.
3. `ice = daily["max"] < 0`, `ice_days = int(ice.sum())`, `frost_days = int((daily["min"] < 0).sum())` und `monthly_ice = ice.resample("MS").sum()`: 204 Eistage und 340 Frosttage.

### 3. Agnes' Beobachtungsbuch

**Übt:** Ortszeit und UTC: tz_localize und tz_convert, Sommerzeit, die fehlende Stunde im Frühling (nonexistent="NaT") und die doppelte Stunde im Herbst (ambiguous="infer")  
**Braucht:** 🔎 Die Codekarte  
**Daten:** [logbook.py](../../content/rooms/pandas-weather/data/logbook.py)

**Aufgabe:**

> Agnes' Beobachtungsbuch liegt aufgeschlagen auf dem Beobachtertisch: jede Beobachtung, jede Schneemessung und jede Reparatur von 2025, in ihrer sauberen Schrift, jeweils mit der Zeit der Stationsuhr. Die Stationsuhr geht nach österreichischer Zeit, Sommerzeit inklusive (`"Europe/Vienna"`); der Mastrechner zählt in UTC. Wann, in UTC, hat Agnes in der Sturmnacht das Anemometer enteist?
>
> `logbook` enthält jeden Eintrag in der Reihenfolge, in der Agnes ihn geschrieben hat: `date` und `time` wie geschrieben, einen `code` aus einem Buchstaben und einen Messwert `reading`.
>
> 1. Speichert die Zeit jedes Eintrags in UTC, in der Reihenfolge des Buchs, als `times_utc`.
> 2. Wie viele Einträge tragen eine Zeit, die die Stationsuhr nie gezeigt hat? `impossible`.
> 3. Speichert die Zeiten, in UTC, zu denen Agnes in der Nacht vom 25. auf den 26. Oktober das Anemometer enteist hat, als Liste: `deice_utc`.

<details><summary>Startcode</summary>

```python
import pandas as pd

print(logbook.head(10))

local = pd.to_datetime(logbook["date"] + " " + logbook["time"], format="%d.%m.%Y %H:%M")

times_utc = None    # die Zeit jedes Eintrags in UTC, in der Reihenfolge des Buchs
impossible = None   # Einträge zu einer Zeit, die die Stationsuhr nie gezeigt hat
deice_utc = None    # die Enteisungen des Anemometers in der Nacht vom 25. auf den 26. Oktober, in UTC
```

</details>

**Musterlösung:**

```python
import pandas as pd

local = pd.to_datetime(logbook["date"] + " " + logbook["time"], format="%d.%m.%Y %H:%M")
# the station clock: Central European time with summer time. In the doubled hour of 26 October the
# logbook's order tells the two 02:xx apart; 02:30 on 30 March never existed
stamped = local.dt.tz_localize("Europe/Vienna", ambiguous="infer", nonexistent="NaT")
times_utc = stamped.dt.tz_convert("UTC")
impossible = int(times_utc.isna().sum())
print(logbook[times_utc.isna()])

storm = (local >= "2025-10-25 18:00") & (local <= "2025-10-26 08:00")
deice_utc = list(times_utc[storm & (logbook["code"] == "E")])   # E = anemometer de-iced (the code card)
print(impossible, deice_utc)
```

**Geprüftes Ergebnis** (`_logbook_check(times_utc, impossible, deice_utc)`):

```json
"approved"
```

**Zeigt nach dem Lösen:**

> Agnes hat das Anemometer in der Sturmnacht zweimal enteist: um 23:10 (21:10 UTC) und um 02:45, dem zweiten 02:45, nachdem die Uhren von 3:00 auf 2:00 zurückgestellt waren: **01:45 UTC**. Als Sommerzeit gelesen wäre es 00:45 gewesen. Und ein Eintrag ist unmöglich: Felix, der Winterpraktikant, hat am 30. März um 02:30 eine Schneehöhe notiert, in der Nacht, in der die Uhren von 2:00 auf 3:00 sprangen.

**Hinweise:**

1. Agnes' Codekarte hängt in der Eingangshalle neben dem Funkgerät: Darauf steht, welcher Buchstabe was bedeutet. `local.dt.tz_localize("Europe/Vienna")` gibt jeder Zeit ihre Zone, bricht aber bei zwei Arten von Zeiten ab. Lest die Fehlermeldungen.
2. Im Frühling springt die Uhr von 2:00 auf 3:00, eine Zeit dazwischen hat es also nie gegeben: `nonexistent="NaT"` macht daraus NaT. Im Herbst kommt 2:00 bis 2:59 zweimal; weil Agnes der Reihe nach geschrieben hat, kann `ambiguous="infer"` die erste (Sommerzeit) von der zweiten unterscheiden. Dann `.dt.tz_convert("UTC")`.
3. `times_utc = local.dt.tz_localize("Europe/Vienna", ambiguous="infer", nonexistent="NaT").dt.tz_convert("UTC")`, `impossible = int(times_utc.isna().sum())`, und die E-Einträge zwischen 25. Oktober 18:00 und 26. Oktober 08:00 auf der Stationsuhr: 21:10 und 01:45 UTC.

### 4. Der Mastrechner

**Übt:** Eine API mit Seiten: einem next-Cursor in einer while-Schleife folgen, pd.json_normalize auf verschachtelte Datensätze, Duplikate an Seitengrenzen, Zeitstempel in UTC, ein Zeitfenster mit pd.Timedelta ausschließen  
**Braucht:** 3. Agnes' Beobachtungsbuch (sein Ergebnis), 🔎 Der Brief der Kommission  
**Daten:** [mast.py](../../content/rooms/pandas-weather/data/mast.py)

**Aufgabe:**

> Der Mastrechner summt im Instrumentenraum, sein Kabel läuft durchs Dach hinauf in den Sturm. Seine API liefert die 10-Minuten-Datensätze des Sturms in Seiten. Was war die höchste Böe, und welche Böe wird die Kommission anerkennen?
>
> `api_get()` gibt die erste Seite als dict zurück: Ihr `"data"` enthält die Datensätze und ihr `"next"` den Cursor für die Seite danach, `api_get(cursor)`. Auf der letzten Seite ist `"next"` gleich `None`.
>
> 1. Sammelt die Datensätze aller Seiten in einer flachen Tabelle mit einer Zeile pro 10-Minuten-Datensatz: `obs`. Speichert die Zahl der Datensätze als `n_records`.
> 2. Speichert die höchste Böe überhaupt, in km/h, als `peak_gust`.
> 3. Speichert die höchste Böe, die die Kommission anerkennt, als `record_gust` und ihre Zeit (UTC) als `record_time`.

<details><summary>Startcode</summary>

```python
import pandas as pd
from helpers import api_get

page = api_get()
print(page["next"])
print(page["data"][0])

obs = None           # eine Zeile pro 10-Minuten-Datensatz, aus allen Seiten
n_records = None
peak_gust = None     # die höchste Böe überhaupt, km/h
record_gust = None   # die höchste Böe, die die Kommission anerkennt, km/h
record_time = None   # ihre Zeit, UTC
```

</details>

**Musterlösung:**

```python
import pandas as pd
from helpers import api_get

pages = [api_get()]
while pages[-1]["next"] is not None:
    pages.append(api_get(pages[-1]["next"]))
records = [r for page in pages for r in page["data"]]
obs = pd.json_normalize(records).drop_duplicates("time")
obs["time"] = pd.to_datetime(obs["time"], utc=True)
n_records = len(obs)
peak_gust = obs["wind.gust"].max()

# Agnes de-iced the cups at 21:10 and 01:45 UTC (her logbook); the committee voids readings within 10 minutes
void = pd.Series(False, index=obs.index)
for t in pd.to_datetime(["2025-10-25 21:10", "2025-10-26 01:45"], utc=True):
    void |= (obs["time"] - t).abs() <= pd.Timedelta(minutes=10)
valid = obs[~void]
best = valid.loc[valid["wind.gust"].idxmax()]
record_gust = best["wind.gust"]
record_time = best["time"]
print(len(pages), "pages,", n_records, "records; peak", peak_gust, "; record", record_gust, "at", record_time)
```

**Geprüftes Ergebnis** (`_mast_check(obs, n_records, peak_gust, record_gust, record_time)`):

```json
"approved"
```

**Zeigt nach dem Lösen:**

> Sechs Seiten, 144 Datensätze, wenn die doppelten Seitengrenzen weg sind. Die höchste Böe, 214 km/h um 01:40 UTC, und die 209 danach wurden gemessen, während Agnes das Eis von den Schalen schlug: ungültig. Die höchste Böe, die die Kommission anerkennt: **205 km/h um 00:50 UTC**.

**Hinweise:**

1. Der Brief der Kommission auf Agnes' Schreibtisch sagt, welche Messungen nicht zählen; wann am Instrument gearbeitet wurde, weiß Agnes' Beobachtungsbuch. Beginnt mit einer Schleife, die das `"data"` jeder Seite sammelt: `while page["next"] is not None: page = api_get(page["next"])`.
2. `pd.json_normalize(records)` macht aus den verschachtelten `wind` und `temperature` Spalten wie `wind.gust`. Jede Seite beginnt mit dem letzten Datensatz der Seite davor: `drop_duplicates("time")`. Dann `obs["time"] = pd.to_datetime(obs["time"], utc=True)`.
3. Agnes hat die Schalen um 21:10 und 01:45 UTC enteist. Lasst jeden Datensatz weg, der höchstens 10 Minuten von einer davon entfernt ist: `(obs["time"] - t).abs() <= pd.Timedelta(minutes=10)`. Dann `valid.loc[valid["wind.gust"].idxmax()]`: 205 km/h um 00:50 UTC.

### 5. Der Archivrechner

**Übt:** Gespeicherte Webseiten: BeautifulSoup mit select, Links und Text aus einer Liste, die pd.read_html nicht lesen kann, pd.read_html mit match, decimal=",", thousands="." und na_values für deutsche Zahlenformate  
**Braucht:** 2. Das Jahrbuchregal (sein Ergebnis), 🔒 2. Das Jahrbuchregal, 🔎 Die Karte an der Archivwand  
**Daten:** [website.py](../../content/rooms/pandas-weather/data/website.py)

**Zahlenschloss** (öffnet mit `204`):

> Der Archivrechner fragt nach einem Passwort. Auf seinem Bildschirm klebt ein Zettel in Agnes' Handschrift: „Passwort = die Eistage dieses Jahres, wie sie im Jahrbuch stehen werden.“

**Aufgabe:**

> Der Browser des Archivrechners hat die Seiten der Website des Alpenwetterdienstes vom Ende Oktober behalten: die Liste der Stationen rund um Hochfirn und eine Seite pro Station mit ihren Tageswerten für Oktober. Haben die Nachbarn den Sturm auch gespürt?
>
> `saved_pages` ordnet jedem Dateinamen einer gespeicherten Seite ihr HTML zu. Beginnt mit `saved_pages["index.html"]`: Ihre Links nennen die anderen Seiten.
>
> 1. Speichert für jede Station, die nah genug für die Kommission ist, ihre höchste Böe am 26. Oktober in km/h (NaN, wenn sie keine gemessen hat), nach Stationsnamen, als `gusts` (ein dict oder eine Series).
> 2. Speichert die Zahl der Stationen, die den Sturm bestätigen, als `confirming`.

<details><summary>Startcode</summary>

```python
from io import StringIO
import pandas as pd
from bs4 import BeautifulSoup

soup = BeautifulSoup(saved_pages["index.html"], "html.parser")
print(soup.prettify())

gusts = None        # Stationsname -> höchste Böe am 26. Oktober, km/h
confirming = None   # Stationen, die den Sturm bestätigen
```

</details>

**Musterlösung:**

```python
from io import StringIO
import pandas as pd
from bs4 import BeautifulSoup

soup = BeautifulSoup(saved_pages["index.html"], "html.parser")
stations = []
for li in soup.select("li.station"):
    km = float(li.select_one(".km").get_text().replace(" km", "").replace(",", "."))
    stations.append({"name": li.a.get_text(), "page": li.a["href"], "km": km})
stations = pd.DataFrame(stations)
print(stations)

gusts = {}
for _, st in stations[stations["km"] <= 30].iterrows():   # the circle on the wall map: 30 km
    daily = pd.read_html(StringIO(saved_pages[st["page"]]), match="Böe", decimal=",", thousands=".", na_values=["–"])[0]
    gusts[st["name"]] = daily.loc[daily["Tag"] == 26, "Böe (km/h)"].iloc[0]
gusts = pd.Series(gusts)
confirming = int((gusts >= 140).sum())   # the committee: at least 140 km/h
print(gusts, confirming)
```

**Geprüftes Ergebnis** (`_website_check(gusts, confirming)`):

```json
"approved"
```

**Zeigt nach dem Lösen:**

> Fünf Stationen liegen in Agnes' Kreis. Grauspitz (171,4 km/h), Kreuzjoch (152,9) und Hüttenalm (143,8) hatten am 26. Oktober alle Sturmböen; Talboden unten im Tal kam auf 96,1, und das Anemometer am Wetterkogel ist ausgefallen. **3** Stationen bestätigen den Sturm. (Die 188,2 der Hohen Scharte zählen nicht: Sie liegt 41 km entfernt.)

**Hinweise:**

1. Die Karte an der Archivwand hat Agnes' roten Kreis und die Regel der Kommission. Die Stationsliste ist keine Tabelle, also kann `pd.read_html` sie nicht lesen: `soup.select("li.station")` gibt ihre Einträge, und in jedem `li.a["href"]`, `li.a.get_text()` und `li.select_one(".km").get_text()`.
2. Jede Stationsseite hat zwei Tabellen; `pd.read_html(StringIO(html), match="Böe")` gibt nur die mit den Böen zurück. Die Seite schreibt `152,4` für 152.4, `2.871` für 2871 und `–`, wo kein Wert ist: `decimal=","`, `thousands="."` und `na_values=["–"]`.
3. Fünf Stationen liegen innerhalb von 30 km. Am Tag 26: Talboden 96,1, Grauspitz 171,4, Kreuzjoch 152,9, Wetterkogel –, Hüttenalm 143,8. Drei davon erreichen 140 km/h: `confirming = 3`.

### 6. Das Funkgerät (Abschluss-Schloss)

**Übt:** Die Quellen der Nacht zusammenführen: ein Kalibrierfaktor auf einen Rohwert angewandt, eine UTC-Zeit auf der Stationsuhr in der doppelten Stunde, und die Bestätigung der Nachbarn  
**Braucht:** 4. Der Mastrechner (sein Ergebnis), 1. Der Instrumentenschrank (sein Ergebnis), 5. Der Archivrechner (sein Ergebnis), 🔎 Der Brief der Kommission

**Aufgabe:**

> Das Kurzwellenfunkgerät an der Sturmtür, schon auf den Wetterdienst im Tal eingestellt. Der Diensthabende wartet auf das Rekordformular der Kommission: die Rekordböe in ganzen km/h, ihre Zeit auf der Stationsuhr als vier Ziffern und die Zahl der bestätigenden Stationen, durch Leerzeichen getrennt.
>
> In der Nacht der Zeitumstellung im Herbst bekommt eine Zeit in der doppelten Stunde einen Buchstaben dahinter: A beim ersten Durchgang (Sommerzeit), B beim zweiten (Winterzeit). Zum Beispiel `150 0215B 2`.

**Antwort:** `197 0250A 3`

**Zeigt nach dem Lösen:**

> Der Diensthabende liest es zurück, eine Pause, dann Jubel in der Leitung: **197 km/h um 02:50A, bestätigt von drei Stationen: ein neuer Landesrekord, um einen Kilometer pro Stunde.** Nicht die 214 auf dem Bildschirm des Mastrechners, aber ein Rekord, der hält. Im ersten Licht steigt die Lampe der Gondel aus dem Nebel, und der Riegel der Sturmtür gleitet zurück. Unten im Tal hat Agnes alles am Funk mitgehört.

**Hinweise:**

1. Der Brief der Kommission auf Agnes' Schreibtisch sagt, wie die Böe aufs Formular kommt. Jeder Teil kommt von einer Station: dem Mastrechner, dem Instrumentenschrank und dem Archivrechner.
2. 205 × 0,962 = 197,2. Auf der Stationsuhr ist 00:50 UTC `pd.Timestamp("2025-10-26 00:50", tz="UTC").tz_convert("Europe/Vienna")`, 02:50+02:00: noch Sommerzeit, also das erste 02:50.
3. `197 0250A 3`

## Hinweise im Raum

### 🔎 Der Brief der Kommission

*Gebraucht von: 4. Der Mastrechner, 6. Das Funkgerät*

> Ein Brief auf Agnes' Schreibtisch, auf dem Briefpapier des Alpenwetterdienstes:
>
> **Rekordkommission · Böe vom 26. Oktober 2025, Hochfirn**
> Sehr geehrte Frau Moser, bitte melden Sie vor 8:00 per Funk:
> 1. Die Rekordböe, korrigiert mit dem Kalibrierfaktor des Anemometers, das sie gemessen hat (Rohwert × Faktor), gerundet auf ganze km/h.
> 2. Messungen, die höchstens 10 Minuten von einer Arbeit am Instrument (Enteisen, Reparatur) entfernt liegen, sind ungültig. Ist die höchste Böe ungültig, ist die höchste gültige Böe die Rekordböe.
> 3. Ihre Zeit auf der Stationsuhr.
> 4. Die Zahl der Nachbarstationen, die den Sturm bestätigen.
>
> Dr. R. Hollerbach, Vorsitz

### 🔎 Die Codekarte

*Gebraucht von: 3. Agnes' Beobachtungsbuch*

> Eine laminierte Karte neben dem Funkgerät, in Agnes' Handschrift:
>
> **CODES IM BEOBACHTUNGSBUCH**
> B · Beobachtung (Temperatur in °C)
> S · Schneehöhe (cm)
> H · Generator und Heizung geprüft
> E · Anemometer enteist

### 🔎 Das Jahrbuch des letzten Jahres

*Gebraucht von: 2. Das Jahrbuchregal*

> Das Jahrbuch 2024 liegt aufgeschlagen auf dem Lesepult, beim Vorwort:
>
> **Wie man dieses Jahrbuch liest**
> Ein **Eistag** ist ein Tag, an dem die Temperatur den ganzen Tag unter 0 °C bleibt: Sein Maximum liegt unter 0 °C.
> Ein **Frosttag** ist ein Tag, dessen Minimum unter 0 °C liegt.
> Jeder Tag in diesem Jahrbuch ist ein Kalendertag auf der Stationsuhr, von Mitternacht bis Mitternacht.

### 🔎 Das Foto des Nordmasts

*Gebraucht von: 1. Der Instrumentenschrank*

> Ein gerahmtes Foto neben dem Instrumentenschrank: der Nordmast dick mit Raureif, mit Agnes' Beschriftung in weißer Tinte.
>
> **Oben, 10 m:** das Sturm-Anemometer, Kabel hinunter zum Mastrechner.
> **Auf halber Höhe, 6 m:** der Ultraschall-Testsensor, nicht angeschlossen.
> Und unten auf dem Dach ein kleines Anemometer für die Anzeige in der Küche.

### 🔎 Die Karte an der Archivwand

*Gebraucht von: 5. Der Archivrechner*

> Eine große Karte der Berge rund um Hochfirn. Jemand hat mit Rotstift einen Kreis um den Gipfel gezogen, mit einem Radius von **30 km**. Daneben, in Agnes' Handschrift:
>
> „Kommission: Eine Station im Kreis bestätigt den Sturm, wenn ihre höchste Böe an dem Tag mindestens **140 km/h** war.“

## Handbuch im Raum: 📖 Feldführer für unordentliche Quellen

**JSON und APIs:** [`json.loads(text)`](https://docs.python.org/3/library/json.html#json.loads), [`pd.json_normalize(data, record_path=, meta=)`](https://pandas.pydata.org/docs/reference/api/pandas.json_normalize.html), [`while page["next"] is not None:`](https://docs.python.org/3/reference/compound_stmts.html#the-while-statement), [`df.drop_duplicates(subset)`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.drop_duplicates.html), [`s.idxmax()`](https://pandas.pydata.org/docs/reference/api/pandas.Series.idxmax.html)

**Webseiten:** [`BeautifulSoup(html, "html.parser")`](https://www.crummy.com/software/BeautifulSoup/bs4/doc/), [`soup.select(css), tag.select_one(css)`](https://www.crummy.com/software/BeautifulSoup/bs4/doc/#css-selectors-through-the-css-property), [`tag.a, tag["href"], tag.get_text()`](https://www.crummy.com/software/BeautifulSoup/bs4/doc/#navigating-using-tag-names), [`pd.read_html(StringIO(html), match=, decimal=, thousands=, na_values=)`](https://pandas.pydata.org/docs/reference/api/pandas.read_html.html)

**Zeitzonen:** [`pd.to_datetime(s, format=, utc=)`](https://pandas.pydata.org/docs/reference/api/pandas.to_datetime.html), [`Daylight saving time`](https://pandas.pydata.org/docs/user_guide/timeseries.html#time-zone-handling), [`s.dt.tz_localize(tz, ambiguous=, nonexistent=)`](https://pandas.pydata.org/docs/reference/api/pandas.Series.dt.tz_localize.html), [`s.dt.tz_convert(tz), ts.tz_convert(tz)`](https://pandas.pydata.org/docs/reference/api/pandas.Series.dt.tz_convert.html), [`pd.Timedelta(minutes=10)`](https://pandas.pydata.org/docs/reference/api/pandas.Timedelta.html)

**Resampling:** [`df.set_index(col)`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.set_index.html), [`s.resample("D").agg(["min", "max"])`](https://pandas.pydata.org/docs/reference/api/pandas.Series.resample.html), [`s.loc["2025"]`](https://pandas.pydata.org/docs/user_guide/timeseries.html#partial-string-indexing)
