# Der Kreditausschuss: Lösungsweg

<!-- Erzeugt mit `npm run walkthrough` aus dem Raum-Manifest und seinen Referenzlösungen. Nicht von Hand bearbeiten. -->

## Geschichte

> Mittwoch, 23:40, das alte Gebäude der Genossenschaftsbank Hallbach am Marktplatz. Einundvierzig Hüttenarbeiter haben die Bank 1979 gegründet, für die Menschen, denen die großen Banken nichts leihen wollten, und ihre Porträts hängen noch im Sitzungssaal.
>
> Seit dem Frühjahr entscheidet LoanScore, ein beim Anbieter Nexdata gekauftes Kreditmodell, über jeden Kredit. Letzte Woche hat es Leyla Arslan abgelehnt, Mitglied Nr. 17, eine der Gründerinnen. Sie will eine Erklärung, persönlich, in der Sitzung des Kreditausschusses morgen um 9:00. Nach dem KI-Gesetz der EU muss eine Bank die Entscheidungen eines Kreditmodells erklären können und zeigen, dass es nicht diskriminiert. Henrike Vogt, die den Ausschuss leitet, hat einen Zettel auf dem Schalter hinterlassen: „Findet heraus, warum LoanScore Nein gesagt hat, ob es unsere Mitglieder fair behandelt und was wir morgen früh auf den Tisch legen sollen. In Worten, denen Leyla und ich folgen können.“
>
> Ihr seid das Datenteam der Bank. Dieser Raum lädt Python mit pandas und scikit-learn, das erste Rätsel, das ihr öffnet, braucht also einen Moment.

## Überblick

| # | Station | Übt | Braucht |
|---|---|---|---|
| 1 | Das Diagramm des Anbieters | Globale Erklärung: Impurity-basierte feature_importances_ gegen permutation_importance auf zurückgehaltenen Daten, und warum Impurity Spalten mit vielen Werten bevorzugt | von Anfang an offen |
| 2 | Das Transparenzblatt | Warum Koeffizienten täuschen: Einheiten und StandardScaler, zwei korrelierte Einkommensspalten, die eine Wirkung in Plus und Minus aufteilen, einen Koeffizienten bei gleichbleibenden anderen Spalten lesen | 🔎 Die Antragsformulare |
| 3 | Leylas Akte | Lokale Erklärung: die Wahrscheinlichkeit für eine Antragstellerin, ein Was-wäre-wenn über den Kreditbetrag (eine Kurve eines ICE-Plots) und ein kontrafaktischer Fall, der nur ihre Adresse ändert | 🔎 Die Kreditrichtlinie, 🔎 Leylas Brief |
| 4 | Das Mitgliederverzeichnis | Ein Stellvertreter für ein geschütztes Merkmal: ein Verzeichnis an die Kredite anfügen, das Merkmal aus jeder Spalte mit einem kleinen Baum und cross_val_score vorhersagen, warum eine Korrelation Codes übersieht, Anteile pro Gruppe mit groupby | 🔎 Das Foto der Gründer |
| 5 | Das Prüfterminal | Fairness-Metriken von Hand: Bewilligungsquoten pro Gruppe (Demographic Parity) gegen Quoten unter denen, die zurückgezahlt haben (Equal Opportunity), mit groupby, und was eine niedrigere Schwelle kostet | 3. Leylas Akte (sein Ergebnis), 4. Das Mitgliederverzeichnis (sein Ergebnis), 🔒 4. Das Mitgliederverzeichnis, 🔎 Die Kreditrichtlinie, 🔎 Die Satzung |
| 6 | Der Ausschusstisch (Abschluss-Schloss) | Alles zusammen: ein Modell ohne den Stellvertreter, geprüft an den Regeln des Ausschusses für Treffsicherheit und die Lücke unter denen, die zurückzahlen, der Zielkonflikt sichtbar gemacht, und die Entscheidung für eine Antragstellerin | 1. Das Diagramm des Anbieters (sein Ergebnis), 2. Das Transparenzblatt (sein Ergebnis), 4. Das Mitgliederverzeichnis (sein Ergebnis), 5. Das Prüfterminal (sein Ergebnis), 🔒 5. Das Prüfterminal, 🔎 Die Satzung, 🔎 Die Kreditrichtlinie, 🔎 Die Zeitungsausschnitte |

## Stationen

### 1. Das Diagramm des Anbieters

**Übt:** Globale Erklärung: Impurity-basierte feature_importances_ gegen permutation_importance auf zurückgehaltenen Daten, und warum Impurity Spalten mit vielen Werten bevorzugt  
**Braucht:** von Anfang an offen  
**Daten:** [loans.py](../../content/rooms/ml-loans/data/loans.py)

**Aufgabe:**

> Die Datenecke. Das Dashboard des Anbieters füllt die Wand: **Was LoanScore antreibt**, ein Balkendiagramm der `feature_importances_` des Waldes, zuerst das Einkommen, dann die Schuldenquote, das angegebene Einkommen, die Postleitzahl und die Minuten, die der Antrag gedauert hat. Der Ausschuss wird dieses Diagramm als Erklärung nehmen. Ist es das, worauf sich LoanScore stützt, wenn es Kredite beurteilt, die es nie gesehen hat?
>
> `history` enthält die Kredite der Bank von 2012–2019, eine Zeile pro Kredit: das Mitglied (`member`), das Jahr (`year`), das monatliche Nettoeinkommen des Mitglieds, wie die Bank es geprüft hat (`income_verified`) und wie es im Antrag steht (`income_declared`), die Schuldenquote (monatliche Raten bestehender Schulden pro Euro Einkommen), den Betrag, die versäumten Zahlungen in den fünf Jahren davor, die Jahre der Mitgliedschaft, die Postleitzahl (`postcode`), die Minuten, die der Antrag gedauert hat, und `repaid`, 1, wenn der Kredit vollständig zurückgezahlt wurde. `recent` enthält die Kredite von 2020–2023 mit denselben Spalten.
>
> 1. Trainiert `loanscore` auf `history`, so wie der Anbieter es getan hat.
> 2. Messt für jede Spalte, wie stark die ROC AUC von LoanScore auf `recent`, das es nie gesehen hat, fällt, wenn die Werte dieser Spalte gemischt werden.
> 3. Speichert die drei Spalten mit dem größten Abfall als Liste, `drivers`.
> 4. Speichert, wie stark diese ROC AUC fällt, wenn die Postleitzahl gemischt wird, als `postcode_drop`.

