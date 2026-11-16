# Die Passstraße: Lösungsweg

<!-- Erzeugt mit `npm run walkthrough` aus dem Raum-Manifest und seinen Referenzlösungen. Nicht von Hand bearbeiten. -->

## Geschichte

> Sonntag, 17. Januar, 2:40 in der Nacht, die Lawinenwarnstelle unterhalb des Passes. Seit zwei Tagen schneit es, und der Wind verfrachtet immer noch Schnee auf die Hänge über der Straße.
>
> Um 6:00 entscheidet das Bulletin der Stelle, welche Hänge gesperrt werden und ob die Passstraße öffnet. Ines, die Prognostikerin, ist in der Hütte auf der anderen Seite eingeschneit, und der Funk kommt nur ab und zu durch. Ihre letzte Nachricht: „Traut keinem einzelnen Baum. Traut einer Jury.“ Was die Stelle hat: fünfzehn Winter an Aufzeichnungen, die Dienstbücher der Prognostiker vor ihr, und euch.
>
> Schreibt das Bulletin. Dieser Raum lädt Python mit pandas und scikit-learn, das erste Rätsel, das ihr öffnet, braucht also einen Moment.

## Überblick

| # | Station | Übt | Braucht |
|---|---|---|---|
| 1 | Ein Prognostiker | Die Varianz tiefer Bäume: Bootstrap-Stichproben mit resample, unbeschnittene DecisionTreeClassifier, ihre Vorhersagen auf denselben Testtagen vergleichen | 🔎 Der Zettel an der Tür, 🔎 Die Dienstbücher |
| 2 | Die Kommission | Bagging: eine Mehrheitsentscheidung von Bäumen von Hand, dann BaggingClassifier mit hundert Bäumen, verglichen mit einzelnen Bäumen auf denselben Testtagen | 1. Ein Prognostiker (sein Ergebnis), 🔎 Der Zettel an der Tür, 🔎 Die Dienstbücher |
| 3 | Der Wald | Random Forests: warum Bäume sich unterscheiden müssen (Bootstrap, max_features), der Out-of-Bag-Score als Validierung ohne Kosten, feature_importances_ | 🔎 Der Zettel an der Tür, 🔎 Das Plakat, 🔎 Die Messtafel |
| 4 | Die Lehrlinge | Boosting: GradientBoostingClassifier, learning_rate gegen n_estimators, eine Validierungsaufteilung, staged_predict_proba und log_loss, um zu sehen, wo es zu überanpassen beginnt | 🔎 Der Zettel an der Tür, 🔎 Die Lehrlingstafel |
| 5 | Der Rat | Voting-Ensembles verschiedener Modelle: VotingClassifier mit harter und weicher Abstimmung, Pipelines mit StandardScaler als Mitglieder, Recall bei der Standardschwelle | 3. Der Wald (sein Ergebnis), 2. Die Kommission (sein Ergebnis), 🔒 3. Der Wald, 🔎 Der Zettel an der Tür, 🔎 Das Protokoll der Kommission |
| 6 | Das Bulletin (Abschluss-Schloss) | Alles zusammen: ein Ensemble wählen, predict_proba und eine Entscheidungsschwelle nach den Kosten eines Fehlers, Recall und Accuracy auf ungesehenen Daten | 1. Ein Prognostiker (sein Ergebnis), 2. Die Kommission (sein Ergebnis), 3. Der Wald (sein Ergebnis), 4. Die Lehrlinge (sein Ergebnis), 5. Der Rat (sein Ergebnis), 🔒 4. Die Lehrlinge, 🔎 Der Bulletin-Standard, 🔎 Der Zettel an der Tür |

## Stationen

### 1. Ein Prognostiker

**Übt:** Die Varianz tiefer Bäume: Bootstrap-Stichproben mit resample, unbeschnittene DecisionTreeClassifier, ihre Vorhersagen auf denselben Testtagen vergleichen  
**Braucht:** 🔎 Der Zettel an der Tür, 🔎 Die Dienstbücher  
**Daten:** [records.py](../../content/rooms/ml-avalanche/data/records.py)

**Aufgabe:**

