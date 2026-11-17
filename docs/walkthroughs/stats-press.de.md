# Die Mitternachtsausgabe: Lösungsweg

<!-- Erzeugt mit `npm run walkthrough` aus dem Raum-Manifest und seinen Referenzlösungen. Nicht von Hand bearbeiten. -->

## Geschichte

> Dienstag, 23:20, der Newsroom des *Fennhaven Herald*, seit 1891 die Zeitung der Hafenstadt. Die Ausgabe von morgen geht um halb eins in Druck. Seit die Zeitung im Frühjahr verkauft wurde, wollen die neuen Eigentümer „ein Diagramm auf jeder Seite“, und die Diagramme von heute Nacht kamen direkt aus Pressemitteilungen: vom Hafenlabor, vom Stadtrat, von der Polizei, vom Gesundheitsamt und aus einer Anzeige einer Fitnesskette.
>
> Ida Brandt, die Nachtredakteurin, hat um elf die Andrucke gelesen, ein Wort gesagt, das der Herald nicht druckt, und ist in den Drucksaal hinuntergegangen. Die Maschine ist gesperrt. Ein Zettel an der Tür des Newsrooms: „Jedes Diagramm in der Zeitung von morgen sagt etwas, das seine Daten nicht sagen. Findet heraus, was die Daten sagen, zeichnet sie neu, und die Maschine läuft.“
>
> Ihr seid der Datentisch des Herald. Dieser Raum lädt Python mit pandas, das erste Rätsel, das ihr öffnet, braucht also einen Moment.

## Überblick

| # | Station | Übt | Braucht |
|---|---|---|---|
| 1 | Der Wissenschaftsschreibtisch | Logarithmische Skalen: eine logarithmische y-Achse mit logy=True, Geraden als gleichbleibende Wachstumsraten, Verdopplungszeiten aus einer Geraden durch log2 der Zahlen mit np.polyfit, vor und nach einer Änderung | 🔎 Das Logbuch des Hafenmeisters |
| 2 | Der Laptop der Rathausreporterin | Doppelte Achsen: zwei y-Achsen, jede auf ihre eigene Linie gestreckt, lassen zwei beliebige steigende Reihen gleich aussehen; Wachstum auf einer Achse vergleichen, indem man beide Reihen in einem Basisjahr auf 100 indexiert | 5. Der Anzeigenschreibtisch (sein Ergebnis), 4. Der Gesundheitsschreibtisch (sein Ergebnis), 🔒 5. Der Anzeigenschreibtisch, 🔎 Das Ratsprotokoll |
| 3 | Der Grafiktisch | Abgeschnittene Achsen: warum die Achse eines Balkendiagramms bei 0 beginnt, ein Balkendiagramm mit ylim, um den Trick zu sehen, der Lügenfaktor; Daten im Format Tag.Monat.Jahr mit pd.to_datetime(format=) und Zählen pro Jahr mit groupby | 🔎 Der Andruck von Seite 3 |
| 4 | Der Gesundheitsschreibtisch | Anzahlen gegen Raten: Zählen pro Gruppe mit value_counts, Teilen durch Gruppengrößen aus einer Quelle (eine Series, ausgerichtet an ihrem Index), idxmax, ein Balkendiagramm der Raten | 🔎 Das Statistische Jahrbuch |
| 5 | Der Anzeigenschreibtisch | Kumulierte gegen aktuelle Zahlen: eine laufende Summe der Anmeldungen kann nur steigen; ein Bestand aus einem Anfangswert plus der laufenden Summe von Zu- und Abgängen mit cumsum, idxmax, der Vergleich mit dem Vorjahr | 🔎 FitFabriks Geschäftsbericht |
| 6 | Die Druckmaschine (Abschluss-Schloss) | Alles zusammen: fünf Diagramme, fünf Arten, wie ein Bild mehr sagen kann als seine Daten | 3. Der Grafiktisch (sein Ergebnis), 1. Der Wissenschaftsschreibtisch (sein Ergebnis), 2. Der Laptop der Rathausreporterin (sein Ergebnis), 🔎 Idas Zettel |

