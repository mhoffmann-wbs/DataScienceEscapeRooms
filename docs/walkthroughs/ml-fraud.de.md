# Die Betrugswache: Lösungsweg

<!-- Erzeugt mit `npm run walkthrough` aus dem Raum-Manifest und seinen Referenzlösungen. Nicht von Hand bearbeiten. -->

## Geschichte

> Dienstag, 1:50 in der Nacht, die Zentrale der Sparkasse Kleeberg. Das Gebäude ist dunkel, nur in der Betrugswache leuchtet noch die Wand aus Monitoren.
>
> Letzte Woche hat ein Anbieter FraudGuard geliefert, ein Modell, das Kartenzahlungen sperrt, die es für Betrug hält. Seine Folie sagt 99 % Accuracy, und der Vorstand will es um 6:00 einschalten, wenn die Zahlungen des Morgens beginnen. Mara Feld, die die Betrugswache leitet, traut keiner Folie. Ihr Zettel auf dem Nachtschreibtisch: „Prüft es so, wie es ein Gutachter tun würde, bevor es einen einzigen Kunden sperrt. Alles, was ihr braucht, ist in diesem Gebäude.“
>
> Ihr seid die Nachtschicht. Dieser Raum lädt Python mit pandas und scikit-learn, das erste Rätsel, das ihr öffnet, braucht also einen Moment.

## Überblick

| # | Station | Übt | Braucht |
|---|---|---|---|
| 1 | Die Folie | Das Accuracy-Paradox: die Accuracy eines Modells gegen DummyClassifier bei einer seltenen Klasse, und die Betrugsfälle, die es übersieht | 🔎 Der Bericht des Anbieters |
| 2 | Die Broschüre | ROC AUC gegen Average Precision bei seltenen Positiven: roc_auc_score, average_precision_score, die Precision-Recall-Kurve und das Niveau ohne Können bei beiden | 🔎 Der Bericht des Anbieters |
| 3 | Die Revision | Cross-Validation statt einer Aufteilung: StratifiedKFold und cross_val_score mit Average Precision, die Streuung der Fold-Werte, Betrugsfälle pro Fold | 2. Die Broschüre (sein Ergebnis), 🔎 Die Prüfregel |
| 4 | Der Reklamationsschalter | Leakage über Gruppen hinweg: Kunden auf beiden Seiten einer zufälligen Aufteilung, StratifiedGroupKFold mit groups= für einen ehrlichen Wert bei unbekannten Kunden | 🔎 Die Briefe der Kunden, 🔎 Der Bericht des Anbieters, 🔎 Die Prüfregel |
| 5 | Das Callcenter | Kalibrierung: Out-of-Fold-Wahrscheinlichkeiten mit cross_val_predict, calibration_curve, warum class_weight="balanced" Wahrscheinlichkeiten aufbläht, CalibratedClassifierCV | 4. Der Reklamationsschalter (sein Ergebnis), 🔒 4. Der Reklamationsschalter, 🔎 Das Gesprächsskript, 🔎 Die Prüfregel |
| 6 | Der Schalter (Abschluss-Schloss) | Alles zusammen: ein an unbekannten Kunden geprüftes Modell, kalibrierte Wahrscheinlichkeiten, eine Schwelle aus den Kosten eines übersehenen Betrugs und eines gesperrten Kunden, Entscheidungen über neue Zahlungen | 4. Der Reklamationsschalter (sein Ergebnis), 5. Das Callcenter (sein Ergebnis), 🔒 5. Das Callcenter, 🔎 Die Preisliste, 🔎 Das Memo des Vorstands |

## Stationen

### 1. Die Folie

**Übt:** Das Accuracy-Paradox: die Accuracy eines Modells gegen DummyClassifier bei einer seltenen Klasse, und die Betrugsfälle, die es übersieht  
**Braucht:** 🔎 Der Bericht des Anbieters  
**Daten:** [payments.py](../../content/rooms/ml-fraud/data/payments.py)

**Aufgabe:**