> Das Archivterminal enthält die Aufzeichnungen der Stelle: `days` hat eine Zeile pro Hang und Tag aus 15 Wintern, mit acht Messungen und `avalanche`, 1, wenn der Hang an dem Tag abgegangen ist. Vor Ines haben fünf Prognostiker an dieser Stelle gearbeitet. Keiner von ihnen hat jeden Winter erlebt, und jeder erinnerte sich an jeden einzelnen Tag der Winter, die er erlebt hat. Wie oft wären sich die fünf uneinig gewesen?
>
> 1. Teilt die Tage so auf, wie die Stelle es tut.
> 2. Baut jeden Prognostiker als unbeschnittenen `DecisionTreeClassifier(random_state=0)`, trainiert auf einer Bootstrap-Stichprobe der Trainingstage: gezogen mit `resample`, mit dem ersten Winter als Seed, den dieser Prognostiker erlebt hat. Legt die fünf, den ältesten zuerst, in eine Liste `trees`.
> 3. Speichert die Zahl der Testtage, an denen die fünf nicht alle dasselbe sagen, als `disagree`.

<details><summary>Startcode</summary>

```python
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.utils import resample

print(days.head())

X = days.drop(columns=["date", "avalanche"])
y = days["avalanche"]

trees = []        # fünf Prognostiker, je ein unbeschnittener Baum
disagree = None   # Testtage, an denen die fünf nicht alle dasselbe sagen
```

</details>

**Musterlösung:**

```python
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.utils import resample

X = days.drop(columns=["date", "avalanche"])
y = days["avalanche"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, stratify=y, random_state=6)

trees = []
for winter in [1987, 1994, 2003, 2011, 2019]:
    X_boot, y_boot = resample(X_train, y_train, random_state=winter)
    trees.append(DecisionTreeClassifier(random_state=0).fit(X_boot, y_boot))

for winter, tree in zip([1987, 1994, 2003, 2011, 2019], trees):
    print(winter, tree.get_depth(), round(tree.score(X_test, y_test), 3))

votes = np.array([tree.predict(X_test) for tree in trees])
disagree = int((votes.min(axis=0) != votes.max(axis=0)).sum())
print(disagree, "of", len(X_test))
```

**Geprüftes Ergebnis** (`_forecasters_check(trees, disagree)`):

```json
"five"
```

**Zeigt nach dem Lösen:**

> Die fünf Prognostiker sind sich an **308 von 750** Testtagen uneinig, etwa zwei von fünf. Jeder von ihnen allein liegt an 80 bis 83 % der Tage richtig. Ein unbeschnittener Baum lernt die Tage, die er gesehen hat, auswendig, samt Rauschen; eine andere Handvoll Winter gibt also einen anderen Baum: Das ist Varianz.

**Hinweise:**

1. Der Zettel an der Tür sagt, wie die Stelle ihre Tage aufteilt, und das Regal mit den Dienstbüchern sagt, wann jeder Prognostiker angefangen hat.
2. `train_test_split(X, y, test_size=0.25, stratify=y, random_state=6)`. Für jeden Prognostiker: `X_boot, y_boot = resample(X_train, y_train, random_state=winter)`, dann ein Baum, darauf trainiert, ohne `max_depth`.
3. Schleife über `[1987, 1994, 2003, 2011, 2019]`. Dann hat `votes = np.array([t.predict(X_test) for t in trees])` eine Zeile pro Prognostiker; ein Testtag ist umstritten, wo `votes.min(axis=0) != votes.max(axis=0)`. `disagree = int(das.sum())`.

### 2. Die Kommission

**Übt:** Bagging: eine Mehrheitsentscheidung von Bäumen von Hand, dann BaggingClassifier mit hundert Bäumen, verglichen mit einzelnen Bäumen auf denselben Testtagen  
**Braucht:** 1. Ein Prognostiker (sein Ergebnis), 🔎 Der Zettel an der Tür, 🔎 Die Dienstbücher  
**Daten:** [records.py](../../content/rooms/ml-avalanche/data/records.py)

**Aufgabe:**

> Der runde Tisch, an dem sich die Prognostiker trafen, wenn sie sich nicht einig waren. Sie haben es per Abstimmung entschieden. Ist die Abstimmung besser als jeder Einzelne, und schaffen hundert mehr als fünf?
>
> 1. Baut die fünf Prognostiker noch einmal und lasst sie an jedem Testtag abstimmen: Lawine, wenn die Mehrheit es sagt. Speichert die Test-Accuracy der Abstimmung als `vote_acc`, als Anteil zwischen 0 und 1.
> 2. Ein `BaggingClassifier` macht dasselbe mit beliebig vielen Bäumen, jeder auf seiner eigenen Bootstrap-Stichprobe. Trainiert einen mit hundert Bäumen auf den Trainingstagen, behaltet ihn als `bagged` und speichert seine Test-Accuracy als `bagged_acc`.

<details><summary>Startcode</summary>

```python
import numpy as np
from sklearn.ensemble import BaggingClassifier
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.utils import resample

X = days.drop(columns=["date", "avalanche"])
y = days["avalanche"]

trees = []          # die fünf Prognostiker, wie vorher
vote_acc = None     # Test-Accuracy ihrer Mehrheitsentscheidung
bagged = None       # hundert Bäume mit Bagging
bagged_acc = None   # ihre Test-Accuracy
```