**Abschluss-Code:** `34521`

## Stationen

### 1. Der Wissenschaftsschreibtisch

**Übt:** Logarithmische Skalen: eine logarithmische y-Achse mit logy=True, Geraden als gleichbleibende Wachstumsraten, Verdopplungszeiten aus einer Geraden durch log2 der Zahlen mit np.polyfit, vor und nach einer Änderung  
**Braucht:** 🔎 Das Logbuch des Hafenmeisters  
**Daten:** [lab.py](../../content/rooms/stats-press/data/lab.py)

**Aufgabe:**

> Seite 1, der Aufmacher. Das Diagramm des Hafenlabors zeigt die Algen im Innenbecken, Zellen pro Milliliter, Tag für Tag seit dem 1. Mai: zwei Wochen lang eine flache Linie, dann eine Wand. Die Schlagzeile darüber: **Kupfer versagt: Algenblüte explodiert.** Hat das Kupfer versagt?
>
> `samples` enthält die täglichen Zählungen des Labors.
>
> 1. Zeichnet die Zahlen auf einer logarithmischen Achse, auf der gleiche Wachstumsraten gleich aussehen.
> 2. Wie viele Tage brauchten die Zellen vor der Kupferdosierung, um sich zu verdoppeln, und wie viele seitdem? Speichert sie als `doubling_before` und `doubling_after`.
> 3. Bremst die Dosierung die Blüte? Speichert `True` oder `False` als `dosing_works`.

<details><summary>Startcode</summary>

```python
import numpy as np
import pandas as pd
from helpers import show_plot

samples["date"] = pd.to_datetime(samples["date"])
counts = samples.set_index("date")["cells"]
show_plot(counts, title="Algen im Innenbecken (Zellen pro ml)")   # das Diagramm des Labors

doubling_before = None   # Tage bis zur Verdopplung vor der Dosierung
doubling_after = None    # ... seit der Dosierung
dosing_works = None      # True oder False
```

</details>

**Musterlösung:**

```python
import numpy as np
import pandas as pd
from helpers import show_plot

samples["date"] = pd.to_datetime(samples["date"])
counts = samples.set_index("date")["cells"]
show_plot(counts, title="Algae in the inner basin (cells per ml)", logy=True)

day = (counts.index - counts.index[0]).days
before = counts.index < "2025-05-19"   # copper dosing from the morning of 19 May (harbour master's logbook)
slope_before = np.polyfit(day[before], np.log2(counts[before]), 1)[0]
slope_after = np.polyfit(day[~before], np.log2(counts[~before]), 1)[0]
doubling_before = 1 / slope_before
doubling_after = 1 / slope_after
dosing_works = bool(doubling_after > doubling_before)
print(round(doubling_before, 2), round(doubling_after, 2))
```

**Geprüftes Ergebnis** (`_algae_check(doubling_before, doubling_after, dosing_works)`):

```json
"approved"
```

**Zeigt nach dem Lösen:**

> Auf einer logarithmischen Achse sind die Zahlen zwei Geraden mit einem Knick am 19. Mai. Vor dem Kupfer haben sich die Zellen alle 2 Tage verdoppelt, seitdem alle **5 Tage**. Das lineare Diagramm verbirgt das: Eine Blüte, die sich alle fünf Tage verdoppelt, krümmt sich immer noch immer steiler nach oben, nur weniger stark. Auf einer logarithmischen Achse sind gleiche Schritte gleiche Faktoren, eine Gerade ist also eine gleichbleibende Wachstumsrate und eine flachere Gerade eine langsamere.
>
> Die Dosierung wirkt; das Becken braucht Zeit. Idas korrigierte Schlagzeile: **Kupfer bremst die Algenblüte.**

**Hinweise:**

