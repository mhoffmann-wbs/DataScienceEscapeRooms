# Die Giftfeder von Wendelbach: Lösungsweg

<!-- Erzeugt mit `npm run walkthrough` aus dem Raum-Manifest und seinen Referenzlösungen. Nicht von Hand bearbeiten. -->

## Geschichte

> Dienstagnacht in Wendelbach, einem Dorf aus Hecken, Bienenstöcken und einer Post. Seit September landen anonyme Briefe in den Briefkästen: zwölf bisher, getippt auf der öffentlichen Schreibmaschine der Post, voller Vorwürfe über gekaufte Marmelade, geliehene Kürbisse und ungeschnittene Hecken. Am Samstag hält das Dorf seinen Marmeladenwettbewerb ab, und inzwischen redet niemand mehr mit irgendwem.
>
> Wachtmeisterin Nora Quill hat sich die alte Post für die Nacht geliehen. Die Briefe, ihre Umschläge und das Gemeindearchiv sind alle hier. „Fünf Namen auf meiner Liste“, sagt sie, „und einer davon schreibt diese Briefe. Ich will einen Namen, den die Richterin akzeptiert, keine Vermutung.“
>
> Ihr helft ihr. Dieser Raum lädt Python mit pandas und scikit-learn, das erste Rätsel, das ihr öffnet, braucht also einen Moment. Jeder Text ist auf Deutsch und auf Englisch da: Nehmt `"de"` oder `"en"`, je nachdem, was ihr lest.

## Überblick

| # | Station | Übt | Braucht |
|---|---|---|---|
| 1 | Die Umschläge | Reguläre Ausdrücke: Datumsangaben in drei Formaten mit re.search und Gruppen aus unordentlichem Text ziehen, mit pandas in Daten umwandeln, und eine Verschiebung um einen Tag nach einer Regel im Raum | 🔎 Die Karte am Briefkasten |
| 2 | Die Strichliste | Tokenisieren: str.split gegen einen Tokenizer mit regulärem Ausdruck, Kleinschreibung, Wörter zählen mit Counter, Stoppwörter, ein Balkendiagramm der Wortzahlen | von Anfang an offen |
| 3 | Die Schreibmaschine | CountVectorizer mit N-Grammen: Wendungen aus drei Wörtern, Stoppwörter in Wendungen behalten, Dokumenthäufigkeit mit binary=True gegen Gesamtzahlen, das Vokabular mit get_feature_names_out lesen | von Anfang an offen |
| 4 | Die Pinnwand | TF-IDF: warum es Wörter herabgewichtet, die jeder Text benutzt, Kosinus-Ähnlichkeit zwischen Texten, die durchschnittliche Ähnlichkeit jedes Texts zu den anderen, das schwerste Wort einer Zeile | von Anfang an offen |
| 5 | Theos Laptop | Ein Textklassifikator: warum fit_transform auf den Testtexten scheitert (ein neues Vokabular), den Vectorizer nur auf dem Trainingsteil trainieren, CountVectorizer und MultinomialNB in einer Pipeline, eine stratifizierte Aufteilung, Accuracy | 🔎 Theos Zettel |
| 6 | Der Asservatenschrank (Abschluss-Schloss) | Alles zusammen: ein Textklassifikator mit MultinomialNB in einer Pipeline, trainiert auf dem ganzen Archiv, geprüft an versiegelten Texten, Vorhersagen für neue Texte, das Mehrheitsurteil und der Ausreißer | 1. Die Umschläge (sein Ergebnis), 4. Die Pinnwand (sein Ergebnis), 🔒 4. Die Pinnwand, 🔎 Der Brief der Richterin, 🔎 Das Schwarze Brett der Gemeinde |

## Stationen

### 1. Die Umschläge

**Übt:** Reguläre Ausdrücke: Datumsangaben in drei Formaten mit re.search und Gruppen aus unordentlichem Text ziehen, mit pandas in Daten umwandeln, und eine Verschiebung um einen Tag nach einer Regel im Raum  
**Braucht:** 🔎 Die Karte am Briefkasten  
**Daten:** [letters.py](../../content/rooms/ml-letters/data/letters.py)