> Der Sitzungssaal. Der Laptop des Anbieters steuert noch den Beamer, und die Folie an der Wand sagt es in meterhohen Buchstaben: **FraudGuard: 99 % Accuracy.** Der Vorstand war begeistert. Wie viel davon ist die Arbeit von FraudGuard?
>
> `payments` enthält ein Jahr Kartenzahlungen der Sparkasse, eine Zeile pro Zahlung: den Kunden (`customer`), sein Alter, seine Jahre bei der Bank und sein Kreditlimit, dann Betrag und Uhrzeit der Zahlung, ob sie online, im Ausland oder bei einem Händler war, den die Karte nie zuvor benutzt hat, ihre Entfernung von zu Hause in km, wie viele Zahlungen die Karte in den 24 Stunden davor gemacht hat, und `fraud`, 1, wenn sie sich als Betrug herausgestellt hat.
>
> 1. Teilt die Zahlungen so auf, wie der Anbieter es getan hat, und trainiert `fraudguard` auf dem Trainingsteil.
> 2. Speichert seine Accuracy auf dem Testteil als `model_acc` und die Accuracy eines Modells, das nie Betrug sagt, auf denselben Zahlungen als `baseline_acc`, beide als Anteil zwischen 0 und 1.
> 3. Speichert, wie viele Betrugsfälle im Testteil FraudGuard durchgelassen hat, als `missed`.

<details><summary>Startcode</summary>

```python
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

print(payments.head())

X = payments.drop(columns=["customer", "fraud"])
y = payments["fraud"]

# FraudGuard, so wie der Anbieter es geliefert hat
fraudguard = RandomForestClassifier(n_estimators=50, min_samples_leaf=10, class_weight="balanced", random_state=0)

model_acc = None      # Accuracy von FraudGuard auf dem Testteil des Anbieters
baseline_acc = None   # ein Modell, das nie Betrug sagt, auf denselben Zahlungen
missed = None         # Betrugsfälle im Testteil, die FraudGuard durchgelassen hat
```

</details>

**Musterlösung:**

```python
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

X = payments.drop(columns=["customer", "fraud"])
y = payments["fraud"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=207)

fraudguard = RandomForestClassifier(n_estimators=50, min_samples_leaf=10, class_weight="balanced", random_state=0)
fraudguard.fit(X_train, y_train)
pred = fraudguard.predict(X_test)
model_acc = accuracy_score(y_test, pred)

dummy = DummyClassifier(strategy="most_frequent").fit(X_train, y_train)
baseline_acc = dummy.score(X_test, y_test)

missed = int(((pred == 0) & (y_test == 1)).sum())
print(round(model_acc, 4), round(baseline_acc, 4), missed, "of", int(y_test.sum()))
```

**Geprüftes Ergebnis** (`_slide_check(fraudguard, model_acc, baseline_acc, missed)`):

```json
"projected"
```

**Zeigt nach dem Lösen:**

> FraudGuard liegt bei **99,4 %** der Testzahlungen richtig. Ein Modell, das nie Betrug sagt, liegt bei 98,5 % richtig, weil nur 1,5 von 100 Zahlungen Betrug sind: Bei fast allem richtig zu liegen, ist der leichte Teil, und die eigene Arbeit von FraudGuard sind die 0,9 Punkte dazwischen. Auf diesem Testteil hat es nur **1 von 18** Betrugsfällen durchgelassen. Beeindruckend, falls der Test fair war.

**Hinweise:**

1. Der Bericht des Anbieters auf dem Sitzungstisch sagt, wie er die Zahlungen aufgeteilt hat.
2. `train_test_split(X, y, test_size=0.2, random_state=207)`. Ein Modell, das nie Betrug sagt, ist `DummyClassifier(strategy="most_frequent")`; trainiert es wie jedes Modell und nehmt `.score`.
3. `pred = fraudguard.fit(X_train, y_train).predict(X_test)`, `model_acc = accuracy_score(y_test, pred)` und `missed = int(((pred == 0) & (y_test == 1)).sum())`.

### 2. Die Broschüre

**Übt:** ROC AUC gegen Average Precision bei seltenen Positiven: roc_auc_score, average_precision_score, die Precision-Recall-Kurve und das Niveau ohne Können bei beiden  
**Braucht:** 🔎 Der Bericht des Anbieters  
**Daten:** [payments.py](../../content/rooms/ml-fraud/data/payments.py)

**Aufgabe:**

> Ein Chromständer an der Tür des Sitzungssaals hält die Hochglanzbroschüre des Anbieters und ein Vorführ-Tablet. Seite eins: **ROC AUC 0,99 — nahezu perfekte Betrugserkennung.** Wenn 98 von 100 Zahlungen ehrlich sind, ist nahezu perfekt dann, wonach es klingt?
>
> 1. Teilt die Zahlungen so auf, wie der Anbieter es getan hat, und trainiert `fraudguard` auf dem Trainingsteil.
> 2. Speichert die ROC AUC von FraudGuard auf dem Testteil als `auc` und seine Average Precision auf denselben Zahlungen als `ap`.
> 3. Ein Modell, das nichts weiß, hat eine ROC AUC von 0,5. Speichert die Average Precision, die ein solches Modell auf demselben Testteil bekommt, als `no_skill`.

<details><summary>Startcode</summary>

