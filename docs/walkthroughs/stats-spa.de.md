# Die Wunderquelle: Lösungsweg

<!-- Erzeugt mit `npm run walkthrough` aus dem Raum-Manifest und seinen Referenzlösungen. Nicht von Hand bearbeiten. -->

## Geschichte

> Bad Brunnfeld, ein Kurort in den Hügeln, 22 Uhr. Seit hundert Jahren verkauft das Kurhaus seine Elisenquelle als Mittel gegen Kopfschmerzen, und seine Wände hängen voller Beweise: ein Plakat in der Trinkhalle, Dankesbriefe im Foyer, eine Studie des Kurarztes, ein Laborbericht und die Zahlen der Stadt selbst.
>
> Das Verbrauchermagazin Klartext hat einen Artikel geschrieben, „Wunderwasser?“, und um 6:00 geht er in Druck. Redakteurin Mira Sander schickt euch, ihre Faktenprüfer, für die Nacht hinein: Prüft jede Behauptung an diesen Wänden an den eigenen Unterlagen des Kurhauses und füllt den Faktenkasten aus. Der Nachtportier hat euch eingelassen und hinter euch abgeschlossen. Er öffnet erst, wenn der Faktenkasten an die Druckerei durchtelefoniert ist.
>
> Dieser Raum lädt Python mit pandas und scipy: Das erste Rätsel, das ihr öffnet, braucht einen Moment.

## Überblick

| # | Station | Übt | Braucht |
|---|---|---|---|
| 1 | Das Plakat in der Trinkhalle | Confounding: eine dritte Größe hinter Behandlung und Ergebnis, Schichten mit pd.cut und groupby, ein gewichteter Mittelwert der Unterschiede innerhalb der Gruppen | 🔎 Die Aufnahmetafel des Kurarztes |
| 2 | Die Dankeswand | Survivorship Bias: ein Anteil, der nur unter denen gezählt wird, die bis zum Ende geblieben sind, Dauern aus Datumsangaben mit pd.to_datetime und .dt.days | 🔎 Die Kurkarte |
| 3 | Der Aktenschrank des Direktors | Selection Bias in einer Umfrage: Rücklaufquoten, die von der Antwort abhängen, ein Left-Merge mit notna, die Antworten auf die ganze Gästeschaft zurückgewichten | 2. Die Dankeswand (sein Ergebnis), 🔒 2. Die Dankeswand |
| 4 | Dr. Albrechts Studie | Regression zur Mitte: Patienten, die in ihrem schlimmsten Monat aufgenommen werden, ein Vorher-nachher-Vergleich gegen eine Kontrollgruppe ohne Behandlung, ein Welch-t-Test auf die Veränderungen | 1. Das Plakat in der Trinkhalle (sein Ergebnis), 🔒 1. Das Plakat in der Trinkhalle, 🔎 Der Aushang an der Badehallentür |
| 5 | Das Labor des Kurhauses | Multiples Testen und p-Hacking: zwanzig t-Tests in einer Schleife, wie viele Fehlalarme zu erwarten sind, die Bonferroni-Korrektur und adjustierte p-Werte | 🔎 Die Studienregistrierung |
| 6 | Die Kurverwaltung | Differenz-von-Differenzen: eine Vorher-nachher-Änderung gemessen an einem Vergleichsort ohne Behandlung, parallele Trends im Diagramm geprüft, groupby und unstack | 5. Das Labor des Kurhauses (sein Ergebnis), 🔒 5. Das Labor des Kurhauses, 🔎 Der Zeitungsausschnitt |
| 7 | Das Telefon des Nachtportiers (Abschluss-Schloss) | Die Prüfungen der Nacht zusammenführen: die ehrlichen Zahlen hinter vier Behauptungen des Kurhauses | 2. Die Dankeswand (sein Ergebnis), 3. Der Aktenschrank des Direktors (sein Ergebnis), 4. Dr. Albrechts Studie (sein Ergebnis), 6. Die Kurverwaltung (sein Ergebnis), 🔎 Miras Faktenkasten |

**Abschluss-Code:** `64 62 42 31`

## Stationen

### 1. Das Plakat in der Trinkhalle

**Übt:** Confounding: eine dritte Größe hinter Behandlung und Ergebnis, Schichten mit pd.cut und groupby, ein gewichteter Mittelwert der Unterschiede innerhalb der Gruppen  
**Braucht:** 🔎 Die Aufnahmetafel des Kurarztes  
**Daten:** [pump_room.py](../../content/rooms/stats-spa/data/pump_room.py)

**Aufgabe:**

