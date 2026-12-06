# Der Widerruf: Lösungsweg

<!-- Erzeugt mit `npm run walkthrough` aus dem Raum-Manifest und seinen Referenzlösungen. Nicht von Hand bearbeiten. -->

## Geschichte

> Später Abend in der Meeresstation. Diesen Herbst hat die Seegras-Gruppe von Maren Holt ein Paper veröffentlicht: Die Seegraswiesen an der Westküste haben sich in zwei Jahren um 34,2 % erholt. Vor einer Stunde hat der Editor der Zeitschrift geschrieben, dass ein Gutachter den Code der Gruppe laufen ließ und eine andere Zahl bekam, und dass das Paper widerrufen wird, wenn bis morgen um neun keine Antwort da ist.
>
> Maren ist auf einer Konferenz in Hobart und schläft tief. Ihr seid die neuen Postdocs der Gruppe. Der Laborrechner `holt-lab` enthält beide Repositorys, die Analyse in `~/eelgrass` und das Paper in `~/manuscript`, und jede und jeder von euch bekommt ein eigenes Terminal darauf, mit einer eigenen Kopie von beiden. Findet heraus, was passiert ist, und bringt es bis zum Morgen in Ordnung.

## Überblick

| # | Station | Übt | Braucht |
|---|---|---|---|
| 1 | Die eingereichte Fassung | Die Geschichte mit `git log --oneline --decorate` lesen, Tags mit `git tag`, eine alte Version auschecken (ein *detached HEAD*) und mit `git switch main` zurückkehren. | von Anfang an offen |
| 2 | Die falsche Zahl | Mit `git bisect` den Commit finden, der etwas kaputt gemacht hat (`start`, `good`, `bad`, `run`, `reset`), Exit-Codes als Test, `git show`, um den Commit zu lesen; oder `git log -p` und `git blame`. | von Anfang an offen |
| 3 | Lukas' verlorener Branch | Commits überleben ihren Branch: `git reflog` listet jede Stelle, an der HEAD war, und `git branch NAME COMMIT` setzt wieder einen Branchnamen auf einen Commit. | von Anfang an offen |
| 4 | Die fehlende Abbildung | Mit `git log --diff-filter=D --name-only` oder `git log -- PFAD` herausfinden, wann eine Datei gelöscht wurde, sie mit `git restore --source=COMMIT` oder `git checkout COMMIT -- PFAD` aus einem älteren Commit zurückholen, `git add` und `git commit`. | 🔎 Ausdruck des Papers |
| 5 | Zwei Autoren, ein Absatz | `git merge`, Konfliktmarker lesen (`<<<<<<<`, `=======`, `>>>>>>>`), einen Konflikt durch Bearbeiten der Datei lösen, `git add` und `git commit`, um den Merge abzuschließen, `git merge --abort`, um neu anzufangen. | 🔎 Klebezettel am Bildschirm |
| 6 | Antwort an die Zeitschrift (Abschluss-Schloss) | Einen veröffentlichten Commit mit `git revert` rückgängig machen, statt die Geschichte umzuschreiben, einen anderen Commit mit `git merge` oder `git cherry-pick` dazuholen, eine Version mit `git tag` markieren. | 2. Die falsche Zahl (sein Ergebnis), 3. Lukas' verlorener Branch (sein Ergebnis), 🔎 Die E-Mail des Editors |

**Rechner:** `postdoc@holt-lab`, einer pro Spieler, eingerichtet von [setup.sh](../../content/rooms/git-retraction/data/setup.sh)

## Stationen

### 1. Die eingereichte Fassung

**Übt:** Die Geschichte mit `git log --oneline --decorate` lesen, Tags mit `git tag`, eine alte Version auschecken (ein *detached HEAD*) und mit `git switch main` zurückkehren.  
**Braucht:** von Anfang an offen

**Aufgabe:**