**Aufgabe:**

> Das Sortierregal am Schalter. Nora hat die zwölf Umschläge in seine Fächer gesteckt, einen pro Brief, und jeder hat einen Poststempel. Aber die Post hat diesen Herbst ihre Frankiermaschine gewechselt, und eine Woche dazwischen hat die Schalterkraft von Hand gestempelt, also sieht keiner ganz wie der andere aus. Wann wurden die Briefe eingeworfen?
>
> `envelopes` enthält den Text jedes Umschlags, so wie die Post ihn abgetippt hat, indiziert nach Briefnummer.
>
> 1. Schreibt eine Funktion `postmark(text)`, die das Datum des Poststempels im Text eines Umschlags findet und als String `"YYYY-MM-DD"` zurückgibt. Sie muss jede Art von Stempel lesen können: Sie wird auch an Umschlägen aus anderen Postsäcken ausprobiert.
> 2. Speichert den Tag, an dem jeder Brief eingeworfen wurde, in der Reihenfolge der Briefe, als Strings `"YYYY-MM-DD"` in `posted`.
> 3. Speichert den Wochentag, an dem sie eingeworfen wurden, als Namen wie `"Monday"` oder `"Montag"` in `weekday`.

<details><summary>Startcode</summary>

```python
import re

import pandas as pd

print(envelopes[1])


def postmark(text):
    """Das Datum des Poststempels auf einem Umschlag, als "YYYY-MM-DD"."""
    return None


posted = []      # der Tag, an dem jeder Brief eingeworfen wurde, "YYYY-MM-DD", in der Reihenfolge der Briefe
weekday = None   # der Wochentag, an dem sie eingeworfen wurden, z. B. "Monday" oder "Montag"
```

</details>

**Musterlösung:**

```python
import re

import pandas as pd


def postmark(text):
    """The postmark date on an envelope, as "YYYY-MM-DD"."""
    m = re.search(r"(\d{2})\.(\d{2})\.(\d{2})\b", text)      # old machine: 11.09.26
    if m:
        day, month, year = m.group(1), m.group(2), "20" + m.group(3)
    else:
        m = re.search(r"(\d{4})-(\d{2})-(\d{2})", text)      # new machine: 2026-10-16
        if m:
            year, month, day = m.groups()
        else:
            m = re.search(r"(\d{1,2})/(\d{1,2})/(\d{4})", text)   # hand stamp: 2/10/2026 or 09/10/2026
            day, month, year = m.groups()
    return f"{year}-{int(month):02d}-{int(day):02d}"


franked = pd.to_datetime(envelopes.map(postmark))
posted_on = franked - pd.Timedelta(days=1)   # franked the morning after they were posted
posted = [str(d.date()) for d in posted_on]
weekday = posted_on.dt.day_name().unique()[0]
print(posted)
print(weekday, "- first letter posted on", min(posted))
```

**Geprüftes Ergebnis** (`_postmarks_check(postmark, posted, weekday)`):

```json
"posted"
```

**Zeigt nach dem Lösen:**

> Jeder Brief ging an einem **Donnerstag** in den Briefkasten 1 an der Kirche St. Martin, der erste am **Donnerstag, 10. September**, der letzte diese Woche. Nora heftet die Daten neben das Schwarze Brett. „Donnerstagabends“, sagt sie. „Am Donnerstagabend ist das halbe Dorf unterwegs.“

**Hinweise:**