```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import average_precision_score, precision_recall_curve, roc_auc_score
from sklearn.model_selection import train_test_split
from helpers import show_plot

X = payments.drop(columns=["customer", "fraud"])
y = payments["fraud"]

fraudguard = RandomForestClassifier(n_estimators=50, min_samples_leaf=10, class_weight="balanced", random_state=0)

auc = None        # ROC AUC auf dem Testteil des Anbieters
ap = None         # Average Precision auf denselben Zahlungen
no_skill = None   # die Average Precision eines Modells, das nichts weiß
```

</details>

**Musterlösung:**

```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import average_precision_score, precision_recall_curve, roc_auc_score
from sklearn.model_selection import train_test_split
from helpers import show_plot

X = payments.drop(columns=["customer", "fraud"])
y = payments["fraud"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=207)

fraudguard = RandomForestClassifier(n_estimators=50, min_samples_leaf=10, class_weight="balanced", random_state=0)
fraudguard.fit(X_train, y_train)
proba = fraudguard.predict_proba(X_test)[:, 1]

auc = roc_auc_score(y_test, proba)
ap = average_precision_score(y_test, proba)
no_skill = y_test.mean()   # a constant score: precision is the share of fraud at every recall
print(round(auc, 3), round(ap, 3), round(no_skill, 3))

precision, recall, _ = precision_recall_curve(y_test, proba)
show_plot(pd.Series(precision, index=recall).sort_index(), title="Precision by recall")
```

**Geprüftes Ergebnis** (`_brochure_check(fraudguard, auc, ap, no_skill)`):

```json
"read"
```

**Zeigt nach dem Lösen:**

> ROC AUC 0,995 und Average Precision **0,91**; ein Modell, das nichts weiß, bekommt 0,5 und 0,015. Die ROC-Kurve teilt Fehlalarme durch alle ehrlichen Zahlungen, eine riesige Menge, sodass selbst hundert gesperrte Kunden sie kaum bewegen, und Raten bringt schon 0,5. Die Precision teilt sie durch die Alarme, und damit lebt die Betrugswache; Raten bringt nur den Anteil an Betrug. Bei seltenen Positiven urteilt nach der Average Precision. 0,91 ist immer noch hervorragend. Fast zu hervorragend.

**Hinweise:**

1. Der Bericht des Anbieters auf dem Sitzungstisch sagt, wie er die Zahlungen aufgeteilt hat. Beide Werte nehmen die Wahrscheinlichkeiten von FraudGuard, nicht seine Ja-oder-Nein-Antworten.
2. `proba = fraudguard.predict_proba(X_test)[:, 1]`, dann `roc_auc_score(y_test, proba)` und `average_precision_score(y_test, proba)`. Ein Modell, das nichts weiß, gibt jeder Zahlung denselben Wert: Seine Precision ist bei jedem Recall gleich.
3. `no_skill = y_test.mean()`, der Anteil an Betrug im Testteil. `precision, recall, _ = precision_recall_curve(y_test, proba)` und `show_plot(pd.Series(precision, index=recall).sort_index())` zeichnen die Kurve.

### 3. Die Revision

**Übt:** Cross-Validation statt einer Aufteilung: StratifiedKFold und cross_val_score mit Average Precision, die Streuung der Fold-Werte, Betrugsfälle pro Fold  
**Braucht:** 2. Die Broschüre (sein Ergebnis), 🔎 Die Prüfregel  
**Daten:** [payments.py](../../content/rooms/ml-fraud/data/payments.py)

**Aufgabe:**

> Das Revisionsterminal in der Betrugswache. Der Anbieter hat FraudGuard auf einer einzigen Aufteilung der Zahlungen bewertet. Würde FraudGuard diesen Wert auch bei anderen Aufteilungen halten, oder hatte der Anbieter Glück?
>
> 1. Bewertet `fraudguard` nach Average Precision so, wie die Bank jedes Modell bewertet, und speichert die Werte als Liste, `scores`.
> 2. Speichert die Zahl der Betrugsfälle im Testteil jedes Folds als Liste, `fold_frauds`.
> 3. Speichert, ob die Aufteilung des Anbieters besser abgeschnitten hat als jeder eurer Folds, als `lucky` (`True` oder `False`).

<details><summary>Startcode</summary>

```python
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedKFold, cross_val_score

X = payments.drop(columns=["customer", "fraud"])
y = payments["fraud"]

fraudguard = RandomForestClassifier(n_estimators=50, min_samples_leaf=10, class_weight="balanced", random_state=0)

scores = None        # Average Precision von FraudGuard, eine pro Fold
fold_frauds = None   # Betrugsfälle im Testteil jedes Folds
lucky = None         # True, wenn die eine Aufteilung des Anbieters jeden Fold geschlagen hat
```