> Auf dem Schreibtisch liegt ein Ausdruck des Papers. Als die Gruppe es eingereicht hat, hat sie die Version des Codes in `~/eelgrass` markiert, die seine Zahlen erzeugt hat. `./analyse.sh`, in diesem Ordner ausgeführt, gibt das Ergebnis aus.
>
> **Was hat die Analyse in der Version ausgegeben, mit der das Paper eingereicht wurde?** Gib die Zahl ein.

**Musterlösung:**

```bash
cd ~/eelgrass
git tag
git --no-pager log --oneline --decorate
git switch --detach paper-v1
./analyse.sh
git switch main
```

**Antwort:** `34.2`

**Zeigt nach dem Lösen:**

> Beim Tag `paper-v1` gab der Code die Zahl aus dem Paper aus. Auf `main` gibt er 12,9 % aus, die Zahl des Gutachters. Der Code war also richtig, als das Paper rausging, und seitdem hat ihn etwas verändert.

**Hinweise:**

1. `cd ~/eelgrass`, dann listet `git tag` die markierten Versionen, und `git log --oneline --decorate` zeigt, wo sie in der Geschichte stehen.
2. `git switch --detach TAG` (oder `git checkout TAG`) setzt die Dateien auf diese Version zurück. Führe dort `./analyse.sh` aus und kehre mit `git switch main` zurück.
3. `git switch --detach paper-v1 && ./analyse.sh && git switch main`

### 2. Die falsche Zahl

**Übt:** Mit `git bisect` den Commit finden, der etwas kaputt gemacht hat (`start`, `good`, `bad`, `run`, `reset`), Exit-Codes als Test, `git show`, um den Commit zu lesen; oder `git log -p` und `git blame`.  
**Braucht:** von Anfang an offen

**Aufgabe:**

> Auf `main` gibt `~/eelgrass/analyse.sh` eine andere Erholung aus als das Paper. Seit der Einreichung sind viele Commits dazugekommen, und nur einer davon hat die Zahl verändert.
>
> **Welcher Commit hat das Ergebnis verändert?** Gib die ersten sieben Zeichen seines Hashs ein.

**Musterlösung:**

```bash
cd ~/eelgrass
git bisect start main paper-v1
git bisect run sh -c './analyse.sh | grep -q "34.2 %"'
git bisect reset
```

**Antwort:** `663d2a7`

**Zeigt nach dem Lösen:**

> Der Übeltäter ist **663d2a7**, "Refactor analyse.sh: find the surveys by themselves": `${surveys[1]}` ist die *zweite* Erhebung, weil bash bei 0 zu zählen beginnt. Seitdem ist 2025 das Ausgangsjahr statt 2024.

**Hinweise:**

1. Du brauchst eine Version, die noch die Zahl aus dem Paper ausgibt: Die eingereichte Fassung auf dem Schreibtisch ist eine.
2. `git bisect start main paper-v1` startet eine binäre Suche zwischen einem schlechten und einem guten Commit. Führe bei jedem Schritt `./analyse.sh` aus und tippe `git bisect good` oder `git bisect bad`, bis git den ersten schlechten Commit nennt. `git bisect reset` beendet die Suche.
3. `git bisect run` erledigt die Schritte selbst mit einem Test, der für gut mit 0 endet: `git bisect start main paper-v1`, dann `git bisect run sh -c './analyse.sh \| grep -q "34.2 %"'`.

### 3. Lukas' verlorener Branch

**Übt:** Commits überleben ihren Branch: `git reflog` listet jede Stelle, an der HEAD war, und `git branch NAME COMMIT` setzt wieder einen Branchnamen auf einen Commit.  
**Braucht:** von Anfang an offen

**Aufgabe:**

> Auf Lukas' Bildschirm ist noch eine Nachricht von ihm offen, dem Studenten der Gruppe: *"Habe in der Erhebung von 2026 drei Zeilen gefunden, die doppelt eingefügt waren! Habe sie auf einem Branch korrigiert, `dedupe`, aber den Branch dann aus Versehen gelöscht, bevor ihn jemand gemergt hat. Sorry!"* Er hat in `~/eelgrass` auf diesem Rechner gearbeitet.
>
> **Hol den Branch `dedupe` zurück, sodass er auf Lukas' letzten Commit darauf zeigt.** Drücke dann **Prüfen**.