1. Seht euch ein paar Umschläge an: Es gibt drei Arten von Poststempeln, und Hausnummern, Postleitzahlen und Briefmarken haben auch Ziffern. Die Karte am roten Briefkasten neben der Tür sagt, wann die Post darin gestempelt wird.
2. Ein `re.search` pro Stempelart, jeweils mit Gruppen: `r"(\d{2})\.(\d{2})\.(\d{2})\b"` für `11.09.26`, `r"(\d{4})-(\d{2})-(\d{2})"` für `2026-10-16`, `r"(\d{1,2})/(\d{1,2})/(\d{4})"` für `2/10/2026`. Post wird am Morgen nach dem Einwerfen gestempelt, also zieht `pd.Timedelta(days=1)` ab.
3. Probiert in `postmark` die Muster nacheinander und baut `f"{year}-{int(month):02d}-{int(day):02d}"` (die zweistellige Jahreszahl ist `"20" + yy`). Dann `franked = pd.to_datetime(envelopes.map(postmark))`, `on = franked - pd.Timedelta(days=1)`, `posted = [str(d.date()) for d in on]` und `weekday = on.dt.day_name().unique()[0]`.

### 2. Die Strichliste

**Übt:** Tokenisieren: str.split gegen einen Tokenizer mit regulärem Ausdruck, Kleinschreibung, Wörter zählen mit Counter, Stoppwörter, ein Balkendiagramm der Wortzahlen  
**Braucht:** von Anfang an offen  
**Daten:** [letters.py](../../content/rooms/ml-letters/data/letters.py)

**Aufgabe:**

> Noras Schreibtisch. Sie hat angefangen, die Wörter der Briefe auf einer Strichliste zu zählen, nach zwei Briefen aufgegeben und die Briefe stattdessen in ihren Laptop getippt. Nach dessen Zählung sind die Lieblingswörter des Verfassers „Sie“, „die“, „Preisrichter“ und „den“. Auf welche Wörter kommt der Verfasser wirklich immer wieder zurück?
>
> `letters` enthält die zwölf Briefe, indiziert nach Briefnummer: `letters["de"]` auf Deutsch, `letters["en"]` auf Englisch. `stop_words["de"]` und `stop_words["en"]` listen die kleinen Wörter, die jeder benutzt.
>
> 1. Zählt, wie oft jedes Wort in allen zwölf Briefen vorkommt. Ein Wort ist dasselbe Wort, ob mit oder ohne Großbuchstaben oder Satzzeichen daneben.
> 2. Lasst die Stoppwörter weg.
> 3. Speichert die fünf häufigsten Wörter, das häufigste zuerst, als Liste kleingeschriebener Strings in `top`.

<details><summary>Startcode</summary>

```python
from collections import Counter

lang = "de"   # oder "en"

# Noras Zählung
counts = Counter()
for text in letters[lang]:
    counts.update(text.split())
print(counts.most_common(10))

top = []   # die fünf häufigsten Wörter, das häufigste zuerst
```

</details>

**Musterlösung:**

```python
import re
from collections import Counter

from helpers import show_bars

lang = "en"
stop = set(stop_words[lang])
counts = Counter()
for text in letters[lang]:
    words = re.findall(r"\w+", text.lower())   # lowercase, words without punctuation
    counts.update(w for w in words if w not in stop)
print(counts.most_common(10))
show_bars(dict(counts.most_common(10)), title="Words in the letters")

top = [w for w, n in counts.most_common(5)]
print(top)
```

**Geprüftes Ergebnis** (`_tally_check(top)`):

```json
"counted"
```

**Zeigt nach dem Lösen:**

> Die Briefe kommen immer wieder auf **Preisrichter, Preis, Marmelade, schämen** und **Wettbewerb** zurück: den Marmeladenwettbewerb am Samstag. Wer sie schreibt, dem liegt sehr viel daran, wer ihn gewinnt.

**Hinweise:**

1. `text.split()` schneidet nur an Leerzeichen, also zählen `Preis.`, `Preis,` und `Preis` als drei verschiedene Wörter, und die häufigsten Wörter jedes Texts sind die kleinen.
2. `re.findall(r"\w+", text.lower())` gibt die Wörter eines Texts kleingeschrieben und ohne Satzzeichen. Behaltet nur die, die nicht in `stop_words[lang]` stehen, dann `counts.update(...)`.
3. `stop = set(stop_words[lang])`; in der Schleife `counts.update(w for w in re.findall(r"\w+", text.lower()) if w not in stop)`; dann `top = [w for w, n in counts.most_common(5)]`. `show_bars(dict(counts.most_common(10)))` zeichnet sie.