</details>

**Musterlösung:**

```python
import numpy as np
from sklearn.ensemble import BaggingClassifier
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.utils import resample

X = days.drop(columns=["date", "avalanche"])
y = days["avalanche"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, stratify=y, random_state=6)

trees = []
for winter in [1987, 1994, 2003, 2011, 2019]:
    X_boot, y_boot = resample(X_train, y_train, random_state=winter)
    trees.append(DecisionTreeClassifier(random_state=0).fit(X_boot, y_boot))

votes = np.array([tree.predict(X_test) for tree in trees])
vote = np.round(votes.mean(axis=0))
vote_acc = (vote == y_test).mean()
print("alone", [round(tree.score(X_test, y_test), 3) for tree in trees], "vote", round(vote_acc, 3))

bagged = BaggingClassifier(n_estimators=100, random_state=0).fit(X_train, y_train)
bagged_acc = bagged.score(X_test, y_test)
print("bagged", round(bagged_acc, 3))
```

**Geprüftes Ergebnis** (`_committee_check(trees, vote_acc, bagged, bagged_acc)`):

```json
"convened"
```

**Zeigt nach dem Lösen:**

> Per Abstimmung liegen die fünf an 85,9 % der Testtage richtig, besser als jeder von ihnen allein. Hundert Bäume mit Bagging liegen an **87 %** (86,9) richtig. Mehr ist Bagging nicht: viele tiefe Bäume, jeder auf seiner eigenen Bootstrap-Stichprobe, und eine Mehrheitsentscheidung. Wo sie sich uneinig sind, heben sich ihre Fehler auf.

**Hinweise:**

1. Die fünf Prognostiker sind die vom Archivterminal; übernehmt, wie ihr sie dort gebaut habt.
2. Mit einer Zeile Vorhersagen pro Baum ist `votes.mean(axis=0)` der Anteil der Bäume, die Lawine sagen; `np.round` davon ist die Mehrheit (fünf Stimmen gehen nie unentschieden aus).
3. `vote_acc = (np.round(votes.mean(axis=0)) == y_test).mean()`. `bagged = BaggingClassifier(n_estimators=100, random_state=0).fit(X_train, y_train)` und `bagged_acc = bagged.score(X_test, y_test)`; sein Standardmitglied ist ein Entscheidungsbaum.

### 3. Der Wald

**Übt:** Random Forests: warum Bäume sich unterscheiden müssen (Bootstrap, max_features), der Out-of-Bag-Score als Validierung ohne Kosten, feature_importances_  
**Braucht:** 🔎 Der Zettel an der Tür, 🔎 Das Plakat, 🔎 Die Messtafel  
**Daten:** [records.py](../../content/rooms/ml-avalanche/data/records.py)

**Aufgabe:**

> Der Kartentisch, am Fenster zum Schutzwald über der Straße. Die Nachtschicht hat ein Waldmodell in der Schublade gelassen: hundert Bäume und irgendwie nicht besser als einer. Repariert den Wald und findet heraus, worauf er sich verlässt.
>
> 1. Teilt so auf, wie die Stelle es tut, trainiert `clones` aus dem Startcode und speichert seine Test-Accuracy als `clones_acc`. Vergleicht sie mit einem einzelnen unbeschnittenen Baum.
> 2. Trainiert einen Wald, dessen Bäume sich wirklich unterscheiden, behaltet ihn als `forest` und lasst ihn seinen Out-of-Bag-Score behalten; speichert diesen Score als `oob`.
> 3. Speichert die Nummern der Stelle für die zwei Messungen, auf die sich `forest` am meisten verlässt, als Liste, als `top_two`.

<details><summary>Startcode</summary>

```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

X = days.drop(columns=["date", "avalanche"])
y = days["avalanche"]
X_train, X_test, y_train, y_test = train_test_split(X, y)   # so teilen, wie die Stelle teilt

# Der Wald der Nachtschicht, so wie sie ihn hinterlassen hat
clones = RandomForestClassifier(max_features=None, bootstrap=False, random_state=0)
clones.fit(X_train, y_train)

clones_acc = None   # seine Test-Accuracy
forest = None       # ein Wald, dessen Bäume sich unterscheiden
oob = None          # sein Out-of-Bag-Score
top_two = None      # die Nummern der Stelle für die zwei Messungen, auf die er sich am meisten verlässt
```

</details>

**Musterlösung:**