**Musterlösung:**

```bash
cd ~/eelgrass
git --no-pager reflog | head -8
git branch dedupe $(git reflog | grep -m 1 'commit: Remove three repeated rows' | cut -d' ' -f1)
git --no-pager log --oneline -1 dedupe
```

**Geprüftes Ergebnis** (was das Prüfskript ausgibt, [check-dedupe.sh](../../content/rooms/git-retraction/data/check-dedupe.sh)):

```text
dedupe: b45de9d Remove three repeated rows from the 2026 survey (Lukas Brandt)
```

**Zeigt nach dem Lösen:**

> Der Branch ist zurück. Sein letzter Commit, **b45de9d** "Remove three repeated rows from the 2026 survey", ist die Korrektur, die dem Paper noch fehlt: Mit den doppelten Zeilen war der Mittelwert von 2026 zu hoch.

**Hinweise:**

1. Ein gelöschter Branch verliert nur seinen Namen: Seine Commits bleiben wochenlang im Repository. `git branch` listet die Branches, die noch da sind.
2. `git reflog` listet jeden Commit, auf den HEAD gezeigt hat, den neuesten zuerst, mit dem, was passiert ist (commit, checkout). Lukas' Commits stehen direkt vor *checkout: moving from dedupe to main*.
3. `git branch dedupe HASH`, mit dem Hash der Reflog-Zeile *commit: Remove three repeated rows from the 2026 survey*.

### 4. Die fehlende Abbildung

**Übt:** Mit `git log --diff-filter=D --name-only` oder `git log -- PFAD` herausfinden, wann eine Datei gelöscht wurde, sie mit `git restore --source=COMMIT` oder `git checkout COMMIT -- PFAD` aus einem älteren Commit zurückholen, `git add` und `git commit`.  
**Braucht:** 🔎 Ausdruck des Papers

**Aufgabe:**

> Der Editor will außerdem die Daten hinter jeder Abbildung. In `~/manuscript` war die Datendatei zu Abbildung 2 da, als das Paper geschrieben wurde, aber jetzt ist sie weg.
>
> **Hol die Datendatei zu Abbildung 2 zurück nach `~/manuscript`, genau so, wie sie war, und committe sie auf `main`.** Drücke dann **Prüfen**.

**Musterlösung:**

```bash
cd ~/manuscript
git --no-pager log --oneline -- figures/fig2-cover.csv
git restore --source=7a96e87~1 figures/fig2-cover.csv
git add figures/fig2-cover.csv
git commit -q -m 'Bring back the data of figure 2'
```

**Geprüftes Ergebnis** (was das Prüfskript ausgibt, [check-figure.sh](../../content/rooms/git-retraction/data/check-figure.sh)):

```text
figures/fig2-cover.csv on main:
year,mean_cover_pct
2024,28.7
2025,34.1
2026,38.5
```

**Zeigt nach dem Lösen:**

> Die Daten von Abbildung 2 sind zurück: mittlere Bedeckung 28,7 % im Jahr 2024 und 38,5 % im Jahr 2026. Selbst mit den doppelten Zeilen passte die Abbildung im Paper zu ihrem eigenen Code.

**Hinweise:**

1. Die Bildunterschrift von Abbildung 2 im Ausdruck nennt ihre Datendatei.
2. `git log --oneline -- figures/fig2-cover.csv` listet die Commits, die die Datei berührt haben, den neuesten (das Löschen) zuerst. Der Commit vor dem Löschen hat sie noch: `COMMIT~1` oder `COMMIT^`.
3. `git restore --source=7a96e87~1 figures/fig2-cover.csv`, dann `git add figures/fig2-cover.csv` und `git commit -m 'Bring back the data of figure 2'`.

### 5. Zwei Autoren, ein Absatz