### 3. Die Schreibmaschine

**Übt:** CountVectorizer mit N-Grammen: Wendungen aus drei Wörtern, Stoppwörter in Wendungen behalten, Dokumenthäufigkeit mit binary=True gegen Gesamtzahlen, das Vokabular mit get_feature_names_out lesen  
**Braucht:** von Anfang an offen  
**Daten:** [letters.py](../../content/rooms/ml-letters/data/letters.py)

**Aufgabe:**

> Die öffentliche Schreibmaschine in der Ecke, 20 Cent die Seite, auf der alle zwölf Briefe getippt wurden. Wer sie getippt hat, hat eine Redewendung aus drei Wörtern, die in einen Brief nach dem anderen rutscht. Welche Wendung ist es?
>
> 1. Findet jede Wendung aus drei Wörtern in den Briefen mit `CountVectorizer`.
> 2. Speichert die Wendung, die in den meisten Briefen vorkommt, in `phrase` und die Zahl der Briefe, in denen sie vorkommt, in `in_letters`.

<details><summary>Startcode</summary>

```python
import numpy as np
from sklearn.feature_extraction.text import CountVectorizer

lang = "de"   # oder "en"
print(letters[lang][1])

phrase = None       # die Wendung aus drei Wörtern, die in den meisten Briefen steht
in_letters = None   # in wie vielen Briefen sie vorkommt
```

</details>

**Musterlösung:**

```python
import numpy as np
from sklearn.feature_extraction.text import CountVectorizer

lang = "en"
vec = CountVectorizer(ngram_range=(3, 3), binary=True)   # every three-word phrase, 1 if a letter has it
X = vec.fit_transform(letters[lang])
in_how_many = np.asarray(X.sum(axis=0)).ravel()   # letters per phrase
names = vec.get_feature_names_out()
for i in in_how_many.argsort()[::-1][:5]:
    print(names[i], in_how_many[i])

best = in_how_many.argmax()
phrase = names[best]
in_letters = int(in_how_many[best])
```

**Geprüftes Ergebnis** (`_phrase_check(phrase, in_letters)`):

```json
"phrase"
```

**Zeigt nach dem Lösen:**

> **Glauben Sie mir**, in 8 der 12 Briefe. Nora liest es zweimal laut vor. „Das sagt jemand in Wendelbach“, murmelt sie. „Ich kann es fast hören.“

**Hinweise:**

1. `CountVectorizer(ngram_range=(3, 3))` macht aus jedem Brief Zählungen seiner Wendungen aus drei Wörtern. Behaltet diesmal die Stoppwörter: Sie gehören zur Wendung.
2. Eine Wendung, die in einem wütenden Brief viermal steht, steht trotzdem nur in einem Brief. `binary=True` zählt jede Wendung höchstens einmal pro Brief; dann gibt `X.sum(axis=0)` die Zahl der Briefe pro Wendung.
3. `vec = CountVectorizer(ngram_range=(3, 3), binary=True)`, `X = vec.fit_transform(letters[lang])`, `n = np.asarray(X.sum(axis=0)).ravel()`; dann `phrase = vec.get_feature_names_out()[n.argmax()]` und `in_letters = int(n.max())`.

### 4. Die Pinnwand

**Übt:** TF-IDF: warum es Wörter herabgewichtet, die jeder Text benutzt, Kosinus-Ähnlichkeit zwischen Texten, die durchschnittliche Ähnlichkeit jedes Texts zu den anderen, das schwerste Wort einer Zeile  
**Braucht:** von Anfang an offen  
**Daten:** [letters.py](../../content/rooms/ml-letters/data/letters.py)

**Aufgabe:**