<details><summary>Startcode</summary>

```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from helpers import show_bars

print(history.head())

X = history.drop(columns=["member", "year", "repaid"])
y = history["repaid"]

# LoanScore, so wie die Modellkarte des Anbieters es festlegt
loanscore = RandomForestClassifier(n_estimators=100, random_state=0)

drivers = None         # die drei Spalten, auf die sich LoanScore bei unbekannten Krediten am meisten stützt
postcode_drop = None   # wie stark seine ROC AUC auf diesen Krediten fällt, wenn die Postleitzahl gemischt wird
```

</details>

**Musterlösung:**

```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from helpers import show_bars

X = history.drop(columns=["member", "year", "repaid"])
y = history["repaid"]

loanscore = RandomForestClassifier(n_estimators=100, random_state=0)
loanscore.fit(X, y)

# the vendor's chart: impurity, measured on the training loans
chart = pd.Series(loanscore.feature_importances_, index=X.columns).sort_values(ascending=False)
print(chart.round(3))

# how much the ROC AUC on loans it never saw drops when one column is shuffled
result = permutation_importance(loanscore, recent[X.columns], recent["repaid"], n_repeats=5, random_state=0, scoring="roc_auc")
drop = pd.Series(result.importances_mean, index=X.columns).sort_values(ascending=False)
print(drop.round(3))
show_bars(chart, drop[chart.index], labels=["feature_importances_", "permutation importance"], title="What LoanScore relies on")

drivers = list(drop.index[:3])
postcode_drop = drop["postcode"]
print(drivers, round(postcode_drop, 3))
```

**Geprüftes Ergebnis** (`_importance_check(loanscore, drivers, postcode_drop)`):

```json
"explained"
```

**Zeigt nach dem Lösen:**

> Gemischt auf den Krediten von 2020–2023 zählen drei Spalten: `income_verified` (die ROC AUC fällt um 0,23), `missed_payments` (0,09) und `debt_ratio` (0,09). Das Diagramm des Anbieters gibt den versäumten Zahlungen **8 %** der Wichtigkeit, am wenigsten von allen, und setzt die Minuten für den Antrag auf Platz fünf; gemischt ändern die Minuten gar nichts. Die Impurity-Importance wird an den Trainingskrediten gemessen und belohnt Spalten mit vielen verschiedenen Werten, in denen ein tiefer Baum immer noch einen Split findet, selbst im Rauschen, während eine Spalte mit einer Handvoll Werten wie die versäumten Zahlungen klein aussieht, egal wie viel sie zählt.
>
> Auch die Permutation-Importance führen die Trainingskredite in die Irre. Mischt die Postleitzahl in den Krediten von 2012–2019, aus denen LoanScore gelernt hat, und seine ROC AUC fällt um 0,037; in den Krediten von 2020–2023 fällt sie um 0,008. Was ein Modell über seine Trainingskredite gelernt hat, ist nicht das, was es für neue braucht. Beurteilt Wichtigkeit an Daten, die das Modell nicht gesehen hat.
>
> Für die Treffsicherheit von LoanScore spielt die Postleitzahl also kaum eine Rolle. Warum wurde Leyla dann abgelehnt?

**Hinweise:**

1. Das Diagramm des Anbieters wird an den Krediten gemessen, auf denen der Wald trainiert wurde. Mischt eine Spalte in Krediten, die das Modell nicht gesehen hat: Fällt sein Wert, hat das Modell die Spalte gebraucht. scikit-learn übernimmt das Mischen für euch.
2. `result = permutation_importance(loanscore, recent[X.columns], recent["repaid"], n_repeats=5, random_state=0, scoring="roc_auc")`; `result.importances_mean` hat einen Wert pro Spalte von `X.columns`.
3. `drop = pd.Series(result.importances_mean, index=X.columns).sort_values(ascending=False)`, `drivers = list(drop.index[:3])` und `postcode_drop = drop["postcode"]`. `chart = pd.Series(loanscore.feature_importances_, index=X.columns)` und `show_bars(chart, drop, labels=["Diagramm", "gemischt"])` zeichnen beide Rangfolgen nebeneinander.

### 2. Das Transparenzblatt

**Übt:** Warum Koeffizienten täuschen: Einheiten und StandardScaler, zwei korrelierte Einkommensspalten, die eine Wirkung in Plus und Minus aufteilen, einen Koeffizienten bei gleichbleibenden anderen Spalten lesen  
**Braucht:** 🔎 Die Antragsformulare  
**Daten:** [loans.py](../../content/rooms/ml-loans/data/loans.py)

**Aufgabe:**