```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

X = days.drop(columns=["date", "avalanche"])
y = days["avalanche"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, stratify=y, random_state=6)

clones = RandomForestClassifier(max_features=None, bootstrap=False, random_state=0).fit(X_train, y_train)
clones_acc = clones.score(X_test, y_test)

forest = RandomForestClassifier(oob_score=True, random_state=0).fit(X_train, y_train)
oob = forest.oob_score_
print(round(clones_acc, 3), round(forest.score(X_test, y_test), 3), round(oob, 3))

importance = pd.Series(forest.feature_importances_, index=X.columns).sort_values(ascending=False)
print(importance.round(3))
top_two = [list(X.columns).index(c) + 1 for c in importance.index[:2]]
print(top_two)
```

**Geprüftes Ergebnis** (`_forest_check(clones, clones_acc, forest, oob, top_two)`):

```json
"rooted"
```

**Zeigt nach dem Lösen:**

> Der Wald der Nachtschicht kommt auf 83,1 %, nicht besser als ein Baum (82,7): Jeder Baum hat alle Trainingstage gesehen und an jeder Verzweigung jede Messung abgewogen, die hundert sind also fast Kopien voneinander. Mit Bootstrap-Stichproben und einer zufälligen Handvoll Messungen pro Verzweigung kommt der Wald auf 88,0 %, und sein Out-of-Bag-Score, 0,880, hat das vorhergesagt, ohne einen einzigen Testtag anzurühren.
>
> Der Wald verlässt sich am meisten auf **Messung 6, Neuschnee, und Messung 3, Wind**.

**Hinweise:**

1. Das Plakat an der Wand dieses Raums sagt, was eine Jury braucht, und die Tafel in der Halle nummeriert die Messungen.
2. Schaut, was `clones` abschaltet: `bootstrap=False` gibt jedem Baum dieselben Tage, und `max_features=None` lässt jeden Baum an jeder Verzweigung aus allen Messungen wählen. Die Standardwerte tun beides nicht. `oob_score=True` behält den Out-of-Bag-Score als `forest.oob_score_`.
3. `forest = RandomForestClassifier(oob_score=True, random_state=0).fit(X_train, y_train)`. `pd.Series(forest.feature_importances_, index=X.columns).sort_values()` zeigt die Wichtigkeiten; die Tafel nummeriert die Spalten von `X` ab 1, in ihrer Reihenfolge.

### 4. Die Lehrlinge

**Übt:** Boosting: GradientBoostingClassifier, learning_rate gegen n_estimators, eine Validierungsaufteilung, staged_predict_proba und log_loss, um zu sehen, wo es zu überanpassen beginnt  
**Braucht:** 🔎 Der Zettel an der Tür, 🔎 Die Lehrlingstafel  
**Daten:** [records.py](../../content/rooms/ml-avalanche/data/records.py)

**Aufgabe:**

> Die Werkstatt. Boosting bildet Lehrlinge nacheinander aus, jeden nur an den Fehlern, die die vorigen noch machen. Irgendwann behebt ein neuer Lehrling keine echten Fehler mehr, sondern lernt das Rauschen der Trainingstage. Wie viele Lehrlinge bilden das beste Team?
>
> 1. Legt von den Trainingstagen eine Prüfung beiseite und bildet die Lehrlinge am Rest aus.
> 2. Trainiert einen `GradientBoostingClassifier` mit einer Lernrate von 0,1 und reichlich Bäumen, behaltet ihn als `booster` und bewertet jede seiner Stufen in der Prüfung nach Log-Loss. Speichert die Zahl der Bäume mit dem niedrigsten Log-Loss als `best_n`.
> 3. Macht dasselbe mit einer Lernrate von 1,0, als `fast` und `fast_n`.

<details><summary>Startcode</summary>

```python
import pandas as pd
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import log_loss
from sklearn.model_selection import train_test_split
from helpers import show_plot

X = days.drop(columns=["date", "avalanche"])
y = days["avalanche"]
X_train, X_test, y_train, y_test = train_test_split(X, y)   # so teilen, wie die Stelle teilt

booster = GradientBoostingClassifier(learning_rate=0.1)

best_n = None   # Bäume mit dem niedrigsten Log-Loss in der Prüfung, bei 0,1
fast = None
fast_n = None   # dasselbe bei 1,0
```

</details>

**Musterlösung:**