> Ein Plakat auf einer Messingstaffelei neben dem Brunnen: **Trinkt einen Liter Elisenwasser am Tag: 40 % weniger Kopfschmerztage!** Die Trinkhalle zählt jeden Becher mit Wertmarken, und jeder Gast führt ein Kopfschmerztagebuch. Liegt es am Wasser?
>
> `guests` enthält jeden Gast der Saison 2025: Alter, Geschlecht, die Liter Elisenwasser pro Tag und die Kopfschmerztage während des dreiwöchigen Aufenthalts.
>
> 1. Unterscheiden sich die Viel-Trinker (mindestens 1 Liter am Tag) und die anderen in mehr als dem Wasser? Speichert den Anteil der Gäste ab 60 unter den Viel-Trinkern als `old_heavy` und unter den anderen als `old_light`.
> 2. Speichert den Unterschied der mittleren Kopfschmerztage über alle Gäste, Viel-Trinker minus die anderen, als `pooled_diff`.
> 3. Vergleicht Gleiches mit Gleichem: denselben Unterschied innerhalb jeder Altersgruppe des Kurarztes, die jüngste zuerst, als Liste `band_diffs`. Mittelt sie dann, jede Gruppe gewichtet mit der Zahl ihrer Gäste, als `adjusted_diff`.
> 4. Liegt der Unterschied auf dem Plakat an etwas anderem als dem Wasser? `confounded` (`True` oder `False`).

<details><summary>Startcode</summary>

```python
import pandas as pd
from helpers import show_scatter

print(guests.head())

heavy = guests.litres >= 1   # True für Gäste, die mindestens einen Liter am Tag trinken

old_heavy = None       # Anteil der Gäste ab 60 unter den Viel-Trinkern
old_light = None       # ... unter den anderen
pooled_diff = None     # mittlere Kopfschmerztage: Viel-Trinker minus die anderen, alle Gäste
band_diffs = None      # derselbe Unterschied in jeder Altersgruppe, die jüngste zuerst
adjusted_diff = None   # band_diffs gemittelt, jede Gruppe gewichtet mit der Zahl ihrer Gäste
confounded = None      # True oder False

# show_scatter(guests.age, guests.litres, xlabel="Alter", ylabel="Liter am Tag")
```

</details>

**Musterlösung:**

```python
import pandas as pd
from helpers import show_scatter

heavy = guests.litres >= 1
old = guests.age >= 60
old_heavy = old[heavy].mean()
old_light = old[~heavy].mean()
pooled_diff = guests[heavy].headache_days.mean() - guests[~heavy].headache_days.mean()
print("poster:", round(1 - guests[heavy].headache_days.mean() / guests[~heavy].headache_days.mean(), 3))

# the spa doctor's age bands: under 40, 40 to 59, 60 and over
bands = pd.cut(guests.age, [0, 39, 59, 120], labels=["under 40", "40-59", "60+"])
table = guests.groupby([bands, heavy], observed=True).headache_days.mean().unstack()
print(table.round(2))
d = table[True] - table[False]
band_diffs = list(d)
sizes = bands.value_counts().sort_index()
adjusted_diff = (d * sizes).sum() / sizes.sum()
confounded = True
print(round(old_heavy, 3), round(old_light, 3), round(pooled_diff, 2), [round(x, 2) for x in band_diffs], round(adjusted_diff, 2))
show_scatter(guests.age, guests.litres, c=bands.astype(str), xlabel="age", ylabel="litres a day")
```

**Geprüftes Ergebnis** (`_poster_check(old_heavy, old_light, pooled_diff, band_diffs, adjusted_diff, confounded)`):

```json
"approved"
```

**Zeigt nach dem Lösen:**

> **71** von 100 Viel-Trinkern sind 60 oder älter, gegenüber 9 von 100 bei den anderen. Über alle Gäste hatten die Viel-Trinker 3,3 Kopfschmerztage und die anderen 5,4: die 40 % des Plakats. Aber innerhalb jeder Altersgruppe schrumpft der Unterschied auf 0,04 bis 0,15 Tage, im Mittel 0,09, weit weniger als ein Tag in drei Wochen. Ältere Gäste trinken mehr, weil der Arzt es verordnet, und sie haben weniger Kopfschmerzen, weil Migräne mit dem Alter nachlässt. Das Alter ist der Confounder, und das Wasser bekommt den Ruhm.

**Hinweise:**

1. Die Aufnahmetafel des Kurarztes hängt an der Wand der Trinkhalle, nahe beim Brunnen: Auf ihr stehen die Altersgruppen. `guests[heavy]` und `guests[~heavy]` teilen die Gäste auf, und `(guests.age >= 60)[heavy].mean()` ist ein Anteil.
2. `bands = pd.cut(guests.age, [0, 39, 59, 120])` sortiert die Alter in Gruppen (jede Gruppe schließt ihren rechten Rand ein). `guests.groupby([bands, heavy], observed=True).headache_days.mean().unstack()` gibt eine Zeile pro Gruppe und eine Spalte pro Trinkgruppe; zieht die Spalten voneinander ab.
3. `d = table[True] - table[False]`, `band_diffs = list(d)`, `sizes = bands.value_counts().sort_index()`, `adjusted_diff = (d * sizes).sum() / sizes.sum()`: etwa −0,09 Tage statt −2,17. Also `confounded = True`.

### 2. Die Dankeswand

**Übt:** Survivorship Bias: ein Anteil, der nur unter denen gezählt wird, die bis zum Ende geblieben sind, Dauern aus Datumsangaben mit pd.to_datetime und .dt.days  
**Braucht:** 🔎 Die Kurkarte  
**Daten:** [guestbook.py](../../content/rooms/stats-spa/data/guestbook.py)

**Aufgabe:**