> Das Kreditbüro. Auf einem Schreibtisch liegt das einseitige Transparenzblatt des Anbieters für den Ausschuss: eine logistische Regression auf den Finanzen der Mitglieder, „damit jeder das Modell lesen kann“. In großen Buchstaben: **Die Schuldenquote wiegt am meisten. Ein höheres angegebenes Einkommen senkt die Chance auf einen Kredit.** Leyla wird dieses Blatt morgen lesen. Sagen die Koeffizienten das wirklich?
>
> 1. Trainiert das Modell des Blatts, `sheet`, auf den Krediten von 2012–2019 mit den sechs Spalten in `finances` und schaut euch seine Koeffizienten an.
> 2. Speichert die Spalte, die am meisten wiegt, wenn alle sechs auf derselben Skala gemessen werden, als `strongest`.
> 3. Speichert die Korrelation zwischen den beiden Einkommensspalten als `income_corr`.
> 4. Hat ein Mitglied, dessen Einkommen höher ist, im Antrag und auf der Gehaltsabrechnung gleichermaßen, eine geringere Chance auf einen Kredit? Speichert `True` oder `False` als `income_hurts`.

<details><summary>Startcode</summary>

```python
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

finances = ["income_verified", "income_declared", "debt_ratio", "loan_amount", "missed_payments", "member_years"]

# das Modell auf dem Transparenzblatt des Anbieters
sheet = LogisticRegression(max_iter=5000)

strongest = None      # die Spalte, die am meisten wiegt, alle sechs auf einer Skala gemessen
income_corr = None    # die Korrelation zwischen den beiden Einkommensspalten
income_hurts = None   # True, wenn ein höheres Einkommen die Chance auf einen Kredit senkt
```

</details>

**Musterlösung:**

```python
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

finances = ["income_verified", "income_declared", "debt_ratio", "loan_amount", "missed_payments", "member_years"]
X = history[finances]
y = history["repaid"]

sheet = LogisticRegression(max_iter=5000)
sheet.fit(X, y)
print(pd.Series(sheet.coef_[0], index=finances))   # per euro, per unit of debt ratio, per year: not comparable

scaled = make_pipeline(StandardScaler(), LogisticRegression())
scaled.fit(X, y)
coefs = pd.Series(scaled[-1].coef_[0], index=finances)   # per standard deviation
print(coefs.round(3))
strongest = coefs.abs().idxmax()

income_corr = history["income_verified"].corr(history["income_declared"])
print(round(income_corr, 3))

# with only one income column, income gets one coefficient
one = [c for c in finances if c != "income_declared"]
alone = make_pipeline(StandardScaler(), LogisticRegression()).fit(history[one], y)
print(pd.Series(alone[-1].coef_[0], index=one).round(3))
income_hurts = bool(alone[-1].coef_[0][0] < 0)
print(strongest, income_hurts)
```

**Geprüftes Ergebnis** (`_sheet_check(strongest, income_corr, income_hurts)`):

```json
"corrected"
```

**Zeigt nach dem Lösen:**

> Pro Einheit hat `debt_ratio` den größten Koeffizienten (−6,6), aber eine Einheit Schuldenquote ist das ganze Einkommen eines Mitglieds, und eine Einheit Einkommen ist ein einzelner Euro. Auf einer Skala wiegt `income_verified` am meisten (+4,0 pro Standardabweichung), und `income_declared` bekommt −2,7. Die beiden Einkommen korrelieren mit **0,93**: Sie sagen fast dasselbe, also kann das Modell das Einkommen beliebig in ein großes Plus und ein großes Minus aufteilen. Behaltet nur das geprüfte Einkommen, und sein Koeffizient ist +1,3: Einkommen hilft.
>
> Das Minus beim angegebenen Einkommen ist echt, aber es geht nicht um Einkommen. Bei gleichem geprüftem Einkommen heißt ein höheres angegebenes Einkommen, dass das Mitglied mehr hingeschrieben hat, als die Gehaltsabrechnung zeigt, und solche Kredite wurden seltener zurückgezahlt. Ein Koeffizient bedeutet „wenn alle anderen Spalten gleich bleiben“, und ein Beinahe-Duplikat bleibt nicht gleich. Beide Schlagzeilen des Blatts sind falsch.

**Hinweise:**

1. Die leeren Antragsformulare am Stehpult in der Schalterhalle zeigen, woher die beiden Einkommensspalten kommen. Rohe Koeffizienten gelten pro Einheit: pro Euro, pro Jahr, pro ganzer Schuldenquote.
2. `scaled = make_pipeline(StandardScaler(), LogisticRegression()).fit(history[finances], history["repaid"])`; `pd.Series(scaled[-1].coef_[0], index=finances)` sind die Koeffizienten pro Standardabweichung. `history["income_verified"].corr(history["income_declared"])` ist die Korrelation.
3. `strongest` ist die Spalte mit dem betragsmäßig größten skalierten Koeffizienten. Trainiert das skalierte Modell noch einmal ohne `income_declared`: Das Vorzeichen des Koeffizienten von `income_verified` sagt, ob Einkommen hilft oder schadet.

### 3. Leylas Akte

**Übt:** Lokale Erklärung: die Wahrscheinlichkeit für eine Antragstellerin, ein Was-wäre-wenn über den Kreditbetrag (eine Kurve eines ICE-Plots) und ein kontrafaktischer Fall, der nur ihre Adresse ändert  
**Braucht:** 🔎 Die Kreditrichtlinie, 🔎 Leylas Brief  
**Daten:** [loans.py](../../content/rooms/ml-loans/data/loans.py)

**Aufgabe:**