> Die Pinnwand hinter dem Schalter. Nora hat alle zwölf Briefe aufgehängt und die, die ähnlich klingen, mit rotem Faden verbunden, bis der Faden aus war. Stammen sie alle aus derselben Feder? Welcher Brief ähnelt den anderen am wenigsten, und was verrät ihn?
>
> 1. Macht aus den Briefen TF-IDF-Vektoren mit `TfidfVectorizer` und vergleicht jedes Paar mit `cosine_similarity`.
> 2. Speichert die Nummer des Briefs mit der niedrigsten durchschnittlichen Ähnlichkeit zu den anderen elf in `odd`.
> 3. Speichert das Wort mit dem höchsten TF-IDF-Gewicht in diesem Brief in `telling`.

<details><summary>Startcode</summary>

```python
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

lang = "de"   # oder "en"

odd = None       # die Nummer des Briefs, der den anderen am wenigsten ähnelt
telling = None   # das Wort mit dem höchsten TF-IDF-Gewicht in diesem Brief
```

</details>

**Musterlösung:**

```python
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

lang = "en"
vec = TfidfVectorizer()
X = vec.fit_transform(letters[lang])
sim = cosine_similarity(X)
np.fill_diagonal(sim, np.nan)              # a letter is always like itself
mean_sim = np.nanmean(sim, axis=1)
print(dict(zip(letters.index, mean_sim.round(3))))

odd = int(letters.index[mean_sim.argmin()])
weights = X[list(letters.index).index(odd)].toarray().ravel()
telling = vec.get_feature_names_out()[weights.argmax()]
print(odd, telling)
```

**Geprüftes Ergebnis** (`_odd_check(odd, telling)`):

```json
"odd"
```

**Zeigt nach dem Lösen:**

> Brief **7** steht abseits, und sein schwerstes Wort ist **Motor**: Es geht um den Lieferwagen des Bäckers auf jemandes Bienenwiese, nicht um Marmelade. Dasselbe Papier, dieselbe Schreibmaschine, ein anderer Groll. Jemand hat sich hinter der Giftfeder versteckt. Nora schreibt die Nummer auf eine Karte und heftet sie an den Asservatenschrank.

**Hinweise:**

1. Einfache Zählungen werden von „Sie“ und „die“ beherrscht. TF-IDF multipliziert jede Zählung mit einem Gewicht, das sinkt, je mehr Briefe das Wort haben, also stechen die Wörter heraus, die einen Brief anders machen.
2. `sim = cosine_similarity(X)` ist eine 12 × 12-Tabelle. Jeder Brief ist mit sich selbst identisch, also setzt die Diagonale mit `np.fill_diagonal(sim, np.nan)` auf `nan`; dann ist `np.nanmean(sim, axis=1)` die durchschnittliche Ähnlichkeit jedes Briefs zu den anderen.
3. `vec = TfidfVectorizer()`, `X = vec.fit_transform(letters[lang])`; mit `mean_sim` aus Hinweis 2 `i = mean_sim.argmin()` und `odd = int(letters.index[i])`; dann `telling = vec.get_feature_names_out()[X[i].toarray().ravel().argmax()]`.

### 5. Theos Laptop

**Übt:** Ein Textklassifikator: warum fit_transform auf den Testtexten scheitert (ein neues Vokabular), den Vectorizer nur auf dem Trainingsteil trainieren, CountVectorizer und MultinomialNB in einer Pipeline, eine stratifizierte Aufteilung, Accuracy  
**Braucht:** 🔎 Theos Zettel  
**Daten:** [letters.py](../../content/rooms/ml-letters/data/letters.py)

**Aufgabe:**

> Der Paketschalter. Noras Neffe Theo hat seinen Laptop hiergelassen, mit einem Skript, das aus dem Gemeindearchiv lernen soll, wie jeder Verdächtige schreibt, und sich dann an Texten testet, die es nicht gesehen hat. Gestern lief es; heute bricht es mit einem Fehler ab. Repariert es: Wie oft nennt Theos Modell den richtigen Verfasser?
>
> `archive` enthält 140 Notizen, Aushänge und Karten aus dem Gemeindearchiv, 28 von jedem der fünf Verdächtigen: den Verfasser (`author`) und den Text in `de` und `en`.
>
> 1. Teilt das Archiv so auf, wie Theo es getan hat.
> 2. Steckt Theos Vectorizer und Klassifikator mit seinen Einstellungen in eine `Pipeline` namens `model` und trainiert sie auf dem Trainingsteil.
> 3. Speichert ihre Accuracy auf dem Testteil, als Anteil zwischen 0 und 1, in `acc`.