</details>

**Musterlösung:**

```python
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedKFold, cross_val_score

X = payments.drop(columns=["customer", "fraud"])
y = payments["fraud"]

fraudguard = RandomForestClassifier(n_estimators=50, min_samples_leaf=10, class_weight="balanced", random_state=0)
audit = StratifiedKFold(n_splits=5, shuffle=True, random_state=1857)

scores = list(cross_val_score(fraudguard, X, y, cv=audit, scoring="average_precision"))
fold_frauds = [int(y.iloc[test].sum()) for _, test in audit.split(X, y)]
print([round(float(s), 3) for s in scores])
print(fold_frauds)

lucky = 0.91 > max(scores)   # the vendor's average precision on its one split
print(lucky)
```

**Geprüftes Ergebnis** (`_folds_check(fraudguard, scores, fold_frauds, lucky)`):

```json
"audited"
```

**Zeigt nach dem Lösen:**

> Die fünf Folds liegen zwischen 0,68 und 0,76, im Schnitt bei 0,72, und der Testteil jedes Folds enthält 24 oder 25 der 121 Betrugsfälle: Geschichtete Folds geben jedem Fold seinen fairen Anteil, sodass kein Fold nach einer Handvoll beurteilt wird. Die 0,91 des Anbieters liegen über jedem von ihnen. Eine Aufteilung ist ein Zug, und der Anbieter hat einen glücklichen gemeldet. Meldet die Streuung, nicht den besten Zug.

**Hinweise:**

1. Die Prüfregel, gerahmt an der Wand der Betrugswache, sagt, wie die Bank ein Modell bewertet. Die eigene Zahl des Anbieters kam am Broschürenständer heraus.
2. `audit = StratifiedKFold(n_splits=5, shuffle=True, random_state=1857)` und `cross_val_score(fraudguard, X, y, cv=audit, scoring="average_precision")`. `audit.split(X, y)` liefert die Zeilenpositionen `(train, test)` jedes Folds.
3. `fold_frauds = [int(y.iloc[test].sum()) for _, test in audit.split(X, y)]`. Die Average Precision des Anbieters auf seiner Aufteilung war 0,91, also `lucky = 0.91 > max(scores)`.

### 4. Der Reklamationsschalter

**Übt:** Leakage über Gruppen hinweg: Kunden auf beiden Seiten einer zufälligen Aufteilung, StratifiedGroupKFold mit groups= für einen ehrlichen Wert bei unbekannten Kunden  
**Braucht:** 🔎 Die Briefe der Kunden, 🔎 Der Bericht des Anbieters, 🔎 Die Prüfregel  
**Daten:** [payments.py](../../content/rooms/ml-fraud/data/payments.py)

**Aufgabe:**

> Der Reklamationsschalter, an dem Kunden Zahlungen melden, die sie nie gemacht haben. Wenn FraudGuard live ist, beurteilt es vor allem Kunden, die es nie gesehen hat. Hat der Test des Anbieters das gemessen?
>
> 1. Zählt die Kunden, die Zahlungen sowohl im Trainingsteil des Anbieters als auch in seinem Testteil haben, und speichert die Zahl als `shared`.
> 2. Bewertet `fraudguard` noch einmal nach Average Precision, in fünf Folds, die die Zahlungen jedes Kunden zusammenhalten und sonst so eingestellt sind, wie die Bank jedes Modell bewertet. Speichert die fünf Werte als Liste, `grouped_scores`.

<details><summary>Startcode</summary>

```python
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedGroupKFold, cross_val_score, train_test_split

X = payments.drop(columns=["customer", "fraud"])
y = payments["fraud"]

fraudguard = RandomForestClassifier(n_estimators=50, min_samples_leaf=10, class_weight="balanced", random_state=0)

shared = None           # Kunden auf beiden Seiten der Aufteilung des Anbieters
grouped_scores = None   # Average Precision in Folds, die jeden Kunden zusammenhalten
```

</details>

**Musterlösung:**

```python
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedGroupKFold, cross_val_score, train_test_split

X = payments.drop(columns=["customer", "fraud"])
y = payments["fraud"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=207)

train_customers = set(payments.loc[X_train.index, "customer"])
test_customers = set(payments.loc[X_test.index, "customer"])
shared = len(train_customers & test_customers)
print(shared, "of", payments["customer"].nunique(), "customers")

fraudguard = RandomForestClassifier(n_estimators=50, min_samples_leaf=10, class_weight="balanced", random_state=0)
grouped = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=1857)
grouped_scores = list(cross_val_score(fraudguard, X, y, cv=grouped, groups=payments["customer"], scoring="average_precision"))
print([round(float(s), 3) for s in grouped_scores], round(float(sum(grouped_scores) / 5), 3))
```