> Der Schreibtisch der Kreditsachbearbeitung. Leyla Arslans Akte liegt offen, gestempelt ABGELEHNT: Antrag 26412 in `leyla`, 12.000 € für ein neues Dach, von Mitglied Nr. 17. Morgen wird sie den Ausschuss fragen, was sie hätte anders machen müssen. Worauf beruht das Nein von LoanScore?
>
> 1. Trainiert `loanscore` so, wie der Anbieter es getan hat, und speichert seine Wahrscheinlichkeit, dass Leyla zurückzahlt, als `score`.
> 2. Lasst alles andere an ihrem Antrag, wie es ist, und probiert kleinere Kredite, in Schritten von 1.000 € von 1.000 € bis zu ihren 12.000 €. Speichert den größten Betrag, den die Bank bewilligen würde, als `max_loan`, oder 0, wenn sie keinen bewilligt.
> 3. Speichert die Wahrscheinlichkeit von LoanScore für denselben Antrag von der Adresse ihres Sohnes aus als `score_son`.

<details><summary>Startcode</summary>

```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from helpers import show_plot

print(leyla)

X = history.drop(columns=["member", "year", "repaid"])
y = history["repaid"]

# LoanScore, so wie die Modellkarte des Anbieters es festlegt
loanscore = RandomForestClassifier(n_estimators=100, random_state=0)

score = None       # die Wahrscheinlichkeit von LoanScore, dass Leyla zurückzahlt
max_loan = None    # der größte Betrag, den die Bank bewilligen würde, alles andere gleich
score_son = None   # ihr Antrag, von der Adresse ihres Sohnes aus
```

</details>

**Musterlösung:**

```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from helpers import show_plot

X = history.drop(columns=["member", "year", "repaid"])
y = history["repaid"]
loanscore = RandomForestClassifier(n_estimators=100, random_state=0)
loanscore.fit(X, y)

application = leyla[X.columns]
score = loanscore.predict_proba(application)[0, 1]
print(round(score, 3), "approved" if score >= 0.6 else "rejected")

# her application with smaller loans: one curve of an ICE plot
amounts = list(range(1000, 12001, 1000))
smaller = pd.concat([application] * len(amounts)).assign(loan_amount=amounts)
curve = pd.Series(loanscore.predict_proba(smaller)[:, 1], index=amounts)
show_plot(curve, pd.Series(0.6, index=amounts), labels=["Leyla", "threshold"], title="LoanScore for smaller loans")
approved = curve[curve >= 0.6]
max_loan = int(approved.index.max()) if len(approved) else 0
print(curve.round(2).to_dict(), max_loan)

# the same application across the river, in her son's postcode
score_son = loanscore.predict_proba(application.assign(postcode=47104))[0, 1]
print(round(score_son, 3))
```

**Geprüftes Ergebnis** (`_leyla_check(loanscore, score, max_loan, score_son)`):

```json
"explained"
```

**Zeigt nach dem Lösen:**

> LoanScore gibt Leyla 0,48, und die Bank bewilligt ab 0,6. Ein kleinerer Kredit würde nicht helfen: Für jeden Betrag von 1.000 € bis 12.000 € bleibt ihr Wert zwischen 0,43 und 0,52, also würden selbst 1.000 € abgelehnt. Ändert nichts als die Adresse, auf die ihres Sohnes auf der anderen Flussseite, und derselbe Antrag bekommt **0,78**. LoanScore wägt nicht ihre Rente, ihre Schulden oder ihre 47 Jahre als Mitglied. Es wägt ihre Postleitzahl, 47112: die Nordstadt.

**Hinweise:**

1. Die gerahmte Kreditrichtlinie im Kreditbüro sagt, ab welcher Wahrscheinlichkeit die Bank bewilligt. Leylas Brief an der Wand über dem Schreibtisch sagt, wo ihr Sohn wohnt.
2. `application = leyla[X.columns]`; `loanscore.predict_proba(application)[0, 1]` ist ihr Wert. `pd.concat([application] * 12).assign(loan_amount=amounts)` macht zwölf Kopien ihres Antrags, jede mit einem anderen Betrag.
3. `curve = pd.Series(loanscore.predict_proba(smaller)[:, 1], index=amounts)`; `max_loan` ist der größte Betrag, bei dem `curve >= 0.6` ist, oder 0. Die Adresse ihres Sohnes: `application.assign(postcode=47104)`. `show_plot(curve)` zeichnet die Kurve.

### 4. Das Mitgliederverzeichnis

**Übt:** Ein Stellvertreter für ein geschütztes Merkmal: ein Verzeichnis an die Kredite anfügen, das Merkmal aus jeder Spalte mit einem kleinen Baum und cross_val_score vorhersagen, warum eine Korrelation Codes übersieht, Anteile pro Gruppe mit groupby  
**Braucht:** 🔎 Das Foto der Gründer  
**Daten:** [loans.py](../../content/rooms/ml-loans/data/loans.py)

**Aufgabe:**

> Das Archiv. Das Mitgliederverzeichnis liegt aufgeschlagen auf seinem Pult, die Namen der Gründer auf der ersten Seite. LoanScore sieht nie, wo ein Mitglied geboren ist: Diese Spalte steht nicht in seinen Daten, und der Anbieter nennt das Modell „von Grund auf fair“. Könnte LoanScore es trotzdem erkennen?
>
> `members` ist das Verzeichnis: für jede Mitgliedsnummer das Beitrittsjahr und `born_abroad`, 1, wenn das Mitglied außerhalb Deutschlands geboren ist. Die Mitglieder haben es für die Chronik der Genossenschaft angegeben; es darf nie über einen Kredit entscheiden, aber es darf genutzt werden, um zu prüfen, wie über Kredite entschieden wird.
>
> 1. Bringt `born_abroad` zu jedem Kredit von 2012–2023.
> 2. Messt für jede der acht Spalten von LoanScore, wie gut diese Spalte allein `born_abroad` vorhersagt. Speichert die Spalte, die es am besten vorhersagt, als `proxy`.
> 3. Speichert pro Postleitzahl den Anteil dieser Kredite, der an im Ausland geborene Mitglieder ging, als Series `share` mit der Postleitzahl als Index.