```python
import numpy as np
import pandas as pd
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import log_loss
from sklearn.model_selection import train_test_split
from helpers import show_plot

X = days.drop(columns=["date", "avalanche"])
y = days["avalanche"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, stratify=y, random_state=6)
X_fit, X_exam, y_fit, y_exam = train_test_split(X_train, y_train, test_size=0.25, stratify=y_train, random_state=6)

booster = GradientBoostingClassifier(learning_rate=0.1, n_estimators=300, max_depth=5, random_state=0).fit(X_fit, y_fit)
slow = pd.Series([log_loss(y_exam, p) for p in booster.staged_predict_proba(X_exam)], index=range(1, 301))
best_n = int(slow.idxmin())

fast = GradientBoostingClassifier(learning_rate=1.0, n_estimators=100, max_depth=5, random_state=0).fit(X_fit, y_fit)
quick = pd.Series([log_loss(y_exam, p) for p in fast.staged_predict_proba(X_exam)], index=range(1, 101))
fast_n = int(quick.idxmin())

show_plot(slow, quick, labels=["0.1", "1.0"], title="Log loss on the exam")
print(best_n, round(slow.min(), 4), fast_n, round(quick.min(), 4))
```

**Geprüftes Ergebnis** (`_apprentices_check(booster, best_n, fast, fast_n)`):

```json
"trained"
```

**Zeigt nach dem Lösen:**

> Bei einer Lernrate von 0,1 ist das Team nach **95 Lehrlingen** am besten. Danach lernt jeder neue mehr Rauschen als Lawine, und der Log-Loss der Prüfung steigt wieder. Bei 1,0 korrigiert jeder Lehrling so stark, dass das Team schon nach 4 am besten ist, und schlechter, als das geduldige Team je wird. Eine kleine Lernrate braucht mehr Bäume und gewinnt.

**Hinweise:**

1. Die Tafel in der Werkstatt hat die Regeln der Lehrlinge, und der Zettel an der Tür sagt, wie die Stelle etwas beiseitelegt.
2. Teilt `X_train, y_train` noch einmal so auf, wie die Stelle es tut, für `X_fit` und `X_exam`. Gebt beiden Boostern `max_depth=5` und ein paar hundert Bäume. `staged_predict_proba(X_exam)` gibt die Wahrscheinlichkeiten nach 1, 2, 3, … Bäumen.
3. `loss = pd.Series([log_loss(y_exam, p) for p in booster.staged_predict_proba(X_exam)], index=range(1, 301))`, dann `best_n = int(loss.idxmin())`. `show_plot(loss)` zeigt die Wende.

### 5. Der Rat

**Übt:** Voting-Ensembles verschiedener Modelle: VotingClassifier mit harter und weicher Abstimmung, Pipelines mit StandardScaler als Mitglieder, Recall bei der Standardschwelle  
**Braucht:** 3. Der Wald (sein Ergebnis), 2. Die Kommission (sein Ergebnis), 🔒 3. Der Wald, 🔎 Der Zettel an der Tür, 🔎 Das Protokoll der Kommission  
**Daten:** [records.py](../../content/rooms/ml-avalanche/data/records.py)

**Zahlenschloss** (öffnet mit `3687`):

> Der Schrank im Funkraum hat ein vierstelliges Zahlenschloss. Ein Zettel daran: „Code = die Nummern der Stelle für die zwei Messungen, denen der Wald am meisten traut, die kleinere zuerst, dann der Wert der hundert Bäume mit Bagging in ganzen Prozent.“

**Aufgabe:**

> Der Laptop der Kommission, im Schrank des Funkraums. Die Kommission besteht nicht aus fünf Kopien eines Prognostikers: Ihre drei Mitglieder denken völlig verschieden. Welche Art abzustimmen macht sie am stärksten?
>
> 1. Baut die drei Mitglieder der Kommission und trainiert sie auf den Trainingstagen der Stelle.
> 2. Lasst sie mit einem `VotingClassifier` hart (die Mehrheit ihrer Antworten) und weich (der Mittelwert ihrer Wahrscheinlichkeiten) abstimmen. Speichert die beiden Test-Accuracies als `hard_acc` und `soft_acc` und behaltet die weiche als `council`.
> 3. Speichert den Recall des weichen Rats auf den Testtagen als `soft_recall`.

<details><summary>Startcode</summary>

```python
from sklearn.ensemble import VotingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import recall_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

X = days.drop(columns=["date", "avalanche"])
y = days["avalanche"]

members = []        # (Name, Modell) für jedes Mitglied der Kommission

hard_acc = None
soft_acc = None
council = None      # der weich abstimmende Rat
soft_recall = None
```

</details>

**Musterlösung:**