**Geprüftes Ergebnis** (`_customers_check(fraudguard, shared, grouped_scores)`):

```json
"grouped"
```

**Zeigt nach dem Lösen:**

> **783** der 1.200 Kunden haben Zahlungen auf beiden Seiten der Aufteilung des Anbieters. Ein Dieb leert eine gestohlene Karte in einer Serie von Zahlungen im selben Stil, also hat FraudGuard die anderen Zahlungen der Serie, auf demselben Konto, schon im Training gesehen und sie im Test einfach wiedererkannt: Das ist Leakage. Hält man die Zahlungen jedes Kunden in einem Fold, fällt die Average Precision von FraudGuard auf im Schnitt **0,37** (von 0,17 bis 0,61 in den fünf Folds). Das ist sein ehrlicher Wert, das, was es morgen bei Kunden leisten wird, die es nie gesehen hat.

**Hinweise:**

1. Lest die Briefe der Kunden an der Korktafel der Betrugswache: Was haben die Betrugsfälle auf einer Karte gemeinsam? Der Bericht des Anbieters hat die Aufteilung, die Prüfregel die Folds.
2. Teilt auf wie der Anbieter; `payments.loc[X_train.index, "customer"]` sind die Kunden des Trainingsteils. Zwei `set`s und `&` geben die Kunden in beiden. `StratifiedGroupKFold` nimmt dieselben Einstellungen wie die Folds der Prüfregel.
3. `grouped = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=1857)`, dann `cross_val_score(fraudguard, X, y, cv=grouped, groups=payments["customer"], scoring="average_precision")`.

### 5. Das Callcenter

**Übt:** Kalibrierung: Out-of-Fold-Wahrscheinlichkeiten mit cross_val_predict, calibration_curve, warum class_weight="balanced" Wahrscheinlichkeiten aufbläht, CalibratedClassifierCV  
**Braucht:** 4. Der Reklamationsschalter (sein Ergebnis), 🔒 4. Der Reklamationsschalter, 🔎 Das Gesprächsskript, 🔎 Die Prüfregel  
**Daten:** [payments.py](../../content/rooms/ml-fraud/data/payments.py)

**Zahlenschloss** (öffnet mit `783`):

> Das Terminal der Callcenter-Leitung ist gesperrt. Ein Klebezettel am Bildschirm: „PIN = wie viele Kunden auf beiden Seiten des Tests des Anbieters saßen.“

**Aufgabe:**

> Der Schreibtisch der Callcenter-Leitung. Wenn FraudGuard live ist, ruft das Callcenter jeden Kunden an, dessen Zahlung es hoch genug einstuft, und sagt ihm, wie wahrscheinlich Betrug ist. Kann man die Wahrscheinlichkeiten von FraudGuard beim Wort nehmen?
>
> 1. Gebt jeder Zahlung die Betrugswahrscheinlichkeit von FraudGuard aus einer Kopie, die den Kunden dieser Zahlung nie gesehen hat, in den fünf Folds, die ihr für unbekannte Kunden nehmen würdet. Speichert sie, in der Reihenfolge von `payments`, als `p`.
> 2. Speichert für die Zahlungen, bei denen das Callcenter anrufen würde, die durchschnittliche Wahrscheinlichkeit von FraudGuard als `said` und den Anteil davon, der wirklich Betrug war, als `share`.
> 3. Baut ein Modell, dessen Wahrscheinlichkeiten man beim Wort nehmen kann, trainiert auf den Zahlungen, als `calibrated`.

<details><summary>Startcode</summary>

```python
import pandas as pd
from sklearn.calibration import CalibratedClassifierCV, calibration_curve
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedGroupKFold, cross_val_predict
from helpers import show_plot

X = payments.drop(columns=["customer", "fraud"])
y = payments["fraud"]

fraudguard = RandomForestClassifier(n_estimators=50, min_samples_leaf=10, class_weight="balanced", random_state=0)

p = None            # Wahrscheinlichkeit von FraudGuard für jede Zahlung, aus einer Kopie, die ihren Kunden nie gesehen hat
said = None         # was es im Schnitt über die Zahlungen sagt, bei denen das Callcenter anruft
share = None        # wie viele davon wirklich Betrug sind
calibrated = None   # ein trainiertes Modell, dessen Wahrscheinlichkeiten man beim Wort nehmen kann
```

</details>

**Musterlösung:**