> Die lange Wand im Foyer hängt voller gerahmter Dankesbriefe („Ich kam mit Migräne und ging als neuer Mensch!“), und darunter hängt eine Messingtafel: **92 % unserer Gäste verlassen uns mit besserem Befinden.** An der Rezeption kreuzt jeder abreisende Gast auf einer Karte an: „Ich fühle mich besser als bei meiner Ankunft.“ Wer hat es an diese Wand geschafft, und wer nicht?
>
> `stays` enthält jeden Gast, der in der Saison 2025 eingecheckt hat: An- und Abreisedatum und was er auf der Abreisekarte angekreuzt hat.
>
> 1. Bildet die Tafel nach: Findet die Gäste, unter denen sich genau der Anteil der Tafel besser fühlte, und speichert diesen Anteil als `plaque_share`.
> 2. Speichert den Anteil unter allen, die eingecheckt haben, als `true_share`.
> 3. Speichert, wie viele Gäste abgereist sind, bevor eine volle Kur vorbei war, als `left_early`.

<details><summary>Startcode</summary>

```python
import pandas as pd

print(stays.head())

plaque_share = None   # die 92 % der Tafel, nachgerechnet
true_share = None     # der Anteil unter allen, die eingecheckt haben
left_early = None     # Gäste, die vor dem Ende einer vollen Kur abgereist sind
```

</details>

**Musterlösung:**

```python
import pandas as pd

nights = (pd.to_datetime(stays.check_out) - pd.to_datetime(stays.check_in)).dt.days
full = nights >= 21   # a full cure is 21 nights (the cure card)
better = stays.better == "yes"
plaque_share = better[full].mean()
true_share = better.mean()
left_early = int((~full).sum())
print(round(plaque_share, 3), round(true_share, 3), left_early, round(better[~full].mean(), 3))
```

**Geprüftes Ergebnis** (`_wall_check(plaque_share, true_share, left_early)`):

```json
"approved"
```

**Zeigt nach dem Lösen:**

> Die Tafel zählt nur die Gäste, die die vollen 21 Nächte geblieben sind, und 92 % von ihnen fühlten sich besser. Aber **179** der 520 Gäste sind früher abgereist, und nur 1 von 10 von ihnen fühlte sich besser: Die meisten gingen, weil die Kur nicht half. Keiner von ihnen hat einen Brief für die Wand geschrieben. Von allen, die eingecheckt haben, fühlten sich **64** von 100 bei der Abreise besser. Das ist Survivorship Bias: Die Wand zeigt nur die, die bis zum Ende durchgehalten haben.

**Hinweise:**

1. Die gerahmte Kurkarte im Foyer sagt, wie lang eine volle Kur ist. Die Daten sind Text: `pd.to_datetime(stays.check_in)` macht Datumswerte daraus, die Differenz zweier Datumsspalten gibt Dauern, und `.dt.days` macht Nächte daraus.
2. `nights = (pd.to_datetime(stays.check_out) - pd.to_datetime(stays.check_in)).dt.days`, `full = nights >= 21`, `better = stays.better == "yes"`. Der `.mean()` einer True/False-Maske ist ein Anteil.
3. `plaque_share = better[full].mean()` (0,92), `true_share = better.mean()` (0,64), `left_early = int((~full).sum())` (179).

### 3. Der Aktenschrank des Direktors

**Übt:** Selection Bias in einer Umfrage: Rücklaufquoten, die von der Antwort abhängen, ein Left-Merge mit notna, die Antworten auf die ganze Gästeschaft zurückgewichten  
**Braucht:** 2. Die Dankeswand (sein Ergebnis), 🔒 2. Die Dankeswand  
**Daten:** [guestbook.py](../../content/rooms/stats-spa/data/guestbook.py)

**Zahlenschloss** (öffnet mit `179`):

> Der Aktenschrank hat ein dreistelliges Zahlenschloss. Innen am Griff klebt ein Zettel in der Handschrift der Sekretärin: „Code = wie viele Gäste abgereist sind, bevor ihre Kur vorbei war.“

**Aufgabe:**

> Im Aktenschrank von Direktor Wendel liegen die Nachbefragung des Kurhauses und die Broschüre, die darauf aufbaut: **Sechs Monate später haben 3 von 4 unserer Gäste weniger Kopfschmerzen.** Sechs Monate nach ihrem Aufenthalt hat das Kurhaus jedem Gast von 2025 den Fragebogen geschickt. Spricht die Broschüre für alle Gäste?
>
> `stays` ist die Gästeliste der Rezeption, mit der Abreisekarte jedes Gastes; `replies` enthält eine Zeile pro Gast, der den Fragebogen zurückgeschickt hat.
>
> 1. Rechnet den Anteil der Broschüre nach: `brochure_share`.
> 2. Wer hat geantwortet? Speichert den Anteil der Gäste, die den Fragebogen zurückgeschickt haben, unter denen, die auf der Abreisekarte „besser“ angekreuzt haben, als `rate_better`, und unter den anderen als `rate_not_better`.
> 3. Nehmt an, dass innerhalb jeder Gruppe der Abreisekarte die Gäste, die geantwortet haben, so sind wie die, die es nicht taten. Schätzt den Anteil aller Gäste mit weniger Kopfschmerzen als `corrected_share`.

<details><summary>Startcode</summary>