1. Das Logbuch des Hafenmeisters am Fenster sagt, wann die Dosierung begann. Auf einer logarithmischen Achse ist eine gleichmäßige Verdopplung eine Gerade: `show_plot(counts, logy=True)`.
2. `np.log2(counts)` wächst mit jeder Verdopplung um 1. `day = (counts.index - counts.index[0]).days` nummeriert die Tage; `before = counts.index < "2025-05-19"` teilt sie auf.
3. `slope = np.polyfit(day[before], np.log2(counts[before]), 1)[0]` sind die Verdopplungen pro Tag, also `doubling_before = 1 / slope`; dasselbe mit `~before` für `doubling_after`.

### 2. Der Laptop der Rathausreporterin

**Übt:** Doppelte Achsen: zwei y-Achsen, jede auf ihre eigene Linie gestreckt, lassen zwei beliebige steigende Reihen gleich aussehen; Wachstum auf einer Achse vergleichen, indem man beide Reihen in einem Basisjahr auf 100 indexiert  
**Braucht:** 5. Der Anzeigenschreibtisch (sein Ergebnis), 4. Der Gesundheitsschreibtisch (sein Ergebnis), 🔒 5. Der Anzeigenschreibtisch, 🔎 Das Ratsprotokoll  
**Daten:** [council.py](../../content/rooms/stats-press/data/council.py)

**Zahlenschloss** (öffnet mit `0341`):

> Der Laptop der Rathausreporterin ist gesperrt. Ein Klebezettel auf dem Deckel: „PIN: der Monat, in dem FitFabrik die meisten Mitglieder hatte, zweistellig, dann die höchste Grippe-Rate der Stadt, in ganzen Fällen pro 1.000 Einwohner.“

**Aufgabe:**

> Seite 2. Die Pressestelle des Rathauses hat ein Diagramm seines Hafenhaushalts geschickt, 2015 bis 2025: die Einnahmen aus der Hafenabgabe und die Kosten des Hafens, zwei Linien, die nebeneinander steigen, die Kosten auf einer eigenen Achse rechts. Die Bildunterschrift: **Hafenabgabe hält mit den Kosten Schritt.** Steigen sie gleich?
>
> `budget` enthält den Hafenhaushalt pro Jahr, in Tausend Euro.
>
> 1. Zeichnet beide Linien auf einer Achse, sodass sich ihr Wachstum vergleichen lässt.
> 2. Speichert das Jahr, in dem der Rat die Hafenabgabe hätte überprüfen müssen, als `review_year`.

<details><summary>Startcode</summary>

```python
import pandas as pd
from helpers import show_plot

b = budget.set_index("year")
# das Diagramm des Rats: die Kosten auf einer eigenen Achse, rechts
show_plot(b["tax_revenue"], b["harbour_costs"], secondary_y=["harbour_costs"], title="Hafenabgabe hält mit den Kosten Schritt")

review_year = None   # das Jahr, in dem die Abgabe überprüft werden musste
```

</details>

**Musterlösung:**

```python
import pandas as pd
from helpers import show_plot

b = budget.set_index("year")
index = b / b.loc[2015] * 100
show_plot(index["tax_revenue"], index["harbour_costs"], title="Harbour budget, 2015 = 100")
gap = index["harbour_costs"] - index["tax_revenue"]
print(gap.round(1))
review_year = int(gap[gap >= 25].index[0])   # the council's rule: 25 points (minutes of 2015)
print(review_year)
```

**Geprüftes Ergebnis** (`_harbour_check(review_year)`):

```json
"approved"
```

**Zeigt nach dem Lösen:**

> Indexiert auf 2015 = 100 sind die Einnahmen bis 2025 auf 117 gewachsen, die Kosten auf 160: Die Kosten sind mehr als dreimal so schnell gewachsen. Das Diagramm des Rats hat jeder Linie ihre eigene Achse gegeben, jede gestreckt, bis sie das Diagramm füllt, und auf solchen Achsen sehen zwei beliebige steigende Linien gleich aus. Die eigene Regel des Rats griff **2021**, als die Kosten 27 Punkte vorn lagen. Niemand hat die Abgabe überprüft.
>
> Idas korrigierte Bildunterschrift: **Hafenkosten wachsen der Hafenabgabe davon.**