```python
import pandas as pd
from sklearn.calibration import CalibratedClassifierCV, calibration_curve
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedGroupKFold, cross_val_predict
from helpers import show_plot

X = payments.drop(columns=["customer", "fraud"])
y = payments["fraud"]

fraudguard = RandomForestClassifier(n_estimators=50, min_samples_leaf=10, class_weight="balanced", random_state=0)
grouped = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=1857)
p = cross_val_predict(fraudguard, X, y, cv=grouped, groups=payments["customer"], method="predict_proba")[:, 1]

called = p >= 0.3
said = p[called].mean()
share = y[called].mean()
print(called.sum(), "calls:", round(said, 3), "said,", round(share, 3), "fraud")

real, predicted = calibration_curve(y, p, n_bins=10)
show_plot(pd.Series(real, index=predicted), pd.Series(predicted, index=predicted), labels=["FraudGuard", "honest"], title="Real share of fraud by FraudGuard's probability")

calibrated = CalibratedClassifierCV(fraudguard, method="isotonic", cv=5).fit(X, y)
```

**Geprüftes Ergebnis** (`_calls_check(p, said, share, calibrated)`):

```json
"calibrated"
```

**Zeigt nach dem Lösen:**

> Bei den 274 Zahlungen, bei denen das Callcenter anrufen würde, sagt FraudGuard im Schnitt 45 %, und nur **27** von 100 sind wirklich Betrug. Weiter unten ist es schlimmer: Wo FraudGuard etwa 25 % sagt, sind 5 von 100 Betrug. `class_weight="balanced"` hat im Training jeden Betrug so viel zählen lassen wie etwa 50 ehrliche Zahlungen. Das hilft einem Wald, Betrug zu finden, aber seine Zahlen sind keine Wahrscheinlichkeiten mehr. Kalibriert liegt ein Modell, das 10 % sagt, wieder etwa einmal von zehn richtig, und erst dann kann man seinen Entscheidungen einen Preis geben.

**Hinweise:**

1. Das Skript an der Wand des Callcenters sagt, ab welcher Wahrscheinlichkeit angerufen wird. Die Folds sind die vom Reklamationsschalter. Und schaut, was der Anbieter an den Einstellungen von FraudGuard geändert hat.
2. `p = cross_val_predict(fraudguard, X, y, cv=grouped, groups=payments["customer"], method="predict_proba")[:, 1]`, dann `called = p >= 0.3`, `said = p[called].mean()`, `share = y[called].mean()`. `real, predicted = calibration_curve(y, p, n_bins=10)` zeigt es für jede Stufe; `show_plot(pd.Series(real, index=predicted))` zeichnet es.
3. `calibrated = CalibratedClassifierCV(fraudguard, method="isotonic", cv=5).fit(X, y)` lernt an Zeilen, auf denen der Wald nicht trainiert hat, wie man seine Werte in ehrliche Wahrscheinlichkeiten übersetzt. Ein Wald ohne `class_weight` geht auch.

### 6. Der Schalter (Abschluss-Schloss)

**Übt:** Alles zusammen: ein an unbekannten Kunden geprüftes Modell, kalibrierte Wahrscheinlichkeiten, eine Schwelle aus den Kosten eines übersehenen Betrugs und eines gesperrten Kunden, Entscheidungen über neue Zahlungen  
**Braucht:** 4. Der Reklamationsschalter (sein Ergebnis), 5. Das Callcenter (sein Ergebnis), 🔒 5. Das Callcenter, 🔎 Die Preisliste, 🔎 Das Memo des Vorstands  
**Daten:** [payments.py](../../content/rooms/ml-fraud/data/payments.py)

**Zahlenschloss** (öffnet mit `3727`):

> Die Konsole will einen vierstelligen Code. Über das Tastenfeld geklebt, in Maras Handschrift: „Die ehrliche Average Precision von FraudGuard in ganzen Prozent, dann wie viele von 100 Zahlungen, bei denen das Callcenter anruft, wirklich Betrug sind.“

**Aufgabe:**

> Der Serverraum hinter der Tresortür. Um 6:00 schaltet diese Konsole das Betrugsmodell der Bank ein, und acht Zahlungen warten schon in `tonight`, indiziert nach Zahlungsnummer. Welches Modell geht live, und welche Zahlungen von heute Nacht sperrt es?
>
> 1. Wählt das Modell, das live geht, trainiert es und behaltet es als `model`.
> 2. Eine Zahlung wird gesperrt, wenn die Betrugswahrscheinlichkeit des Modells `threshold` erreicht. Setzt die Schwelle auf die Wahrscheinlichkeit, ab der eine Sperre weniger kostet als das Durchlassen.
> 3. Speichert die Nummern der Zahlungen von heute Nacht, die euer Modell sperrt, als Liste, `blocked`.