```python
import pandas as pd

print(replies.head())

brochure_share = None    # die 3 von 4 der Broschüre
rate_better = None       # Anteil, der geantwortet hat, unter Gästen, die sich bei der Abreise besser fühlten
rate_not_better = None   # ... unter den anderen
corrected_share = None   # geschätzter Anteil aller Gäste mit weniger Kopfschmerzen
```

</details>

**Musterlösung:**

```python
import pandas as pd

merged = stays.merge(replies, on="guest", how="left")
answered = merged.fewer_headaches.notna()
brochure_share = (replies.fewer_headaches == "yes").mean()
rate_better = answered[merged.better == "yes"].mean()
rate_not_better = answered[merged.better == "no"].mean()
share = merged[answered].groupby("better").fewer_headaches.apply(lambda s: (s == "yes").mean())
weight = merged.better.value_counts(normalize=True)
corrected_share = (share * weight).sum()
print(share.round(3))
print(round(brochure_share, 3), round(rate_better, 3), round(rate_not_better, 3), round(corrected_share, 3))
```

**Geprüftes Ergebnis** (`_survey_check(brochure_share, rate_better, rate_not_better, corrected_share)`):

```json
"approved"
```

**Zeigt nach dem Lösen:**

> 64 von 100 Gästen, die sich bei der Abreise besser fühlten, haben den Fragebogen zurückgeschickt, aber nur 13 von 100 der anderen: Die Zufriedenen haben geantwortet, die Enttäuschten haben den Brief weggeworfen. Innerhalb der beiden Gruppen melden 80 % und 29 % der Antworten weniger Kopfschmerzen. Auf alle 520 Gäste zurückgewichtet haben sechs Monate später etwa **62** von 100 weniger Kopfschmerzen, nicht 3 von 4. Das ist Selection Bias: Ob jemand antwortet, hängt von der Antwort ab. (Und ohne Vergleichsgruppe sagen auch 62 % nichts über das Wasser.)

**Hinweise:**

1. Verbindet die Antworten mit der Gästeliste: `stays.merge(replies, on="guest", how="left")` behält jeden Gast, und wer nicht geantwortet hat, bekommt NaN in `fewer_headaches`; `.notna()` markiert, wer geantwortet hat.
2. `answered = merged.fewer_headaches.notna()`, dann `answered[merged.better == "yes"].mean()`. Für die Schätzung nehmt den Anteil von `"yes"` unter den Antworten jeder Gruppe der Abreisekarte, gewichtet mit dem Anteil der Gruppe an allen Gästen: `merged.better.value_counts(normalize=True)`.
3. `share = merged[answered].groupby("better").fewer_headaches.apply(lambda s: (s == "yes").mean())`, dann `corrected_share = (share * merged.better.value_counts(normalize=True)).sum()`: etwa 0,62 statt 0,75.

### 4. Dr. Albrechts Studie

**Übt:** Regression zur Mitte: Patienten, die in ihrem schlimmsten Monat aufgenommen werden, ein Vorher-nachher-Vergleich gegen eine Kontrollgruppe ohne Behandlung, ein Welch-t-Test auf die Veränderungen  
**Braucht:** 1. Das Plakat in der Trinkhalle (sein Ergebnis), 🔒 1. Das Plakat in der Trinkhalle, 🔎 Der Aushang an der Badehallentür  
**Daten:** [diaries.py](../../content/rooms/stats-spa/data/diaries.py)

**Zahlenschloss** (öffnet mit `71`):

> Der Schrank hat ein zweistelliges Drehschloss. In seinem Rahmen steckt Dr. Albrechts Karte: „Code = wie viele von 100 Viel-Trinkern des Plakats 60 oder älter sind.“

**Aufgabe:**

> Über Dr. Albrechts Schrank in der Badehalle hängt eine gerahmte Studie: **Klinisch beobachtet: Nach einer Kur in Bad Brunnfeld fallen die Kopfschmerztage von 8,6 auf 5,1 im Monat (−41 %).** Im Schrank liegen die Tagebücher, auf denen sie beruht. Hat die Kur das bewirkt?
>
> `diaries` enthält jeden Gast, der 2025 eine Kur gebucht hat: den Tag, an dem die Kur beginnen sollte, dann die Kopfschmerztage in einem gewöhnlichen Monat des Vorjahres, im Monat der Buchung und im dritten Monat nach Kurbeginn.
>
> 1. Speichert den Mittelwert von `usual` über die Gäste, die ihre Kur hatten, als `usual`.
> 2. Nicht jede gebuchte Kur hat stattgefunden. Speichert den mittleren Rückgang (booked minus after) der Gäste, die ihre Kur hatten, als `cure_drop`, und den der Gäste, deren Kur ausfiel, als `cancelled_drop`.
> 3. Speichert `effect = cure_drop - cancelled_drop` und als `p_value` den p-Wert eines Zweistichproben-t-Tests, der die Rückgänge der beiden Gruppen vergleicht.
> 4. Senkt die Kur die Kopfschmerztage? `water_works` (`True` oder `False`).

<details><summary>Startcode</summary>