```python
from sklearn.ensemble import VotingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import recall_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

X = days.drop(columns=["date", "avalanche"])
y = days["avalanche"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, stratify=y, random_state=6)

members = [
    ("logreg", make_pipeline(StandardScaler(), LogisticRegression())),
    ("knn", make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=25))),
    ("tree", DecisionTreeClassifier(max_depth=5, random_state=0)),
]
for name, m in members:
    print(name, round(m.fit(X_train, y_train).score(X_test, y_test), 3))

hard = VotingClassifier(members, voting="hard").fit(X_train, y_train)
hard_acc = hard.score(X_test, y_test)
council = VotingClassifier(members, voting="soft").fit(X_train, y_train)
soft_acc = council.score(X_test, y_test)
soft_recall = recall_score(y_test, council.predict(X_test))
print(round(hard_acc, 3), round(soft_acc, 3), round(soft_recall, 3))
```

**Geprüftes Ergebnis** (`_council_check(council, hard_acc, soft_acc, soft_recall)`):

```json
"agreed"
```

**Zeigt nach dem Lösen:**

> Allein liegen die Mitglieder bei 85,3 % (logistische Regression), 85,1 % (Nachbarn) und 85,9 % (Baum) richtig. Hart abgestimmt erreicht der Rat 86,0 %, weich abgestimmt 86,7 %, besser als jedes Mitglied und als die harte Abstimmung, weil ein Mitglied, das sich sicher ist, mehr zählt als eins, das rät.
>
> Aber bei der üblichen Schwelle von 0,5 erwischt der weiche Rat nur **56 %** der Lawinen. Ines' Nachricht kommt knisternd über Funk: „Eine verpasste Lawine kostet mehr als eine gesperrte Straße. Denkt daran am Fernschreiber.“

**Hinweise:**

1. Das Protokoll in der Mappe auf dem Tisch nennt die drei Mitglieder, und der Zettel an der Tür sagt, wie die Stelle ihre Tage aufteilt.
2. Mitglieder sind `(Name, Modell)`-Paare. Skalierte sind Pipelines: `make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=25))`. Der Baum ist `DecisionTreeClassifier(max_depth=5, random_state=0)`; ein Baum braucht keine Skalierung.
3. `VotingClassifier(members, voting="hard")` und `voting="soft"`, jeweils `.fit(X_train, y_train)` und `.score(X_test, y_test)`. `soft_recall = recall_score(y_test, council.predict(X_test))`.

### 6. Das Bulletin (Abschluss-Schloss)

**Übt:** Alles zusammen: ein Ensemble wählen, predict_proba und eine Entscheidungsschwelle nach den Kosten eines Fehlers, Recall und Accuracy auf ungesehenen Daten  
**Braucht:** 1. Ein Prognostiker (sein Ergebnis), 2. Die Kommission (sein Ergebnis), 3. Der Wald (sein Ergebnis), 4. Die Lehrlinge (sein Ergebnis), 5. Der Rat (sein Ergebnis), 🔒 4. Die Lehrlinge, 🔎 Der Bulletin-Standard, 🔎 Der Zettel an der Tür  
**Daten:** [records.py](../../content/rooms/ml-avalanche/data/records.py)

**Zahlenschloss** (öffnet mit `9556`):

> Der Fernschreiber ist gesperrt. Sein Tastenfeld will vier Ziffern, und auf dem Schild darüber steht: „Die beste Zahl an Lehrlingen, dann wie viele von 100 Lawinen der weiche Rat erwischt.“

**Aufgabe:**

> Der Fernschreiber. Es ist 5:40, und das Bulletin um 6:00 entscheidet, welche Hänge über der Passstraße heute gesperrt werden. `today` enthält die Messungen von heute früh für die fünf Hänge, unter denen die Straße verläuft, indiziert nach Hangnummer. Das Bulletin muss den Standard der Stelle an Tagen erfüllen, die es nie gesehen hat. Welche Hänge werden gesperrt?
>
> 1. Wählt eure Jury: ein Ensemble, trainiert, als `model`.
> 2. Ein Hang wird gesperrt, wenn die Lawinenwahrscheinlichkeit des Modells `threshold` erreicht. Wählt die Schwelle.
> 3. Speichert die Nummern der gesperrten Hänge als Liste, `closed`.

<details><summary>Startcode</summary>

```python
import numpy as np
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier, VotingClassifier
from sklearn.metrics import accuracy_score, recall_score
from sklearn.model_selection import train_test_split

print(today)

X = days.drop(columns=["date", "avalanche"])
y = days["avalanche"]

model = None      # eure Jury, trainiert
threshold = 0.5   # ab dieser Lawinenwahrscheinlichkeit wird ein Hang gesperrt
closed = []       # die Nummern der gesperrten Hänge
```

</details>

**Musterlösung:**