<details><summary>Startcode</summary>

```python
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

# Theos Skript
lang = "de"
X_train, X_test, y_train, y_test = train_test_split(archive[lang], archive["author"])

vec = CountVectorizer()
nb = MultinomialNB()
nb.fit(vec.fit_transform(X_train), y_train)
pred = nb.predict(vec.fit_transform(X_test))
print((pred == y_test).mean())

model = None   # Theos Vectorizer und Klassifikator als eine Pipeline, trainiert auf seinem Trainingsteil
acc = None     # ihre Accuracy auf seinem Testteil
```

</details>

**Musterlösung:**

```python
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

lang = "en"
X_train, X_test, y_train, y_test = train_test_split(
    archive[lang], archive["author"], test_size=0.25, stratify=archive["author"], random_state=52)

# The vectorizer learns its words from the training part only; the pipeline reuses them for the test part.
model = Pipeline([("words", CountVectorizer()), ("nb", MultinomialNB())])
model.fit(X_train, y_train)
acc = model.score(X_test, y_test)
print(round(acc, 3), int((model.predict(X_test) != y_test).sum()), "wrong of", len(X_test))
```

**Geprüftes Ergebnis** (`_trial_check(model, acc)`):

```json
"repaired"
```

**Zeigt nach dem Lösen:**

> Repariert nennt Theos Modell bei **33 der 35** Archivtexte, die es nie gesehen hat, den richtigen Verfasser (0,943). Wörter allein verraten einen Verfasser, sogar auf einer öffentlichen Schreibmaschine.

**Hinweise:**

1. Theos Zettel am Laptop sagt, wie er das Archiv aufgeteilt hat. Dann lest die Fehlermeldung: Was sagt sie über die Zahl der Features?
2. `vec.fit_transform(X_test)` lernt ein neues Vokabular aus den Testtexten, also hat die Testtabelle andere Spalten als die, auf denen das Modell trainiert wurde. Der Vectorizer muss seine Wörter aus dem Trainingsteil lernen und den Testteil nur mit `transform` umwandeln; eine `Pipeline` tut genau das. Theos Aufteilung: `test_size=0.25, stratify=archive["author"], random_state=52`.
3. `model = Pipeline([("words", CountVectorizer()), ("nb", MultinomialNB())])`, `model.fit(X_train, y_train)` und `acc = model.score(X_test, y_test)`.

### 6. Der Asservatenschrank (Abschluss-Schloss)

**Übt:** Alles zusammen: ein Textklassifikator mit MultinomialNB in einer Pipeline, trainiert auf dem ganzen Archiv, geprüft an versiegelten Texten, Vorhersagen für neue Texte, das Mehrheitsurteil und der Ausreißer  
**Braucht:** 1. Die Umschläge (sein Ergebnis), 4. Die Pinnwand (sein Ergebnis), 🔒 4. Die Pinnwand, 🔎 Der Brief der Richterin, 🔎 Das Schwarze Brett der Gemeinde  
**Daten:** [letters.py](../../content/rooms/ml-letters/data/letters.py)

**Zahlenschloss** (öffnet mit `10097`):

> Der Asservatenschrank hat ein fünfstelliges Vorhängeschloss. Auf einer Karte daneben, in Noras Handschrift: „Tag und Monat, an dem der erste Brief eingeworfen wurde, dann die Nummer des Briefs, der nicht dazugehört.“

**Aufgabe:**

> Im Schrank: die Fallakte und das Formular der Richterin mit einer leeren Zeile für einen Namen. Wer hat die anonymen Briefe geschrieben, und wer den einen, der nicht dazugehört?
>
> 1. Trainiert `model`: eine `Pipeline` aus einem Vectorizer und `MultinomialNB`, die die fünf Verdächtigen an ihren Wörtern unterscheidet, trainiert auf dem Gemeindearchiv.
> 2. Speichert den Verfasser, den euer Modell für die Briefe nennt, in `writer` und den, den es für den Brief nennt, der nicht dazugehört, in `copycat_by`, beide so geschrieben wie in `archive["author"]`.