**Hinweise:**

1. Das Protokoll des Rats liegt im grauen Aktenschrank im Archiv. Auf einer Achse in Euro sind die Kosten eine viel kleinere Zahl als die Einnahmen, wie schnell sie wachsen, ist so schwer zu sehen.
2. Ein Index setzt das Basisjahr auf 100: `index = b / b.loc[2015] * 100`. Dann zeichnet `show_plot(index["tax_revenue"], index["harbour_costs"])` beide auf einer Achse.
3. `gap = index["harbour_costs"] - index["tax_revenue"]`; `review_year = int(gap[gap >= 25].index[0])` ist das erste Jahr, in dem die Lücke die 25 Punkte aus dem Protokoll erreicht.

### 3. Der Grafiktisch

**Übt:** Abgeschnittene Achsen: warum die Achse eines Balkendiagramms bei 0 beginnt, ein Balkendiagramm mit ylim, um den Trick zu sehen, der Lügenfaktor; Daten im Format Tag.Monat.Jahr mit pd.to_datetime(format=) und Zählen pro Jahr mit groupby  
**Braucht:** 🔎 Der Andruck von Seite 3  
**Daten:** [police.py](../../content/rooms/stats-press/data/police.py)

**Aufgabe:**

> Seite 3. Auf dem Leuchttisch liegt der Andruck von Seite 3: ein Balkendiagramm der Pressestelle der Polizei, ein Balken für 2023 und einer für 2024, der zweite mehr als doppelt so hoch wie der erste. Die Schlagzeile: **Einbrüche schnellen in die Höhe.** Stimmt das?
>
> `reports` enthält das Anzeigenprotokoll der Polizei von 2023 und 2024, eine Zeile pro Anzeige.
>
> 1. Zählt die Einbrüche pro Jahr, als `counts`.
> 2. Tuftes **Lügenfaktor** vergleicht ein Diagramm mit seinen Daten: die Veränderung, wie das Diagramm sie zeigt, geteilt durch die Veränderung in den Daten, beide als Wachstum (neu / alt − 1). Speichert den Lügenfaktor des Andrucks als `lie_factor`.
> 3. Zeichnet das ehrliche Balkendiagramm.

<details><summary>Startcode</summary>

```python
import pandas as pd
from helpers import show_bars

print(reports.head())

counts = None       # Einbrüche pro Jahr
lie_factor = None   # Wachstum wie gezeichnet / Wachstum in den Daten
```

</details>

**Musterlösung:**

```python
import pandas as pd
from helpers import show_bars

year = pd.to_datetime(reports["date"], format="%d.%m.%Y").dt.year
counts = reports[reports["offence"] == "burglary"].groupby(year).size()
print(counts)
base = 400   # where the proof's y axis starts
drawn = (counts[2024] - base) / (counts[2023] - base) - 1
real = counts[2024] / counts[2023] - 1
lie_factor = drawn / real
print(round(lie_factor, 1))
show_bars(counts, title="Burglaries")
```

**Geprüftes Ergebnis** (`_burglary_check(counts, lie_factor)`):

```json
"approved"
```

**Zeigt nach dem Lösen:**

> Die Einbrüche stiegen von 412 auf 431, um 4,6 %. Die Achse des Andrucks beginnt bei 400, seine Balken zeigen also nur, was über 400 liegt, 12 und 31, und der zweite Balken ist 2,6-mal so hoch wie der erste. Das Diagramm übertreibt die Veränderung **34-fach**. Die Länge eines Balkens steht für seinen Wert, deshalb muss die Achse eines Balkendiagramms bei 0 beginnen; ein Liniendiagramm darf hineinzoomen, weil das Auge dort die Steigung liest, nicht eine Länge.
>
> Idas korrigierte Schlagzeile: **Etwas mehr Einbrüche.**