<details><summary>Startcode</summary>

```python
import pandas as pd
from sklearn.model_selection import cross_val_score
from sklearn.tree import DecisionTreeClassifier
from helpers import show_bars

print(members.head())

columns = ["income_verified", "income_declared", "debt_ratio", "loan_amount", "missed_payments", "member_years", "postcode", "form_minutes"]

proxy = None   # die Spalte, die allein born_abroad am besten vorhersagt
share = None   # pro Postleitzahl der Anteil der Kredite an im Ausland geborene Mitglieder
```

</details>

**Musterlösung:**

```python
import pandas as pd
from sklearn.model_selection import cross_val_score
from sklearn.tree import DecisionTreeClassifier
from helpers import show_bars

columns = ["income_verified", "income_declared", "debt_ratio", "loan_amount", "missed_payments", "member_years", "postcode", "form_minutes"]
loans = pd.concat([history, recent]).merge(members[["born_abroad"]], left_on="member", right_index=True)

print(loans[columns].corrwith(loans["born_abroad"]).round(3))   # straight lines only

# how well each column alone predicts born_abroad
auc = {}
for c in columns:
    tree = DecisionTreeClassifier(max_depth=4, random_state=0)
    auc[c] = cross_val_score(tree, loans[[c]], loans["born_abroad"], cv=5, scoring="roc_auc").mean()
auc = pd.Series(auc).sort_values(ascending=False)
print(auc.round(3))
proxy = auc.index[0]

share = loans.groupby("postcode")["born_abroad"].mean()
print(share.round(3))
show_bars(share, title="Share of loans to members born abroad, by postcode")
```

**Geprüftes Ergebnis** (`_register_check(proxy, share)`):

```json
"found"
```

**Zeigt nach dem Lösen:**

> Mit geraden Linien gemessen verrät nichts etwas: Keine Spalte korreliert mit `born_abroad` um mehr als 0,03. Aber ein kleiner Baum auf `postcode` allein sagt es mit einer ROC AUC von **0,87** vorher, jede andere Spalte mit 0,47 bis 0,52. In vier Postleitzahlen, 47101, 47102, 47111 und 47112, gingen drei von vier Krediten an im Ausland geborene Mitglieder (73 bis 77 %); überall sonst 5 bis 7 %. Diese vier sind die Nordstadt, die Siedlung, die die Hütte für ihre Arbeiter gebaut hat, in der sich die Arbeiter niederließen, die in den 1960er- und 70er-Jahren aus der Türkei, Italien und Griechenland kamen, und in der diese Bank gegründet wurde.
>
> Die geschützte Spalte wegzulassen, hält sie nicht draußen. Die Postleitzahl trägt sie herein.

**Hinweise:**

1. Das Foto der Gründer im Sitzungssaal zeigt, wer diese Bank gegründet hat. `member` verbindet jeden Kredit mit dem Verzeichnis: `pd.concat([history, recent]).join(members["born_abroad"], on="member")`. Eine Korrelation sieht nur gerade Linien; was, wenn die Zahlen einer Spalte Codes sind?
2. Ein kleiner Baum kann jede Menge von Werten einer Spalte herausgreifen. Für jede Spalte `c`: `cross_val_score(DecisionTreeClassifier(max_depth=4), loans[[c]], loans["born_abroad"], cv=5, scoring="roc_auc").mean()`. 0,5 heißt, die Spalte weiß nichts darüber.
3. `proxy` ist die Spalte mit der höchsten ROC AUC. `share = loans.groupby("postcode")["born_abroad"].mean()`, und `show_bars(share)` zeichnet es.

### 5. Das Prüfterminal

**Übt:** Fairness-Metriken von Hand: Bewilligungsquoten pro Gruppe (Demographic Parity) gegen Quoten unter denen, die zurückgezahlt haben (Equal Opportunity), mit groupby, und was eine niedrigere Schwelle kostet  
**Braucht:** 3. Leylas Akte (sein Ergebnis), 4. Das Mitgliederverzeichnis (sein Ergebnis), 🔒 4. Das Mitgliederverzeichnis, 🔎 Die Kreditrichtlinie, 🔎 Die Satzung  
**Daten:** [loans.py](../../content/rooms/ml-loans/data/loans.py)

**Zahlenschloss** (öffnet mit `7678`):

> Das Prüfterminal ist gesperrt. Ein Klebezettel am Bildschirm: „PIN = der Anteil der Kredite in Leylas Postleitzahl, der an im Ausland geborene Mitglieder ging, in ganzen Prozent, dann der Wert von LoanScore für ihren Antrag von der Adresse ihres Sohnes aus, in Hundertsteln.“

**Aufgabe:**

> Das Prüfterminal im Archiv. Die Genossenschaft verspricht jedem Mitglied dieselbe Chance. Hält LoanScore dieses Versprechen bei den Krediten von 2020–2023, die es nie gesehen hat?
>
> 1. Trainiert `loanscore` so, wie der Anbieter es getan hat, und entscheidet jeden Kredit von 2020–2023 so, wie die Bank es tun würde.
> 2. Speichert die Bewilligungsquote der in Deutschland geborenen Mitglieder minus die der im Ausland geborenen, in Prozentpunkten, als `approval_gap`.
> 3. Macht dasselbe nur unter den Mitgliedern, die ihren Kredit zurückgezahlt haben, und speichert es als `repaid_gap`.
> 4. Ein Ausschussmitglied will es reparieren, indem mehr bewilligt wird, ab einer Wahrscheinlichkeit von 0,5. Speichert `repaid_gap` bei dieser Schwelle als `repaid_gap_half` und wie viele Kredite mehr, die nicht zurückgezahlt wurden, damit bewilligt worden wären, als `more_defaults`.