```python
import pandas as pd
from scipy import stats

print(diaries.head())

usual = None            # ein gewöhnlicher Monat, für die Gäste, die ihre Kur hatten
cure_drop = None        # Mittelwert von booked - after, Gäste mit Kur
cancelled_drop = None   # dasselbe, Gäste, deren Kur ausfiel
effect = None           # cure_drop - cancelled_drop
p_value = None          # t-Test: die Rückgänge der beiden Gruppen
water_works = None      # True oder False
```

</details>

**Musterlösung:**

```python
import pandas as pd
from scipy import stats

# the bath hall was closed from 3 February to 30 March 2025: those cures were cancelled
cancelled = pd.to_datetime(diaries.cure_start).between("2025-02-03", "2025-03-30")
cure, ctrl = diaries[~cancelled], diaries[cancelled]
usual = cure.usual.mean()
cure_drops = cure.booked - cure.after
ctrl_drops = ctrl.booked - ctrl.after
cure_drop = cure_drops.mean()
cancelled_drop = ctrl_drops.mean()
effect = cure_drop - cancelled_drop
p_value = stats.ttest_ind(cure_drops, ctrl_drops, equal_var=False).pvalue
water_works = False
print(round(cure.booked.mean(), 2), round(cure.after.mean(), 2), round(usual, 2))
print(round(ctrl.booked.mean(), 2), round(ctrl.after.mean(), 2), round(1 - ctrl.after.mean() / ctrl.booked.mean(), 3))
print(round(cure_drop, 2), round(cancelled_drop, 2), round(effect, 2), round(p_value, 2))
```

**Geprüftes Ergebnis** (`_diaries_check(usual, cure_drop, cancelled_drop, effect, p_value, water_works)`):

```json
"approved"
```

**Zeigt nach dem Lösen:**

> Gäste buchen eine Kur in ihrem schlimmsten Monat: 8,6 Kopfschmerztage, wo ein gewöhnlicher Monat ihnen 4,6 bringt. Drei Monate später sind sie wieder nahe bei ihrem gewöhnlichen Wert, mit oder ohne Kur. Die 64 Gäste, deren Kur wegen des Rohrbruchs ausfiel, gingen von 8,4 auf 4,9 Kopfschmerztage zurück, um **42 %**, ohne ein einziges Glas Elisenwasser. Die Rückgänge der beiden Gruppen unterscheiden sich um 0,03 Tage (p = 0,94). Das ist Regression zur Mitte: Auf einen extremen Monat folgt ein gewöhnlicherer, egal was man dazwischen tut, und nur eine Kontrollgruppe zeigt das.

**Hinweise:**

1. Ein Aushang an der Tür der Badehalle sagt, welche Kuren nie stattgefunden haben. `pd.to_datetime(diaries.cure_start).between(erster, letzter)` markiert die Daten in einem Zeitraum, beide Enden eingeschlossen.
2. Vergleicht den Buchungsmonat mit `usual`: Gäste buchen, wenn ihre Kopfschmerzen am schlimmsten sind. Die Rückgänge sind `cure.booked - cure.after`, und `stats.ttest_ind(drops_a, drops_b, equal_var=False).pvalue` vergleicht sie.
3. `cancelled = pd.to_datetime(diaries.cure_start).between("2025-02-03", "2025-03-30")`. Dann `cure_drop` ≈ 3,56, `cancelled_drop` ≈ 3,53, `effect` ≈ 0,03, p ≈ 0,94 und `water_works = False`.

### 5. Das Labor des Kurhauses

**Übt:** Multiples Testen und p-Hacking: zwanzig t-Tests in einer Schleife, wie viele Fehlalarme zu erwarten sind, die Bonferroni-Korrektur und adjustierte p-Werte  
**Braucht:** 🔎 Die Studienregistrierung  
**Daten:** [lab.py](../../content/rooms/stats-spa/data/lab.py)

**Aufgabe:**

> Auf der Laborbank liegt ein Hochglanz-Faltblatt: **Klinisch bewiesen: Elisenwasser lindert Kopfschmerzen (p = 0,037)!** Die Studie dahinter war sauber gemacht: 120 Gäste haben gelost, ob sie drei Wochen lang Elisenwasser oder einfaches Leitungswasser trinken, aus identischen Flaschen, und am Ende 20 Beschwerden bewertet. Kopfschmerz ist eine der 20. Kann das Ergebnis des Faltblatts Zufall sein?
>
> `study` enthält eine Zeile pro Gast: das Wasser, das er getrunken hat, dann eine Bewertung von 0 (keine) bis 10 (sehr schlimm) für jede Beschwerde.
>
> 1. Vergleicht für jede Beschwerde die Elisen-Gruppe mit der Leitungswasser-Gruppe und speichert die 20 p-Werte in `p_values`, mit der Beschwerde als Schlüssel (ein dict oder eine Series).
> 2. Speichert, wie viele davon beim registrierten Niveau der Studie signifikant aussehen, als `n_raw`.
> 3. Korrigiert dafür, dass 20 Tests gelaufen sind (Bonferroni): Speichert das Niveau, das jeder einzelne Test unterbieten muss, als `alpha_corrected` und wie viele p-Werte darunter liegen als `n_corrected`.
> 4. Speichert den p-Wert für Kopfschmerz nach der Korrektur (mal die Zahl der Tests, höchstens 1) als `headache_adjusted`.