**Hinweise:**

1. Der Andruck selbst hängt an der Pinnwand über dem Leuchttisch: Schaut euch seine y-Achse an. `show_bars(counts, ylim=(lo, hi))` zeichnet Balken so wie der Andruck.
2. Die Polizei schreibt den Tag zuerst: `year = pd.to_datetime(reports["date"], format="%d.%m.%Y").dt.year`, dann `reports[reports["offence"] == "burglary"].groupby(year).size()`.
3. Ein Balken auf dem Andruck zeigt nur, was über dem Anfang der Achse liegt: `drawn = (counts[2024] - 400) / (counts[2023] - 400) - 1`, `real = counts[2024] / counts[2023] - 1`, `lie_factor = drawn / real`. `show_bars(counts)` beginnt bei 0.

### 4. Der Gesundheitsschreibtisch

**Übt:** Anzahlen gegen Raten: Zählen pro Gruppe mit value_counts, Teilen durch Gruppengrößen aus einer Quelle (eine Series, ausgerichtet an ihrem Index), idxmax, ein Balkendiagramm der Raten  
**Braucht:** 🔎 Das Statistische Jahrbuch  
**Daten:** [health.py](../../content/rooms/stats-press/data/health.py)

**Aufgabe:**

> Seite 4. Zum Winterbericht des Gesundheitsamts gehört ein Balkendiagramm der Grippefälle pro Stadtteil, der Balken der Neustadt überragt alle anderen. Die Schlagzeile: **Grippe trifft die Neustadt am härtesten.** Stimmt das?
>
> `flu` enthält jeden bestätigten Fall dieses Winters, eine Zeile pro Fall.
>
> 1. Speichert die Fälle jedes Stadtteils pro 1.000 Einwohner als `rates`.
> 2. Speichert den am härtesten getroffenen Stadtteil als `worst`.
> 3. Zeichnet das ehrliche Balkendiagramm.

<details><summary>Startcode</summary>

```python
import pandas as pd
from helpers import show_bars

print(flu.head())

rates = None   # Fälle pro 1.000 Einwohner, pro Stadtteil
worst = None   # der am härtesten getroffene Stadtteil
```

</details>

**Musterlösung:**

```python
import pandas as pd
from helpers import show_bars

residents = pd.Series({"Altstadt": 9600, "Neustadt": 48200, "Hafen": 31500, "Nordkai": 14100, "Lindenhof": 22800})   # the yearbook
cases = flu["district"].value_counts()
rates = cases / residents * 1000
worst = rates.idxmax()
print(rates.round(1).sort_values(), worst)
show_bars(rates.sort_values(ascending=False), title="Flu cases per 1,000 residents")
```

**Geprüftes Ergebnis** (`_flu_check(rates, worst)`):

```json
"approved"
```

**Zeigt nach dem Lösen:**

> Die Neustadt hat die meisten Fälle, 1.478, weil dort 48.200 Menschen wohnen. Pro 1.000 Einwohner trifft es die kleine Altstadt am härtesten: **41** Fälle, gegenüber 31 in der Neustadt. Eine Anzahl pro Stadtteil ist vor allem eine Karte davon, wo Menschen wohnen. Vergleicht verschieden große Gruppen über Raten: pro Einwohner, pro Kunde, pro Fahrt.
>
> Idas korrigierte Schlagzeile: **Grippe trifft die Altstadt am härtesten.**

**Hinweise:**

1. Das Statistische Jahrbuch der Stadt steht in einem Regal im Archiv. Ein Stadtteil, in dem mehr Menschen leben, hat mehr Fälle, Grippe hin oder her.
2. `cases = flu["district"].value_counts()`; tippt die Einwohner ab als `residents = pd.Series({"Altstadt": ..., ...})`. Teilt man zwei Series, werden sie an ihrem Index ausgerichtet.
3. `rates = cases / residents * 1000`, `worst = rates.idxmax()`, und `show_bars(rates.sort_values(ascending=False))` zeichnet sie.