```python
import numpy as np
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import accuracy_score, recall_score
from sklearn.model_selection import train_test_split

X = days.drop(columns=["date", "avalanche"])
y = days["avalanche"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, stratify=y, random_state=6)

model = GradientBoostingClassifier(n_estimators=95, max_depth=5, random_state=0).fit(X_train, y_train)
p = model.predict_proba(X_test)[:, 1]
for t in [0.5, 0.4, 0.3, 0.25, 0.2, 0.15, 0.1, 0.05]:
    print(t, round(recall_score(y_test, p >= t), 3), round(accuracy_score(y_test, p >= t), 3))
threshold = 0.15

print(today)
risk = model.predict_proba(today[X.columns])[:, 1]
print(risk.round(2))
closed = [int(s) for s, r in zip(today.index, risk) if r >= threshold]
print(closed)
```

**Geprüftes Ergebnis** (`_bulletin_check(model, threshold, closed)`):

```json
"issued"
```

**Zeigt nach dem Lösen:**

> 6:00. Der Fernschreiber rattert das Bulletin heraus: Hänge 5, 7 und 12 gesperrt, die Passstraße offen, mit Begleitung durch die geräumten Abschnitte. Hang 7 wäre bei einer Schwelle von 0,5 offen geblieben; bei etwa einer Chance von eins zu drei geht er wahrscheinlich nicht ab, aber der Standard sagt, eine verpasste Lawine kostet mehr als ein gesperrter Hang.
>
> An Hangtagen, die sie nie gesehen hat, erwischt eure Jury mindestens 85 von 100 Lawinen. Kein einzelner Prognostiker könnte das: Der beste Baum der Stelle erwischt weniger und liegt öfter daneben. Um 6:20 knistert der Funk. Ines, von der anderen Seite: „Gelesen. Gute Jury. Ich komme rüber, sobald der Pflug durch ist.“

**Hinweise:**

1. Der gerahmte Standard an der Wand des Funkraums sagt, was das Bulletin schaffen muss. Jede Jury von heute Nacht kann das, aber nicht bei einer Schwelle von 0,5.
2. Trainiert eure Jury auf den Trainingstagen der Stelle und schaut euch Recall und Accuracy auf den Testtagen für Schwellen ab 0,5 abwärts an: `p = model.predict_proba(X_test)[:, 1]`, dann `recall_score(y_test, p >= t)` und `accuracy_score(y_test, p >= t)`. Wählt eine Schwelle mit etwas Luft bei beiden.
3. Zum Beispiel `model = GradientBoostingClassifier(n_estimators=95, max_depth=5, random_state=0)` und `threshold = 0.15`. Dann `risk = model.predict_proba(today[X.columns])[:, 1]` und `closed = [int(s) for s, r in zip(today.index, risk) if r >= threshold]`.

## Hinweise im Raum

### 🔎 Der Zettel an der Tür

*Gebraucht von: 1. Ein Prognostiker, 2. Die Kommission, 3. Der Wald, 4. Die Lehrlinge, 5. Der Rat, 6. Das Bulletin*

> An die Korktafel an der Tür gepinnt, in Ines' Handschrift:
>
> „Jedes Modell an dieser Stelle wird gleich getestet: ein Viertel der Tage zurückgehalten, `test_size=0.25`, geschichtet nach `avalanche`, damit die Testtage ihren fairen Anteil an Lawinen bekommen, und `random_state=6`, die Stunde des Bulletins. Werte auf Trainingstagen zählen nicht.“

### 🔎 Die Messtafel

*Gebraucht von: 3. Der Wald*

> Eine Kreidetafel in der Halle. Jeder Hangbericht führt die Messungen in dieser Reihenfolge:
>
> **1** `temp_change`: Änderung der Lufttemperatur über 24 Stunden, °C
> **2** `snowpack`: Höhe der gesetzten Schneedecke, cm
> **3** `wind`: stärkster Wind am Grat, km/h
> **4** `humidity`: relative Luftfeuchte, %
> **5** `slope_deg`: Steilheit des Hangs, Grad
> **6** `new_snow`: Neuschnee in 24 Stunden, cm
> **7** `aspect`: Ausrichtung des Hangs, Grad (0 Nord, 90 Ost)
> **8** `sun_hours`: Sonnenstunden am Vortag

### 🔎 Die Dienstbücher

*Gebraucht von: 1. Ein Prognostiker, 2. Die Kommission*

> Ein Regal mit abgegriffenen Dienstbüchern, eine Reihe pro Prognostiker, jeder Rücken beschriftet mit einem Namen und dem Winter, mit dem er beginnt:
>
> **A. Brunner**, ab 1987
> **K. Thaler**, ab 1994
> **M. Oberhofer**, ab 2003
> **S. Wieser**, ab 2011
> **L. Pichler**, ab 2019
>
> Eine Karte im letzten: „Jeder von ihnen hat auf die Winter geschworen, die er erlebt hat. — I.“