<details><summary>Startcode</summary>

```python
from collections import Counter

from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

lang = "de"   # oder "en"
print(archive["author"].value_counts())

model = None        # eine Pipeline: ein Vectorizer, dann MultinomialNB, trainiert
writer = None       # wer die Briefe geschrieben hat, laut eurem Modell
copycat_by = None   # wer den Brief geschrieben hat, der nicht dazugehört, laut eurem Modell
```

</details>

**Musterlösung:**

```python
from collections import Counter

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

lang = "en"
model = Pipeline([("words", TfidfVectorizer()), ("nb", MultinomialNB())])
model.fit(archive[lang], archive["author"])

pred = model.predict(letters[lang])
print(dict(zip(letters.index, pred)))
writer = Counter(p for n, p in zip(letters.index, pred) if n != 7).most_common(1)[0][0]
copycat_by = pred[list(letters.index).index(7)]
print(writer, copycat_by)
```

**Geprüftes Ergebnis** (`_verdict_check(model, writer, copycat_by)`):

```json
"named"
```

**Zeigt nach dem Lösen:**

> Euer Modell nennt **Hollmann** für elf Briefe und **Lerch** für Brief 7, und bei den versiegelten Texten der Richterin nennt es mindestens neunmal von zehn den richtigen Verfasser.
>
> Um Mitternacht klopft Nora an die Tür der Organistin. Margit Hollmann öffnet im Morgenmantel und gesteht, bevor Nora ein Wort gesagt hat: Seit elf Jahren übergehen die Preisrichter ihr Quittengelee, glauben Sie mir, und irgendwer musste ja etwas sagen. Otto Lerch, der Imker, gibt am nächsten Morgen zu, dass er einen Brief über den Lieferwagen von Bruno Falk getippt hat, „wo doch sowieso alle welche geschrieben haben“. Nora schickt beide mit Entschuldigungen durchs Dorf. Am Samstag spielt Margit beim Wettbewerb die Orgel, Otto bringt den Preisrichtern Honig, Bruno parkt hinter der Bäckerei, und Wendelbach war noch nie so höflich.

**Hinweise:**

1. Der Brief der Richterin an der Wand neben dem Schrank sagt, was sie von einem Modell annimmt. Trainiert diesmal auf dem ganzen Archiv, nicht nur auf Theos Trainingsteil; das Schwarze Brett sagt, wer die fünf sind.
2. `model.predict(letters[lang])` nennt für jeden Brief einen Verfasser. Nehmt für `writer` den häufigsten Namen unter allen Briefen außer dem Ausreißer und für `copycat_by` den Namen für den Ausreißer allein.
3. `model = Pipeline([("words", TfidfVectorizer()), ("nb", MultinomialNB())]).fit(archive[lang], archive["author"])`, `pred = model.predict(letters[lang])`, `writer = Counter(p for n, p in zip(letters.index, pred) if n != 7).most_common(1)[0][0]` und `copycat_by = pred[6]`.

## Hinweise im Raum

### 🔎 Die Karte am Briefkasten

*Gebraucht von: 1. Die Umschläge*

> Ein Emailleschild am roten Briefkasten neben der Tür:
>
> **Kasten 1 · Kirche St. Martin**
> Leerung einmal täglich, morgens um 6:00, danach wird sofort gestempelt. Was ihr heute einwerft, wird morgen früh gestempelt.

### 🔎 Theos Zettel

*Gebraucht von: 5. Theos Laptop*

> Ein gelber Klebezettel auf dem Laptopdeckel, in Theos Krakelschrift:
>
> „Verfassertest! Ein Viertel des Archivs zurückgehalten (`test_size=0.25`), von jedem Verfasser derselbe Anteil (`stratify` nach Verfasser), `random_state=52`, unsere Hausnummer. Lief gestern!!“