### 5. Der Anzeigenschreibtisch

**Übt:** Kumulierte gegen aktuelle Zahlen: eine laufende Summe der Anmeldungen kann nur steigen; ein Bestand aus einem Anfangswert plus der laufenden Summe von Zu- und Abgängen mit cumsum, idxmax, der Vergleich mit dem Vorjahr  
**Braucht:** 🔎 FitFabriks Geschäftsbericht  
**Daten:** [fitfabrik.py](../../content/rooms/stats-press/data/fitfabrik.py)

**Aufgabe:**

> Seite 5, eine ganzseitige Anzeige, bezahlt von FitFabrik, der Fitnesskette: eine Linie, die von Januar 2023 bis Dezember 2025 steil ansteigt, und in großen Buchstaben **9.957 Menschen sind zu uns gekommen. Fennhavens am schnellsten wachsendes Studio!** Der Kodex des Herald sagt, Anzeigen dürfen nicht irreführen, und Ida will wissen, ob diese es tut. Wächst FitFabrik?
>
> `gym` enthält FitFabriks Anmeldungen und Kündigungen pro Monat.
>
> 1. Speichert FitFabriks Mitglieder am Ende jedes Monats als `members`, Januar 2023 zuerst.
> 2. Speichert den Monat, in dem es die meisten Mitglieder hatte, als `peak` (z. B. `"2023-05"`), und seine Mitglieder Ende 2025 als `members_now`.
> 3. Hat es mehr Mitglieder als vor einem Jahr? Speichert `True` oder `False` als `growing`.
> 4. Zeichnet das ehrliche Diagramm.

<details><summary>Startcode</summary>

```python
import pandas as pd
from helpers import show_plot

g = gym.set_index("month")
show_plot(g["signups"].cumsum(), title="9.957 Menschen sind zu uns gekommen!")   # die Anzeige

members = None       # Mitglieder am Ende jedes Monats
peak = None          # der Monat mit den meisten Mitgliedern, z. B. "2023-05"
members_now = None   # Mitglieder Ende Dezember 2025
growing = None       # True oder False
```

</details>

**Musterlösung:**

```python
import pandas as pd
from helpers import show_plot

g = gym.set_index("month")
members = 2860 + (g["signups"] - g["cancellations"]).cumsum()   # 2,860 members on 1 January 2023 (annual report)
peak = members.idxmax()
members_now = int(members.iloc[-1])
growing = bool(members.iloc[-1] > members.iloc[-13])
print(peak, members.max(), members_now, members.iloc[-13])
show_plot(members, title="FitFabrik members at the end of each month")
```

**Geprüftes Ergebnis** (`_gym_check(members, peak, members_now, growing)`):

```json
"approved"
```

**Zeigt nach dem Lösen:**

> Eine laufende Summe der Anmeldungen kann nur steigen, selbst bei einem Studio, das sich leert. FitFabriks Mitglieder erreichten im **März 2025** ihren Höchststand mit 5.246; seitdem sind jeden Monat mehr gegangen als gekommen. Ende 2025 hat es 4.107 Mitglieder, 889 weniger als ein Jahr zuvor. Die Zahl der Anzeige stimmt, ihr Bild nicht: Es zählt jeden, der je gekommen ist, und niemanden, der gegangen ist.
>
> Idas Notiz an die Anzeigenabteilung: **Die Anzeige erscheint nur mit den Mitgliederzahlen daneben.**

**Hinweise:**