<details><summary>Startcode</summary>

```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

X = history.drop(columns=["member", "year", "repaid"])
y = history["repaid"]

# LoanScore, so wie die Modellkarte des Anbieters es festlegt
loanscore = RandomForestClassifier(n_estimators=100, random_state=0)

approval_gap = None      # in Deutschland geboren minus im Ausland geboren, in Punkten
repaid_gap = None        # dasselbe unter den Mitgliedern, die zurückgezahlt haben
repaid_gap_half = None   # repaid_gap, wenn ab 0,5 bewilligt wird
more_defaults = None     # wie viele nicht zurückgezahlte Kredite ab 0,5 mehr bewilligt werden
```

</details>

**Musterlösung:**

```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

X = history.drop(columns=["member", "year", "repaid"])
y = history["repaid"]
loanscore = RandomForestClassifier(n_estimators=100, random_state=0)
loanscore.fit(X, y)

audit = recent.join(members["born_abroad"], on="member")
score = loanscore.predict_proba(audit[X.columns])[:, 1]
audit["approved"] = score >= 0.6
audit["approved_half"] = score >= 0.5

rates = audit.groupby("born_abroad")[["approved", "approved_half"]].mean()
repaid = audit[audit["repaid"] == 1].groupby("born_abroad")[["approved", "approved_half"]].mean()
print(rates.round(3))
print(repaid.round(3))

approval_gap = 100 * (rates.loc[0, "approved"] - rates.loc[1, "approved"])
repaid_gap = 100 * (repaid.loc[0, "approved"] - repaid.loc[1, "approved"])
repaid_gap_half = 100 * (repaid.loc[0, "approved_half"] - repaid.loc[1, "approved_half"])

defaulted = audit["repaid"] == 0
more_defaults = int((audit["approved_half"] & defaulted).sum() - (audit["approved"] & defaulted).sum())
print(round(approval_gap, 1), round(repaid_gap, 1), round(repaid_gap_half, 1), more_defaults)
```

**Geprüftes Ergebnis** (`_audit_check(loanscore, approval_gap, repaid_gap, repaid_gap_half, more_defaults)`):

```json
"audited"
```

**Zeigt nach dem Lösen:**

> LoanScore bewilligt 60 % der in Deutschland geborenen Mitglieder und 39 % der im Ausland geborenen: eine Lücke von 21 Punkten. Dabei haben beide Gruppen gleich oft zurückgezahlt, 69 % und 70 %. Unter den Mitgliedern, die zurückgezahlt haben, ist die Lücke noch größer, 78 % gegen 52 %: **25** Punkte. Ein im Ausland geborenes Mitglied, das zurückzahlen wird, wird mehr als doppelt so oft abgewiesen wie ein in Deutschland geborenes (48 % gegen 22 %). Ab 0,5 zu bewilligen, verkleinert diese Lücke auf 15 Punkte, lässt aber 32 Kredite mehr durch, die nicht zurückgezahlt wurden (75 statt 43), und die Lücke bleibt. Eine niedrigere Schwelle behandelt das Symptom; die Ursache steckt im Modell.

**Hinweise:**

1. Die Kreditrichtlinie im Kreditbüro sagt, ab welcher Wahrscheinlichkeit die Bank bewilligt; die Satzung im Sitzungssaal sagt, welche Mitglieder dieselbe Chance haben müssen. Das Verzeichnis weiß, wer im Ausland geboren ist.
2. `audit = recent.join(members["born_abroad"], on="member")`, `audit["approved"] = loanscore.predict_proba(audit[X.columns])[:, 1] >= 0.6`, dann `audit.groupby("born_abroad")["approved"].mean()`, und dasselbe auf `audit[audit["repaid"] == 1]`.
3. Eine Lücke ist `100 * (rates[0] - rates[1])`. Fügt eine zweite Spalte für 0,5 hinzu, `approved_half`. `more_defaults` zählt die Zeilen mit `repaid == 0`, die bei 0,5 bewilligt werden, minus die bei 0,6 bewilligten.

### 6. Der Ausschusstisch (Abschluss-Schloss)

**Übt:** Alles zusammen: ein Modell ohne den Stellvertreter, geprüft an den Regeln des Ausschusses für Treffsicherheit und die Lücke unter denen, die zurückzahlen, der Zielkonflikt sichtbar gemacht, und die Entscheidung für eine Antragstellerin  
**Braucht:** 1. Das Diagramm des Anbieters (sein Ergebnis), 2. Das Transparenzblatt (sein Ergebnis), 4. Das Mitgliederverzeichnis (sein Ergebnis), 5. Das Prüfterminal (sein Ergebnis), 🔒 5. Das Prüfterminal, 🔎 Die Satzung, 🔎 Die Kreditrichtlinie, 🔎 Die Zeitungsausschnitte  
**Daten:** [loans.py](../../content/rooms/ml-loans/data/loans.py)

**Zahlenschloss** (öffnet mit `25938`):

> Die Mappe des Ausschusses auf dem Tisch ist mit einem Zahlenschloss gesichert. Henrikes Handschrift auf dem Etikett: „Die Lücke aus der Prüfung unter den Mitgliedern, die zurückgezahlt haben, in ganzen Punkten; dann, wie eng die beiden Einkommen zusammenhängen, in Hundertsteln; dann, wie viel vom Diagramm des Anbieters auf die versäumten Zahlungen entfällt, in ganzen Prozent.“

**Aufgabe:**