<details><summary>Startcode</summary>

```python
from sklearn.calibration import CalibratedClassifierCV
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedGroupKFold, cross_val_predict, cross_val_score

print(tonight)

X = payments.drop(columns=["customer", "fraud"])
y = payments["fraud"]

model = None       # das Modell, das live geht, trainiert
threshold = 0.5    # ab dieser Betrugswahrscheinlichkeit wird gesperrt
blocked = []       # die Nummern der Zahlungen von heute Nacht, die gesperrt werden
```

</details>

**Musterlösung:**

```python
from sklearn.calibration import CalibratedClassifierCV
from sklearn.ensemble import RandomForestClassifier

X = payments.drop(columns=["customer", "fraud"])
y = payments["fraud"]

# block where (1 - p) * 10 < p * 190, so from p = 10 / 200 on
threshold = 10 / (10 + 190)

# FraudGuard, with its probabilities made honest as at the call centre
forest = RandomForestClassifier(n_estimators=50, min_samples_leaf=10, class_weight="balanced", random_state=0)
model = CalibratedClassifierCV(forest, method="isotonic", cv=5)
model.fit(X, y)
print(tonight)
risk = model.predict_proba(tonight[X.columns])[:, 1]
print(risk.round(3))
blocked = [int(i) for i, r in zip(tonight.index, risk) if r >= threshold]
print(blocked)
```

**Geprüftes Ergebnis** (`_golive_check(model, threshold, blocked)`):

```json
"live"
```

**Zeigt nach dem Lösen:**

> 6:00. Die Lampe der Konsole wird grün, und euer Modell geht live. Von den acht Zahlungen der Nacht sperrt es **90417, 90438 und 90452**. 90438 sieht aus wie eine gewöhnliche Onlinezahlung nahe der Wohnung, und euer Modell gibt ihr nur zwischen einer Chance von eins zu zehn und zwei zu fünf; aber ein übersehener Betrug kostet neunzehnmal so viel wie eine gesperrte ehrliche Zahlung, also ist die Sperre ab 5 % die billigere Wette. FraudGuard, wie geliefert, hätte 90438 bei 0,5 durchgelassen, und bei 5 % hätte es auch 90423 gesperrt, einen ehrlichen Kunden, weil seine „Wahrscheinlichkeiten“ viel zu hoch liegen.
>
> Bei Zahlungen von Kunden, die kein Modell gesehen hat, spart euer Modell der Bank mindestens 35 von 100 Euro, die Betrug sie heute kostet; FraudGuard, wie geliefert, spart bei derselben Schwelle höchstens 16. Um 7:30 liest Mara dem Vorstand eure Notiz vor: Aus „99 % Accuracy“ ist „Average Precision 0,37 bei neuen Kunden, kalibriert, Schwelle aus der Preisliste“ geworden. „Das“, sagt sie, „ist ein Modell, das ich verteidigen kann.“ Dann schickt sie die Nachtschicht nach Hause.

**Hinweise:**

1. Die Preisliste an der Wand des Serverraums sagt, was jede Art von Fehler kostet, und das Memo des Vorstands an der Tresortür sagt, was das Modell schaffen muss. FraudGuard, wie geliefert, schafft es nicht, bei keiner Schwelle, die die Preisliste zulässt.
2. Bei Wahrscheinlichkeit `p` kostet das Durchlassen im Schnitt `p × 190`, die Sperre `(1 − p) × 10`; die Schwelle ist dort, wo beides gleich ist. Euer Modell braucht ehrliche Wahrscheinlichkeiten, wie `calibrated` aus dem Callcenter; prüft es in Folds, die Kunden trennen.
3. `threshold = 10 / (10 + 190)`. `model = CalibratedClassifierCV(RandomForestClassifier(n_estimators=50, min_samples_leaf=10, class_weight="balanced", random_state=0), method="isotonic", cv=5).fit(X, y)`, dann `risk = model.predict_proba(tonight[X.columns])[:, 1]` und `blocked = [int(i) for i, r in zip(tonight.index, risk) if r >= threshold]`.

## Hinweise im Raum

### 🔎 Der Bericht des Anbieters

*Gebraucht von: 1. Die Folie, 2. Die Broschüre, 4. Der Reklamationsschalter*

> Ein dicker Bericht auf dem Sitzungstisch, ein Schild auf dem Umschlag: **FraudGuard · Validierungsbericht · Aurelion Analytics**.
>
> „Testprotokoll: FraudGuard wurde auf 80 % der Zahlungen der Bank trainiert und auf den übrigen 20 % getestet (`test_size=0.2`, `random_state=207`). Die Testaufteilung wurde mit Sorgfalt ausgewählt.“