**Übt:** `git merge`, Konfliktmarker lesen (`<<<<<<<`, `=======`, `>>>>>>>`), einen Konflikt durch Bearbeiten der Datei lösen, `git add` und `git commit`, um den Merge abzuschließen, `git merge --abort`, um neu anzufangen.  
**Braucht:** 🔎 Klebezettel am Bildschirm

**Aufgabe:**

> In `~/manuscript` hat Maren das Paper auf ihrem Branch `maren-edits` überarbeitet, während Tomas auf `main` weitergeschrieben hat. Das korrigierte Paper braucht beides.
>
> **Merge `maren-edits` in `main` und löse die Konflikte so, wie Maren und Tomas es abgemacht haben.** Drücke dann **Prüfen**.

**Musterlösung:**

```bash
cd ~/manuscript
git switch main
git merge maren-edits
git show maren-edits:paper.md > /tmp/maren.md
git show main:paper.md > /tmp/tomas.md
awk 'NR == FNR { if (prev == "## Abstract" && NF) abstract = $0; if (NF) prev = $0; next } /^## Abstract$/ { print; getline; print; getline; print abstract; next } { print }' /tmp/maren.md /tmp/tomas.md > paper.md
git add paper.md
git commit -q --no-edit
git --no-pager show HEAD:paper.md
```

**Geprüftes Ergebnis** (was das Prüfskript ausgibt, [check-merge.sh](../../content/rooms/git-retraction/data/check-merge.sh)):

```text
maren-edits merged into main: yes
conflict markers in paper.md: none
Abstract: Eelgrass meadows on the west coast are recovering: within two years their mean cover grew by about a third.
Methods: We surveyed 36 plots at four sites each summer from 2024 to 2026; plots deeper than 3 m were left out, as they were surveyed with a different method.
```

**Zeigt nach dem Lösen:**

> Das Paper liest sich wieder gut: Marens Zusammenfassung, Tomas' Methoden. Nur die Zahl darin wartet noch auf die korrigierte Analyse.

**Hinweise:**

1. Ein Klebezettel am Bildschirm sagt, wie Maren und Tomas ihren Streit beilegen wollen.
2. `git switch main`, dann `git merge maren-edits`. git hält bei den Konflikten an: In `paper.md` stehen bei jedem die Zeilen von `main` zwischen `<<<<<<<` und `=======` und die von Maren zwischen `=======` und `>>>>>>>`. Behalte die richtige Zeile und lösche den Rest samt Markern (`nano paper.md`).
3. Dann `git add paper.md` und `git commit --no-edit`. Wenn die Datei durcheinandergerät, setzt `git merge --abort` alles zurück.

### 6. Antwort an die Zeitschrift (Abschluss-Schloss)

**Übt:** Einen veröffentlichten Commit mit `git revert` rückgängig machen, statt die Geschichte umzuschreiben, einen anderen Commit mit `git merge` oder `git cherry-pick` dazuholen, eine Version mit `git tag` markieren.  
**Braucht:** 2. Die falsche Zahl (sein Ergebnis), 3. Lukas' verlorener Branch (sein Ergebnis), 🔎 Die E-Mail des Editors

**Aufgabe:**

> Auf Marens Rechner ist die E-Mail des Editors offen, mit einer halb geschriebenen Antwort: *"Der Unterschied kommt von einem Fehler, der nach der Einreichung hineingekommen ist. Hier ist die korrigierte Version unseres Codes."*
>
> **Mach auf `main` in `~/eelgrass` den Commit rückgängig, der das Ergebnis verändert hat, hol Lukas' Korrektur für die doppelten Zeilen dazu und tagge das Ergebnis so, wie der Editor es verlangt.** Drücke dann **Prüfen**.

**Musterlösung:**

```bash
cd ~/eelgrass
git switch main
git revert --no-edit 663d2a7
git merge --no-edit b45de9d
./analyse.sh
git tag v1.1
```

**Geprüftes Ergebnis** (was das Prüfskript ausgibt, [check-release.sh](../../content/rooms/git-retraction/data/check-release.sh)):

```text
v1.1 builds on main: yes
analyse.sh at v1.1: recovery: 31.7 %
```