1. Eine laufende Summe der Anmeldungen sinkt nie, was auch passiert. Mitglieder gehen auch, und FitFabrik hatte schon vor 2023 Mitglieder: Sein Geschäftsbericht liegt auf dem Anzeigenschreibtisch.
2. Jeder Monat ändert die Mitglieder um `g["signups"] - g["cancellations"]`; `.cumsum()` summiert die Änderungen Monat für Monat auf. Addiert die Mitglieder, mit denen es anfing.
3. `members = start + (g["signups"] - g["cancellations"]).cumsum()`, `peak = members.idxmax()`, `members_now = members.iloc[-1]`, und vor einem Jahr ist `members.iloc[-13]`. `show_plot(members)` zeichnet sie.

### 6. Die Druckmaschine (Abschluss-Schloss)

**Übt:** Alles zusammen: fünf Diagramme, fünf Arten, wie ein Bild mehr sagen kann als seine Daten  
**Braucht:** 3. Der Grafiktisch (sein Ergebnis), 1. Der Wissenschaftsschreibtisch (sein Ergebnis), 2. Der Laptop der Rathausreporterin (sein Ergebnis), 🔎 Idas Zettel

**Aufgabe:**

> Der Drucksaal, 00:20. Die Rotationsmaschine steht bereit, Papier eingelegt, die Platten für die Seiten 1 bis 5 warten in ihrem Gestell. Auf dem Steuerpult blinkt ein Tastenfeld: **FREIGABECODE EINGEBEN (5 STELLEN)**. Startet die Maschine.

**Antwort:** `34521`

**Zeigt nach dem Lösen:**

> 00:30. Die Maschine bebt, dann dröhnt sie, und die ersten Exemplare des Herald von morgen gleiten aufs Band: **Kupfer bremst die Algenblüte**, mit einem Diagramm auf logarithmischer Achse und einem Knick, den man sieht.
>
> Ida kommt mit einer Schachtel Gebäck die Treppe herauf und blättert in einem frischen Exemplar. Seite 2: zwei indexierte Linien, eine davon zieht davon. Seite 3: zwei Balken ab null, fast gleich hoch. Seite 4: Raten, keine Anzahlen. Seite 5: FitFabriks Anzeige, und daneben die Mitglieder, die seit März sinken.
>
> „Jedes dieser Diagramme stimmte bis auf die Nachkommastelle“, sagt Ida, „und jedes hat gelogen. Eine Achse, die bei 400 beginnt, eine zweite Achse, eine Summe, die nicht sinken kann, eine Skala, die einen Knick versteckt, eine Anzahl, die eigentlich eine Volkszählung ist. Morgen werden die Eigentümer fragen, warum die Zeitung so langweilig aussieht.“ Ein Grinsen. „Sollen sie.“

**Hinweise:**

1. Idas Zettel klebt am Steuerpult der Maschine. Jede Zahl, nach der er fragt, steht in der Auflösung einer korrigierten Seite.
2. Seite 3 hat 34-fach übertrieben, die Algen verdoppeln sich jetzt alle 5 Tage, und die Abgabe war 2021 fällig für eine Überprüfung.

## Hinweise im Raum

### 🔎 Der Andruck von Seite 3

*Gebraucht von: 3. Der Grafiktisch*

> Der Andruck von Seite 3, an die Pinnwand über dem Leuchttisch geheftet, Rotstift an den Rändern. Das Balkendiagramm: **EINBRÜCHE 2023 / 2024**. Seine y-Achse ist beschriftet mit 400, 410, 420, 430, 440. Der Balken für 2023 endet etwas über 410, der für 2024 etwas über 430.
>
> Jemand hat die 400 rot eingekreist.

### 🔎 FitFabriks Geschäftsbericht

*Gebraucht von: 5. Der Anzeigenschreibtisch*

> Eine Hochglanzbroschüre auf dem Anzeigenschreibtisch, auf dem Titel eine lächelnde Frau an einem Rudergerät: **FitFabrik · Geschäftsbericht 2023**.
>
> Seite 2, der Brief des Gründers: „Als 2023 begann, trainierten **2.860 Mitglieder** in unseren drei Studios. Jedes von ihnen gehört zur FitFabrik-Familie.“