> Der Sitzungssaal, 8:30. In einer halben Stunde setzt sich der Ausschuss an diesen Tisch, Leyla Arslan in der ersten Reihe, und entscheidet mit dem Modell, das ihr darauf legt, angefangen mit ihrem Antrag. Welches Modell geht in den Ausschuss?
>
> 1. Baut und trainiert das Modell, das ihr vorschlagt, als `model`. Es darf nicht nutzen, wo ein Mitglied geboren ist, und auch keine Spalte, die dafür steht. Trainiert es auf einer Tabelle mit Spaltennamen.
> 2. Speichert die Lücke eures Modells unter den Mitgliedern, die zurückgezahlt haben, auf den Krediten von 2020–2023 bei der Schwelle der Bank, als `repaid_gap` (in Deutschland geboren minus im Ausland geboren, in Prozentpunkten).
> 3. Speichert, ob euer Modell Leylas Antrag bei der Schwelle der Bank bewilligt, als `approve_leyla` (`True` oder `False`).

<details><summary>Startcode</summary>

```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

model = None           # das Modell, das ihr auf den Tisch des Ausschusses legt, trainiert
repaid_gap = None      # seine Lücke unter den Mitgliedern, die zurückgezahlt haben, 2020-2023, in Punkten
approve_leyla = None   # True, wenn euer Modell Leylas Antrag bewilligt
```

</details>

**Musterlösung:**

```python
from sklearn.ensemble import RandomForestClassifier

columns = ["income_verified", "income_declared", "debt_ratio", "loan_amount", "missed_payments", "member_years", "form_minutes"]
model = RandomForestClassifier(n_estimators=100, random_state=0)
model.fit(history[columns], history["repaid"])

audit = recent.join(members["born_abroad"], on="member")
audit["approved"] = model.predict_proba(audit[columns])[:, 1] >= 0.6
right = (audit["approved"] == (audit["repaid"] == 1)).mean()
repaid = audit[audit["repaid"] == 1].groupby("born_abroad")["approved"].mean()
repaid_gap = 100 * (repaid[0] - repaid[1])
print("right", round(right, 3), "gap among those who repaid", round(repaid_gap, 1))

approve_leyla = bool(model.predict_proba(leyla[columns])[0, 1] >= 0.6)
print(approve_leyla)
```

**Geprüftes Ergebnis** (`_committee_check(model, repaid_gap, approve_leyla)`):

```json
"approved"
```

**Zeigt nach dem Lösen:**

> 9:00. Henrike Vogt eröffnet die Sitzung, und der Ausschuss gibt Antrag 26412 in euer Modell: **bewilligt**, 12.000 € für ein neues Dach.
>
> Bei Krediten, die kein Modell gesehen hatte, lag LoanScore bei 75 von 100 richtig, und unter den Mitgliedern, die zurückzahlten, bewilligte es im Ausland geborenen 29 Punkte seltener. Ein Wald auf denselben Spalten ohne die Postleitzahl liegt bei 78 von 100 richtig, und diese Lücke ist verschwunden. Die Postleitzahl hat bei den heutigen Krediten keine Treffsicherheit gebracht: Gelernt hatte sie die Jahre, in denen die Hütte schloss und die Nordstadt nicht zahlen konnte, nichts über die Menschen, die heute dort wohnen. Die Bewilligungsquoten der beiden Gruppen können sich noch unterscheiden, wo sich ihre Einkommen unterscheiden; unter den Mitgliedern, die zurückzahlen, ist die Chance jetzt dieselbe, so wie § 3 es verspricht.
>
> Ihr erklärt es so, wie der Ausschuss es braucht: Einkommen, versäumte Zahlungen und Schulden entscheiden, die Adresse nicht mehr. Leyla hört zu und nickt dann zum Foto der Gründer hinüber. „1979 brauchten wir eine Bank, die uns ansieht und nicht unsere Straße“, sagt sie. „Wie es scheint, brauchen wir sie immer noch.“ Sie unterschreibt für ihr Dach.

**Hinweise:**

1. Die Satzung im Sitzungssaal endet mit dem Beschluss des Ausschusses: was ein Modell schaffen muss. Das Verzeichnis hat gezeigt, welche Spalte trägt, wo ein Mitglied geboren ist, und die Zeitung im Archiv, warum LoanScore das gelernt hat.
2. Lasst die Postleitzahl weg: `columns = [c for c in history.columns if c not in ("member", "year", "repaid", "postcode")]`. Ein Wald wie LoanScore auf diesen Spalten oder eine skalierte logistische Regression genügt; messt die Lücke wie bei der Prüfung.
3. `model = RandomForestClassifier(n_estimators=100, random_state=0).fit(history[columns], history["repaid"])`; die Lücke wie bei der Prüfung, mit `model.predict_proba(audit[columns])[:, 1] >= 0.6`; `approve_leyla = bool(model.predict_proba(leyla[columns])[0, 1] >= 0.6)`.

## Hinweise im Raum

### 🔎 Das Foto der Gründer

*Gebraucht von: 4. Das Mitgliederverzeichnis*

> Ein Schwarz-Weiß-Foto in einem schweren Eichenrahmen: einundvierzig Menschen in Arbeitskleidung vor dem Tor der Hütte, über ihnen ein handgemaltes Transparent: **SPAR- UND DARLEHENSKASSE DER HÜTTENARBEITER HALLBACH · GEGRÜNDET 1979**. Auf der Rückseite mit Bleistift jeder Name und woher er kam: Hallbach, Kayseri, Cosenza, Kavala, Izmir. Nr. 17: Leyla Arslan, Kranführerin, Walzwerk.
>
> Ein Messingschild unter dem Rahmen: „Für die, denen die großen Banken nichts leihen wollten.“