### 🔎 Der Brief der Richterin

*Gebraucht von: 6. Der Asservatenschrank*

> Gerahmt an der Wand neben dem Schrank, auf Gerichtspapier:
>
> „Wachtmeisterin Quill, das Wort einer Maschine genügt mir, wenn sie es sich verdient hat. Ich habe in meinem Büro Texte Ihrer fünf Verdächtigen versiegelt, die in Wendelbach niemand gesehen hat. Wenn Ihr Modell bei mindestens **9 von 10** davon den richtigen Verfasser nennt, bringen Sie mir sein Urteil. Richterin I. Albrecht“

### 🔎 Das Schwarze Brett der Gemeinde

*Gebraucht von: 6. Der Asservatenschrank*

> Das Schwarze Brett der Gemeinde an der Tür. Zwischen einer entlaufenen Katze und dem Busfahrplan ein Plakat: **Donnerstagabende in Wendelbach**
>
> · 19:00 Chorprobe in St. Martin, an der Orgel: **Margit Hollmann**
> · 19:00 Lesekreis in der alten Schule, geleitet von **Hilde Brandauer**, Schulleiterin im Ruhestand
> · 20:00 Kegeln in der Krone: **Otto Lerch**, Imker, gegen **Bruno Falk**, Bäcker
> · Die Post hat bis 19:00 geöffnet: **Lene Kranich**, Posthalterin

## Handbuch im Raum: 📖 Das Handbuch der Wachtmeisterin

**Reguläre Ausdrücke und Datumsangaben:** [`re.search(r"pattern", text)`](https://docs.python.org/3/library/re.html#re.search), [`\d  \d{2}  \d{1,2}  \.  -  /  \b`](https://docs.python.org/3/howto/regex.html), [`m.group(1), m.groups()`](https://docs.python.org/3/library/re.html#re.Match.group), [`pd.to_datetime(values)`](https://pandas.pydata.org/docs/reference/api/pandas.to_datetime.html), [`pd.Timedelta(days=1)`](https://pandas.pydata.org/docs/reference/api/pandas.Timedelta.html), [`s.dt.day_name()`](https://pandas.pydata.org/docs/reference/api/pandas.Series.dt.day_name.html)

**Wörter:** [`text.lower(), text.split()`](https://docs.python.org/3/library/stdtypes.html#str.lower), [`re.findall(r"\w+", text)`](https://docs.python.org/3/library/re.html#re.findall), [`Counter(), c.update(words), c.most_common(n)`](https://docs.python.org/3/library/collections.html#collections.Counter), [`stop words`](https://scikit-learn.org/stable/modules/feature_extraction.html#stop-words), `show_bars(counts, title=)`

**Texte als Zahlen:** [`CountVectorizer(ngram_range=, binary=)`](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.CountVectorizer.html), [`X = vec.fit_transform(texts), vec.transform(texts)`](https://scikit-learn.org/stable/modules/feature_extraction.html#text-feature-extraction), [`X.sum(axis=0), X[i].toarray()`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.sum.html), [`TfidfVectorizer()`](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html), [`cosine_similarity(X)`](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html), [`np.fill_diagonal(a, np.nan), np.nanmean(a, axis=1)`](https://numpy.org/doc/stable/reference/generated/numpy.fill_diagonal.html), [`a.argmax(), a.argmin()`](https://numpy.org/doc/stable/reference/generated/numpy.argmax.html)

**Texte nach Verfasser sortieren:** [`train_test_split(X, y, test_size=, stratify=, random_state=)`](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html), [`MultinomialNB()`](https://scikit-learn.org/stable/modules/generated/sklearn.naive_bayes.MultinomialNB.html), [`Pipeline([("words", vec), ("nb", clf)])`](https://scikit-learn.org/stable/modules/generated/sklearn.pipeline.Pipeline.html), [`model.predict(texts), model.score(texts, y)`](https://scikit-learn.org/stable/modules/generated/sklearn.naive_bayes.MultinomialNB.html#sklearn.naive_bayes.MultinomialNB.predict)