### 🔎 Die Prüfregel

*Gebraucht von: 3. Die Revision, 4. Der Reklamationsschalter, 5. Das Callcenter*

> In Messing gerahmt an der Wand der Betrugswache:
>
> **SPARKASSE KLEEBERG · MODELLPRÜFREGEL 4**
> Der Wert eines Modells ist nie eine einzige Zahl. Bewertet jedes Modell in **5 Folds**, geschichtet nach `fraud`, gemischt, mit `random_state=1857`, dem Gründungsjahr der Sparkasse. Meldet jeden Fold.

### 🔎 Die Briefe der Kunden

*Gebraucht von: 4. Der Reklamationsschalter*

> Eine Korktafel am Reklamationsschalter, voller Briefe. Drei sind rot eingekreist:
>
> „Sechs Zahlungen in einer Nacht, alle mit meiner Karte, alle im selben Onlineshop in Lissabon, alle um die 80 Euro. Ich war noch nie in Portugal.“ — H. Brandt
> „Fünf Zahlungen zwischen 3 und 4 Uhr morgens, eine nach der anderen.“ — J. Okafor
> „Viermal derselbe Betrag an einer Tankstelle 300 km entfernt.“ — E. Lindgren
>
> Maras Zettel daneben: „Ist eine Karte einmal gestohlen, wird sie in einer Serie geleert. Dasselbe Konto, derselbe Stil, immer wieder.“

### 🔎 Das Gesprächsskript

*Gebraucht von: 5. Das Callcenter*

> Eine laminierte gelbe Karte an der Wand des Callcenters:
>
> **SKRIPT 7 · FRAUDGUARD-ALARME**
> Ruft den Kunden bei jeder Zahlung an, die FraudGuard mit **30 %** oder mehr bewertet. Sagt: „Unser System hält diese Zahlung für wahrscheinlich betrügerisch. Haben Sie sie getätigt?“

### 🔎 Die Preisliste

*Gebraucht von: 6. Der Schalter*

> Ein laminiertes Blatt der Risikoabteilung, im Serverraum angeheftet:
>
> **WAS UNS EIN FEHLER IM SCHNITT KOSTET**
> Ein Betrug, der durchkommt: **190 €** (die Erstattung, Rückbuchungsgebühren, eine neue Karte)
> Eine ehrliche Zahlung, die gesperrt wird: **10 €** (der Anruf, eine neue Karte, ein verärgerter Kunde)

### 🔎 Das Memo des Vorstands

*Gebraucht von: 6. Der Schalter*

> Ein Memo auf einem Klemmbrett an der Tresortür, mit rotem Wachs versiegelt:
>
> „Das Betrugsmodell, das um 6:00 eingeschaltet wird, muss bei Kunden, die es nie gesehen hat, mindestens **35 von 100 Euro** sparen, die uns Betrug heute kostet. — Der Vorstand“

## Handbuch im Raum: 📖 Maras Prüfordner

**Baselines und Metriken:** [`DummyClassifier(strategy="most_frequent")`](https://scikit-learn.org/stable/modules/generated/sklearn.dummy.DummyClassifier.html), [`train_test_split(X, y, test_size=, random_state=)`](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html), [`roc_auc_score(y, proba)`](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.roc_auc_score.html), [`average_precision_score(y, proba)`](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.average_precision_score.html), [`precision_recall_curve(y, proba)`](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.precision_recall_curve.html)

**Cross-Validation:** [`StratifiedKFold(n_splits=, shuffle=True, random_state=)`](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.StratifiedKFold.html), [`cross_val_score(model, X, y, cv=, scoring=)`](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.cross_val_score.html), [`GroupKFold()  StratifiedGroupKFold(n_splits=, shuffle=, random_state=)`](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.StratifiedGroupKFold.html), [`cross_val_predict(model, X, y, cv=, method="predict_proba")`](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.cross_val_predict.html)

**Wahrscheinlichkeiten:** [`class_weight="balanced"`](https://scikit-learn.org/stable/modules/generated/sklearn.utils.class_weight.compute_class_weight.html), [`calibration_curve(y, proba, n_bins=)`](https://scikit-learn.org/stable/modules/generated/sklearn.calibration.calibration_curve.html), [`CalibratedClassifierCV(model, method=, cv=)`](https://scikit-learn.org/stable/modules/generated/sklearn.calibration.CalibratedClassifierCV.html), `from helpers import show_plot`

**Entscheidungen:** [`model.predict_proba(X)[:, 1] >= t`](https://scikit-learn.org/stable/glossary.html#term-predict_proba), [`Cost of a decision`](https://scikit-learn.org/stable/modules/classification_threshold.html)