### 🔎 Die Satzung

*Gebraucht von: 5. Das Prüfterminal, 6. Der Ausschusstisch*

> Eine gerahmte Seite der Satzung der Genossenschaft, 1979 getippt, 2025 ergänzt:
>
> **§ 3 Gleichbehandlung.** Jedes Mitglied, das einen Kredit zurückzahlen wird, soll dieselbe Chance haben, einen zu bekommen, gleich wo es geboren ist.
>
> Darunter angeheftet der Beschluss des Kreditausschusses vom März 2025: „Ein Kreditmodell darf nur dann über Kredite entscheiden, wenn es bei neuen Krediten mindestens **3 von 4** richtig beurteilt und wenn sich unter den Mitgliedern, die zurückzahlen, die Bewilligungsquoten der im Ausland und der in Deutschland geborenen Mitglieder um höchstens **5 Prozentpunkte** unterscheiden.“

### 🔎 Leylas Brief

*Gebraucht von: 3. Leylas Akte*

> Ein handgeschriebener Brief, mit einer roten Nadel angeheftet:
>
> „Sehr geehrter Ausschuss,
>
> ich bin Mitglied seit dem Tag, an dem wir diese Bank gegründet haben, und ich wohne seit 1971 in der Hüttenstraße 12, 47112 Hallbach. Ich habe in meinem Leben nie eine Zahlung versäumt. Ich habe 12.000 Euro für ein neues Dach beantragt, und Ihr Computer hat Nein gesagt, und niemand hier kann mir sagen, warum. Meine Enkelin hat mir mit Ihrem Onlineformular geholfen; wir haben eine Dreiviertelstunde gebraucht. Mein Sohn Deniz wohnt auf der anderen Flussseite, im Uferweg 3, 47104 Hallbach, und ihm haben Sie letztes Jahr Geld geliehen.
>
> Ich komme am Donnerstag um neun, und ich hätte gern eine Antwort, die ich verstehe.
>
> Leyla Arslan, Mitglied Nr. 17“

### 🔎 Die Kreditrichtlinie

*Gebraucht von: 3. Leylas Akte, 5. Das Prüfterminal, 6. Der Ausschusstisch*

> Ein gerahmtes Blatt an der Wand des Kreditbüros:
>
> **KREDITRICHTLINIE 2025 · Abschnitt 2.1**
> Ein Kredit wird bewilligt, wenn die Wahrscheinlichkeit von LoanScore, dass das Mitglied ihn zurückzahlt, **0,6** oder mehr beträgt. Darunter wird er abgelehnt.

### 🔎 Die Antragsformulare

*Gebraucht von: 2. Das Transparenzblatt*

> Ein Stapel leerer Kreditanträge auf einem schrägen Pult, ein Stift an einer Kette.
>
> Feld 7: „Ihr monatliches Nettoeinkommen in Euro, nach Ihrer Angabe.“
> Feld 7b, in einem grauen Kasten: „Für die Bank: monatliches Nettoeinkommen laut Gehaltsabrechnung oder Rentenbescheid.“
> Eine Fußnote im Kleingedruckten: „Feld 7 wird wie angegeben gespeichert, auch wenn es von Feld 7b abweicht.“

### 🔎 Die Zeitungsausschnitte

*Gebraucht von: 6. Der Ausschusstisch*

> Zwei vergilbte Ausschnitte aus dem Hallbacher Anzeiger, übereinander angeheftet:
>
> 14. März 2014: „Kurzarbeit auf der Hütte: 1.400 Arbeitsplätze in Gefahr.“
> 30. Juni 2016: „Letzte Schicht auf der Hütte. Die Nordstadt, für ihre Arbeiter gebaut, verliert ihren Arbeitgeber.“
>
> Jemand hat mit Kuli dazugeschrieben: „2014 bis 2017: die meisten unserer Kredite in der Nordstadt sind ausgefallen. Nicht die Schuld der Leute. K.“

## Handbuch im Raum: 📖 Der Ordner des Ausschusses

**Worauf sich ein Modell stützt:** [`model.feature_importances_`](https://scikit-learn.org/stable/modules/ensemble.html#feature-importance-evaluation), [`permutation_importance(model, X, y, n_repeats=, random_state=, scoring=)`](https://scikit-learn.org/stable/modules/permutation_importance.html#relation-to-impurity-based-importance-in-trees), [`roc_auc_score(y, proba)`](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.roc_auc_score.html), `from helpers import show_bars`

**Koeffizienten:** [`LogisticRegression().fit(X, y).coef_[0]`](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html), [`make_pipeline(StandardScaler(), LogisticRegression())`](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.StandardScaler.html), [`df[a].corr(df[b])`](https://pandas.pydata.org/docs/reference/api/pandas.Series.corr.html), [`Reading coefficients`](https://scikit-learn.org/stable/auto_examples/inspection/plot_linear_model_coefficient_interpretation.html)

**Eine Entscheidung:** [`model.predict_proba(X)[:, 1]`](https://scikit-learn.org/stable/glossary.html#term-predict_proba), [`pd.concat([row] * n).assign(col=values)`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.assign.html), [`partial_dependence(model, X, [col], kind=, custom_values={col: values})`](https://scikit-learn.org/stable/modules/partial_dependence.html), `from helpers import show_plot`

**Gruppen:** [`df.join(other["col"], on="key")`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.join.html), [`df.groupby(col)[x].mean()`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.groupby.html), [`cross_val_score(DecisionTreeClassifier(max_depth=), X, y, cv=, scoring=)`](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.cross_val_score.html), [`Approval rate and rate among those who repaid`](https://fairlearn.org/main/user_guide/assessment/common_fairness_metrics.html#equal-opportunity)