**Hinweise:**

1. Der Commit, der das Ergebnis verändert hat, kommt von der Station mit der falschen Zahl, Lukas' Korrektur von seinem verlorenen Branch, und der Name des Tags aus der E-Mail des Editors.
2. `git revert --no-edit HASH` fügt einen Commit hinzu, der einen anderen rückgängig macht. `git merge --no-edit HASH` (oder `git cherry-pick HASH`) holt Lukas' Commit dazu, auch wenn sein Branch noch gelöscht ist. Führe `./analyse.sh` aus, um die korrigierte Zahl zu sehen.
3. `git switch main`, `git revert --no-edit 663d2a7`, `git merge --no-edit b45de9d`, `git tag v1.1`.

## Hinweise im Raum

### 🔎 Die E-Mail des Editors

*Gebraucht von: 6. Antwort an die Zeitschrift*

> *Sehr geehrte Frau Dr. Holt, unser Gutachter hat Ihren Code (Branch main) ausgeführt und eine Erholung von 12,9 % erhalten, nicht die 34,2 % aus Ihrem Paper. Bitte erklären Sie den Unterschied bis morgen 9:00 Uhr und taggen Sie die korrigierte Version Ihres Codes mit **v1.1**. Andernfalls müssen wir das Paper widerrufen. Mit freundlichen Grüßen, der Editor, Journal of Coastal Ecology*

### 🔎 Klebezettel am Bildschirm

*Gebraucht von: 5. Zwei Autoren, ein Absatz*

> In zwei Handschriften. Maren: *"Merge meine Änderungen! Wenn wir uns in die Quere kommen: meine Zusammenfassung."* Darunter Tomas: *"OK, aber die Methoden bleiben meine."*

### 🔎 Ausdruck des Papers

*Gebraucht von: 4. Die fehlende Abbildung*

> *Eelgrass meadows recover after the 2023 die-off*, Seite 4: ein Balkendiagramm der mittleren Bedeckung pro Jahr. Die Bildunterschrift: **Figure 2.** Mean eelgrass cover per survey year. Daten: `figures/fig2-cover.csv`.

### 🔎 Gruppenfoto

*Gebraucht von: nur Atmosphäre*

> Vier Leute in Neoprenanzügen auf einem Boot, grinsend: Maren, Tomas, Priya und Lukas, Sommer 2026. Jemand hat darauf geschrieben: *"Plot P35, endlich wieder grün!"*

## Handbuch im Raum: 📖 Der git-Spickzettel des Labors

**Die Geschichte lesen:** [`git log --oneline --decorate --graph --all`](https://git-scm.com/docs/git-log), [`git log -- PATH  git log -p`](https://git-scm.com/docs/git-log), [`git show COMMIT`](https://git-scm.com/docs/git-show), [`git diff A B -- PATH`](https://git-scm.com/docs/git-diff), [`git blame FILE`](https://git-scm.com/docs/git-blame), [`HASH~1  HASH^`](https://git-scm.com/docs/gitrevisions)

**Versionen und Branches:** [`git tag  git tag NAME`](https://git-scm.com/docs/git-tag), [`git switch BRANCH  git switch --detach TAG`](https://git-scm.com/docs/git-switch), [`git branch  git branch NAME COMMIT`](https://git-scm.com/docs/git-branch), [`git reflog`](https://git-scm.com/docs/git-reflog)

**Einen schlechten Commit finden:** [`git bisect start BAD GOOD`](https://git-scm.com/docs/git-bisect), [`git bisect run COMMAND`](https://git-scm.com/docs/git-bisect)

**Dinge ändern:** [`git restore --source=COMMIT PATH`](https://git-scm.com/docs/git-restore), [`git add PATH  git commit -m 'message'`](https://git-scm.com/docs/git-commit), [`git merge BRANCH`](https://git-scm.com/docs/git-merge), [`git revert COMMIT`](https://git-scm.com/docs/git-revert), [`git cherry-pick COMMIT`](https://git-scm.com/docs/git-cherry-pick)