### 🔎 Das Statistische Jahrbuch

*Gebraucht von: 4. Der Gesundheitsschreibtisch*

> **Statistisches Jahrbuch Fennhaven 2025**, ein dickes blaues Taschenbuch in einem Regal im Archiv, ein Lesezeichen auf Seite 12.
>
> Einwohner nach Stadtteil, 31. Dezember 2024:
> Altstadt 9.600
> Neustadt 48.200
> Hafen 31.500
> Nordkai 14.100
> Lindenhof 22.800
> Fennhaven 126.200

### 🔎 Das Ratsprotokoll

*Gebraucht von: 2. Der Laptop der Rathausreporterin*

> Eine Mappe im grauen Aktenschrank: Protokoll des Stadtrats vom 12. März 2015, Punkt 7, die neue Hafenabgabe.
>
> „Beschlossen: Die Hafenabgabe ist im ersten Jahr zu überprüfen, in dem die Hafenkosten, indexiert auf 2015 = 100, um **25 Punkte** oder mehr über den ebenso indexierten Einnahmen der Abgabe liegen.“
>
> Mit Bleistift am Rand: „Hat das seitdem mal jemand geprüft?“

### 🔎 Das Logbuch des Hafenmeisters

*Gebraucht von: 1. Der Wissenschaftsschreibtisch*

> Ein in grünes Leinen gebundenes Logbuch, an den Wissenschaftsschreibtisch ausgeliehen, aufgeschlagen beim Mai 2025. Die meisten Einträge sind Schiffe und Gezeiten. Einer ist unterstrichen:
>
> „19. Mai, 06:00. Kupfersulfat-Dosierung im Innenbecken begonnen, wie mit dem Labor abgesprochen. Wasser grün wie Erbsensuppe.“

### 🔎 Idas Zettel

*Gebraucht von: 6. Die Druckmaschine*

> Ein Blatt aus einem Reporterblock, ans Steuerpult der Maschine geklebt:
>
> „Die Maschine läuft, wenn die Korrekturen drin sind. Freigabecode: wie viel Mal das Diagramm auf Seite 3 die Veränderung übertreibt, dann wie viele Tage die Algen jetzt brauchen, um sich zu verdoppeln, dann die letzten beiden Ziffern des Jahres, in dem die Hafenabgabe hätte überprüft werden müssen.
> — Ida“

## Handbuch im Raum: 📖 Das Stilbuch des Herald

**Diagramme zeichnen:** `show_bars(s, ylim=(lo, hi))`, `show_plot(a, b, logy=True, secondary_y=["b"])`, `Lie factor`

**Zählen:** [`pd.to_datetime(s, format="%d.%m.%Y")`](https://pandas.pydata.org/docs/reference/api/pandas.to_datetime.html), [`df.groupby(key).size()`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.groupby.html), [`s.value_counts()`](https://pandas.pydata.org/docs/reference/api/pandas.Series.value_counts.html), [`pd.Series({"a": 1, "b": 2})`](https://pandas.pydata.org/docs/user_guide/dsintro.html), [`s.idxmax()`](https://pandas.pydata.org/docs/reference/api/pandas.Series.idxmax.html)

**Summen und Vergleiche:** [`s.cumsum()`](https://pandas.pydata.org/docs/reference/api/pandas.Series.cumsum.html), [`s.iloc[-1]`](https://pandas.pydata.org/docs/reference/api/pandas.Series.iloc.html), [`df / df.loc[base] * 100`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.loc.html)

**Wachstum:** [`np.log2(x)`](https://numpy.org/doc/stable/reference/generated/numpy.log2.html), [`np.polyfit(x, y, 1)`](https://numpy.org/doc/stable/reference/generated/numpy.polyfit.html), [`(index - index[0]).days`](https://pandas.pydata.org/docs/reference/api/pandas.DatetimeIndex.html)