<details><summary>Startcode</summary>

```python
from scipy import stats

print(study.head())
complaints = list(study.columns[2:])   # die 20 Beschwerden

p_values = None           # ein p-Wert pro Beschwerde
n_raw = None              # wie viele beim registrierten Niveau signifikant aussehen
alpha_corrected = None    # das Niveau, das jeder einzelne Test nach der Korrektur unterbieten muss
n_corrected = None        # wie viele p-Werte darunter liegen
headache_adjusted = None  # der p-Wert für Kopfschmerz, korrigiert
```

</details>

**Musterlösung:**

```python
from scipy import stats

complaints = list(study.columns[2:])
elisa = study[study.water == "elisa"]
tap = study[study.water == "tap"]
p_values = {c: stats.ttest_ind(elisa[c], tap[c], equal_var=False).pvalue for c in complaints}
alpha = 0.05   # for the study as a whole (the registration)
n_raw = sum(p < alpha for p in p_values.values())
alpha_corrected = alpha / len(complaints)
n_corrected = sum(p < alpha_corrected for p in p_values.values())
headache_adjusted = min(1, p_values["headache"] * len(complaints))
print({c: round(p, 4) for c, p in p_values.items() if p < alpha})
print(n_raw, alpha_corrected, n_corrected, round(headache_adjusted, 2), round(p_values["back_pain"], 2))
```

**Geprüftes Ergebnis** (`_lab_check(p_values, n_raw, alpha_corrected, n_corrected, headache_adjusted)`):

```json
"approved"
```

**Zeigt nach dem Lösen:**

> Drei Beschwerden sehen bei 0,05 signifikant aus: Muskelkrämpfe (p = 0,019), Kopfschmerz (0,037) und Müdigkeit (0,047). Bei 20 Tests sind ein oder zwei solche Ergebnisse allein durch Zufall zu erwarten. Die Frage, die die Studie registriert hatte, Rückenschmerzen, bekam p = 0,40. Nach der Korrektur muss jeder einzelne Test 0,0025 unterbieten, und keiner schafft es: Der korrigierte p-Wert für Kopfschmerz ist **0,73**. Das Faltblatt hat die schönste von zwanzig Ziehungen ausgesucht.

**Hinweise:**

1. Die Registrierung der Studie hängt gerahmt an der Laborwand: Sie legt das Signifikanzniveau für die ganze Studie und den Test fest. Eine Schleife oder eine dict-Comprehension macht einen t-Test pro Spalte: `stats.ttest_ind(elisa[c], tap[c], equal_var=False).pvalue`.
2. Bei 20 Tests zu je 0,05 sieht etwa einer zufällig signifikant aus, auch wenn nichts wirkt. Bonferroni testet jeden einzelnen bei α geteilt durch die Zahl der Tests.
3. `p_values = {c: stats.ttest_ind(elisa[c], tap[c], equal_var=False).pvalue for c in complaints}`, `n_raw = sum(p < 0.05 for p in p_values.values())` (3), `alpha_corrected = 0.05 / 20`, `n_corrected` ist 0, und `headache_adjusted = min(1, p_values["headache"] * 20)` (0,73).

### 6. Die Kurverwaltung

**Übt:** Differenz-von-Differenzen: eine Vorher-nachher-Änderung gemessen an einem Vergleichsort ohne Behandlung, parallele Trends im Diagramm geprüft, groupby und unstack  
**Braucht:** 5. Das Labor des Kurhauses (sein Ergebnis), 🔒 5. Das Labor des Kurhauses, 🔎 Der Zeitungsausschnitt  
**Daten:** [pharmacies.py](../../content/rooms/stats-spa/data/pharmacies.py)

**Zahlenschloss** (öffnet mit `73`):

> Die Akte liegt in einem Schrank mit zweistelligem Schloss. Mit Bleistift auf den Rahmen geschrieben: „Code = der p-Wert des Labors für Kopfschmerz, korrigiert für alle seine Tests, in Hundertsteln.“

**Aufgabe:**

> Das Büro der Kurverwaltung. An der Wand hängt das Diagramm, auf das der Direktor am stolzesten ist: **Seit Elisenwasser aus Brunnfelds Hähnen fließt, kauft die Stadt 30 % weniger Kopfschmerztabletten!** In der Akte darunter stehen die monatlichen Verkäufe der Apotheken von Brunnfeld und von Talheim, dem nächsten Ort talabwärts. War es das Wasser?
>
> `sales` enthält die verkauften Packungen Kopfschmerztabletten pro Monat und 1.000 Einwohner, nach Ort, von Juli 2022 bis Juni 2025.
>
> 1. Speichert für jeden Ort die Änderung der mittleren Packungen pro Monat von den zwölf Monaten vor der Umstellung zu den zwölf Monaten ab ihr, in Prozent: `brunnfeld_change` und `talheim_change`.
> 2. Speichert die Differenz der Differenzen, Brunnfelds Änderung minus die Änderung in Talheim in Packungen pro 1.000 Einwohner und Monat, als `did`.
> 3. Hat das Wasser Brunnfelds Verkäufe gesenkt? `water_works` (`True` oder `False`).