### 🔎 Das Plakat

*Gebraucht von: 3. Der Wald*

> Ein altes Plakat von einem Lawinenkurs, an den Ecken eingerollt. Fünf Köpfe um einen Tisch und in großen Buchstaben:
>
> **EINE JURY HILFT NUR, WENN IHRE MITGLIEDER VERSCHIEDEN DENKEN.**
>
> Kleingedruckt: „Zwölf Geschworene, die dieselben Akten in derselben Reihenfolge lesen, kommen zwölfmal zum selben Urteil.“

### 🔎 Die Lehrlingstafel

*Gebraucht von: 4. Die Lehrlinge*

> Eine Lochwand mit Namensschildern über der Werkbank und ein laminiertes Blatt:
>
> **LEHRLINGE**
> Jeder Lehrling lernt nur aus den Fehlern, die die vorigen noch machen.
> Die Regeln eines Lehrlings gehen höchstens **fünf Fragen tief**.
> Die Prüfung: ein Viertel der Trainingstage der Lehrlinge, beiseitegelegt auf dieselbe Weise, wie diese Stelle jeden Test beiseitelegt.

### 🔎 Das Protokoll der Kommission

*Gebraucht von: 5. Der Rat*

> Eine rote Mappe auf dem Tisch im Funkraum: das Protokoll der Gründungssitzung der Lawinenkommission.
>
> „Die Kommission hat drei Mitglieder, gewählt, weil sie verschieden denken:
> 1. eine logistische Regression,
> 2. eine Abstimmung der **25** ähnlichsten Tage in den Aufzeichnungen,
> beide auf standardisierten Messungen,
> 3. ein Entscheidungsbaum, der höchstens **fünf** Fragen stellt.
> Jedes Mitglied spricht einmal pro Hang.“

### 🔎 Der Bulletin-Standard

*Gebraucht von: 6. Das Bulletin*

> Gerahmt an der Wand des Funkraums, mit dem Siegel der Landesstelle:
>
> **STANDARD FÜR DAS BULLETIN DER PASSSTRASSE**
> Mindestens **85 von 100** Lawinen erwischen.
> Bei mindestens **80 von 100** Hängen richtig liegen.
> Ein Bulletin gibt eine Jury heraus, nie ein einzelner Prognostiker.

## Handbuch im Raum: 📖 Das Handbuch der Prognostikerin

**Stichproben und Aufteilungen:** [`train_test_split(X, y, stratify=y)`](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html), [`resample(X, y, random_state=…)`](https://scikit-learn.org/stable/modules/generated/sklearn.utils.resample.html)

**Bäume und Bagging:** [`DecisionTreeClassifier(max_depth=None)`](https://scikit-learn.org/stable/modules/generated/sklearn.tree.DecisionTreeClassifier.html), [`np.array([...]).mean(axis=0)`](https://numpy.org/doc/stable/reference/generated/numpy.mean.html), [`BaggingClassifier(n_estimators=100)`](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.BaggingClassifier.html)

**Random Forests:** [`RandomForestClassifier(max_features=, bootstrap=)`](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html), [`oob_score=True  forest.oob_score_`](https://scikit-learn.org/stable/modules/ensemble.html#random-forests-and-other-randomized-tree-ensembles), [`forest.feature_importances_`](https://scikit-learn.org/stable/modules/ensemble.html#feature-importance-evaluation)

**Boosting:** [`GradientBoostingClassifier(learning_rate=, n_estimators=, max_depth=)`](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.GradientBoostingClassifier.html), [`model.staged_predict_proba(X)`](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.GradientBoostingClassifier.html#sklearn.ensemble.GradientBoostingClassifier.staged_predict_proba), [`log_loss(y_true, proba)`](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.log_loss.html), `from helpers import show_plot`

**Abstimmen:** [`VotingClassifier(estimators, voting=)`](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.VotingClassifier.html), [`make_pipeline(StandardScaler(), model)`](https://scikit-learn.org/stable/modules/generated/sklearn.pipeline.make_pipeline.html), [`KNeighborsClassifier(n_neighbors=)  LogisticRegression()`](https://scikit-learn.org/stable/modules/generated/sklearn.neighbors.KNeighborsClassifier.html)

**Entscheidungen:** [`model.predict_proba(X)[:, 1]`](https://scikit-learn.org/stable/glossary.html#term-predict_proba), [`recall_score(y, pred)  accuracy_score(y, pred)`](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.recall_score.html)