<details><summary>Startcode</summary>

```python
import pandas as pd
from helpers import show_plot

print(sales.head())

brunnfeld_change = None   # prozentuale Änderung des Monatsmittels, Brunnfeld
talheim_change = None     # dasselbe für Talheim
did = None                # Differenz der Differenzen, Packungen pro 1.000 und Monat
water_works = None        # True oder False

# by_town = sales.pivot(index="month", columns="town", values="packs")
# show_plot(by_town["Brunnfeld"], by_town["Talheim"], labels=["Brunnfeld", "Talheim"])
```

</details>

**Musterlösung:**

```python
import numpy as np
import pandas as pd
from helpers import show_plot

# Elisa water in every tap since 1 July 2024 (the clipping): twelve months before, twelve from it
s = sales[sales.month >= "2023-07"].copy()
s["period"] = np.where(s.month >= "2024-07", "after", "before")
m = s.groupby(["town", "period"]).packs.mean().unstack()
change = (m["after"] / m["before"] - 1) * 100
brunnfeld_change = change["Brunnfeld"]
talheim_change = change["Talheim"]
did = (m.loc["Brunnfeld", "after"] - m.loc["Brunnfeld", "before"]) - (m.loc["Talheim", "after"] - m.loc["Talheim", "before"])
water_works = False
print(m.round(1))
print(round(brunnfeld_change, 1), round(talheim_change, 1), round(did, 2))
by_town = sales.pivot(index="month", columns="town", values="packs")
show_plot(by_town["Brunnfeld"], by_town["Talheim"], labels=["Brunnfeld", "Talheim"], title="Headache tablets per 1,000 residents")
```

**Geprüftes Ergebnis** (`_towns_check(brunnfeld_change, talheim_change, did, water_works)`):

```json
"approved"
```

**Zeigt nach dem Lösen:**

> Brunnfelds Verkäufe fielen von 102,7 auf 71,9 Packungen im Monat, um 30 %, genau wie das Diagramm sagt. Aber Talheim, das nie einen Tropfen Elisenwasser bekam, fiel von 99,9 auf 68,8, um **31 %**. In jenem Sommer hat sich im ganzen Tal etwas geändert. Die Differenz der Differenzen ist +0,2 Packungen im Monat: Das Wasser hat keinen Unterschied gemacht. Vor der Umstellung stiegen und fielen beide Orte Monat für Monat gemeinsam, Talheim ist also ein fairer Ersatz dafür, was Brunnfeld ohne das Wasser getan hätte.

**Hinweise:**

1. Ein Zeitungsausschnitt an der Bürowand sagt, wann das Wasser umgestellt wurde. Die Monate sind Text wie `"2024-07"`, und solche Texte vergleichen sich in Datumsreihenfolge: `sales.month >= "2024-07"`.
2. Behaltet die 24 Monate um die Umstellung, markiert jeden als vorher oder nachher und rechnet `groupby(["town", "period"]).packs.mean().unstack()`. Die prozentuale Änderung ist `(after / before - 1) * 100`; die Differenz der Differenzen zieht Talheims Änderung in Packungen von der Brunnfelds ab.
3. Brunnfeld −30,0 %, Talheim −31,1 % und `did` ≈ +0,2 Packungen. Beide Orte sind gemeinsam gefallen, also `water_works = False`.

### 7. Das Telefon des Nachtportiers (Abschluss-Schloss)

**Übt:** Die Prüfungen der Nacht zusammenführen: die ehrlichen Zahlen hinter vier Behauptungen des Kurhauses  
**Braucht:** 2. Die Dankeswand (sein Ergebnis), 3. Der Aktenschrank des Direktors (sein Ergebnis), 4. Dr. Albrechts Studie (sein Ergebnis), 6. Die Kurverwaltung (sein Ergebnis), 🔎 Miras Faktenkasten

**Aufgabe:**

> Der Tisch des Nachtportiers am Ausgang, mit einem schwarzen Telefon, das direkt in der Druckerei klingelt. Der Setzer wartet auf den Faktenkasten: vier Zahlen, in der Reihenfolge des Faktenkastens, durch Leerzeichen getrennt. Sobald sie durch sind, schließt der Portier die Tür auf.

**Antwort:** `64 62 42 31`

**Zeigt nach dem Lösen:**

> Der Setzer liest die Zahlen zurück, und die Schlüssel des Portiers klappern in der Tür. Um 6:00 laufen die Druckmaschinen: **Wunderwasser? Keine Behauptung an den Wänden des Kurhauses übersteht einen fairen Vergleich.** Das Plakat hat alte mit jungen Gästen verglichen, die Dankeswand hat alle weggelassen, die aufgegeben haben, die Broschüre hat nur den Zufriedenen zugehört, der Arzt hat Gäste in ihrem schlimmsten Monat gemessen, das Labor hat einen Test aus zwanzig ausgesucht, und die Stadt hat vergessen, zum Nachbarn zu schauen. Das Wasser schmeckt angenehm. Es ist einfach Wasser.

**Hinweise:**

1. Miras Entwurf des Faktenkastens liegt auf dem Schreibtisch im Büro der Kurverwaltung. Die Zahl jeder Zeile steht fett im Ergebnis einer eurer Prüfungen.
2. Zeile 1 kommt von der Dankeswand, Zeile 2 aus dem Aktenschrank des Direktors, Zeile 3 aus Dr. Albrechts Studie und Zeile 4 aus der Kurverwaltung.
3. `64 62 42 31`

## Hinweise im Raum

### 🔎 Die Aufnahmetafel des Kurarztes

*Gebraucht von: 1. Das Plakat in der Trinkhalle*

> Eine vergilbte Tafel in einem Goldrahmen, unterschrieben **Dr. H. Albrecht, Kurarzt**:
>
> **AUFNAHME · Jeder Gast wird einer Altersgruppe zugeordnet**
> unter 40 · 40 bis 59 · 60 und älter
>
> Trinkkur: ab 60 täglich 1,5 Liter Elisenwasser, verordnet mit jeder Kur.

### 🔎 Die Kurkarte

*Gebraucht von: 2. Die Dankeswand*

> Eine Karte in goldener Schrift, gerahmt neben der Rezeption:
>
> **DIE ELISEN-KUR**
> 21 Nächte Ruhe, Bäder und Trinkkur. Nur die volle Kur bringt die volle Wirkung.
>
> Jeder Gast, der die Kur vollendet, erhält das Brunnfelder Diplom.

### 🔎 Der Aushang an der Badehallentür

*Gebraucht von: 4. Dr. Albrechts Studie*

> Ein getippter Aushang hinter Glas:
>
> **BEKANNTMACHUNG**
> Nach einem Rohrbruch bleiben die Badehalle und die Behandlungsräume vom **3. Februar bis zum 30. März 2025** geschlossen. Alle Kuren, die in dieser Zeit beginnen sollten, fallen aus und werden in den Herbst verschoben. Die Gäste werden gebeten, ihre Kopfschmerztagebücher wie gewohnt weiterzuführen.
>
> — Die Kurverwaltung

### 🔎 Die Studienregistrierung

*Gebraucht von: 5. Das Labor des Kurhauses*

> Eine Urkunde der Landesärztekammer, gerahmt an der Laborwand:
>
> **STUDIENREGISTRIERUNG Nr. 2025-114 · Kurhaus Bad Brunnfeld**
> Frage: Lindert Elisenwasser Beschwerden? Hauptzielgröße: Rückenschmerzen. Außerdem bewertet: 19 weitere Beschwerden.
> Auswertung: jede Beschwerde zwischen den beiden Gruppen mit dem Welch-t-Test verglichen, zweiseitig.
> Signifikanzniveau für die Studie als Ganzes: **α = 0,05**.

### 🔎 Der Zeitungsausschnitt

*Gebraucht von: 6. Die Kurverwaltung*

> Ein vergilbter Ausschnitt aus dem *Brunnfelder Boten*, an die Bürowand gepinnt:
>
> **Elisenwasser für alle!** Ab dem **1. Juli 2024** speist die Elisenquelle jeden Wasserhahn in Brunnfeld. „Wir werden der gesündeste Ort im Tal“, sagt Direktor Wendel. Talheim, vier Kilometer flussabwärts, bleibt bei seinem Stausee.

### 🔎 Miras Faktenkasten

*Gebraucht von: 7. Das Telefon des Nachtportiers*

> Mira Sanders Entwurf auf dem Schreibtisch, mit Bleistiftnotizen am Rand:
>
> **KLARTEXT · Wunderwasser? · Faktenkasten**
> 1. Von 100 Gästen, die eingecheckt haben, reisten __ mit besserem Befinden ab.
> 2. Sechs Monate später hatten etwa __ von 100 aller Gäste weniger Kopfschmerzen.
> 3. Gäste, deren Kur ausfiel: Kopfschmerztage trotzdem um __ % gesunken.
> 4. Talheim, ohne Elisenwasser: Verkauf von Kopfschmerztabletten ebenfalls um __ % gesunken.
>
> „Vor dem Druck ausfüllen! — M.“

## Handbuch im Raum: 📖 Der Ordner der Faktenprüfer

**Bevor ihr einem Unterschied glaubt:** `Confounding`, `Survivorship bias`, `Selection bias and reweighting`, `Regression to the mean`, `Multiple testing and Bonferroni`, `Difference in differences`

**pandas:** [`pd.cut(s, bins, labels=)`](https://pandas.pydata.org/docs/reference/api/pandas.cut.html), [`df.groupby([a, b]).col.mean().unstack()`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.groupby.html), [`s.value_counts(normalize=True)`](https://pandas.pydata.org/docs/reference/api/pandas.Series.value_counts.html), [`pd.to_datetime(s)  s.dt.days`](https://pandas.pydata.org/docs/reference/api/pandas.to_datetime.html), [`s.between(left, right)`](https://pandas.pydata.org/docs/reference/api/pandas.Series.between.html), [`df.merge(other, on=, how="left")`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.merge.html), [`s.notna()`](https://pandas.pydata.org/docs/reference/api/pandas.Series.notna.html), [`df.pivot(index=, columns=, values=)`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.pivot.html)

**scipy und Diagramme:** [`stats.ttest_ind(a, b, equal_var=False)`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html), `from helpers import show_scatter, show_plot`
