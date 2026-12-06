# Stromausfall: Lösungsweg

<!-- Erzeugt mit `npm run walkthrough` aus dem Raum-Manifest und seinen Referenzlösungen. Nicht von Hand bearbeiten. -->

## Geschichte

> Samstag, 6. Dezember, Nordhafen Hosting. Ihr seid die Praktikantinnen und Praktikanten der Nachtschicht, unten im Serverkeller bei eurer ersten Schicht. Um 23:47 hat der Sturm den Strom gekappt. Das Gebäude hat alles heruntergefahren bis auf zwei Rechner an der Batterie, und die Tür des Serverraums weist seitdem jeden Ausweis ab. Hier unten haben eure Handys kein Netz.
>
> Einer der beiden Rechner ist `door-ctl`, der Türrechner, und jeder Bildschirm im Keller ist noch an ihm angemeldet. Vor ihrem Urlaub hat euch Sanna, die Admin, gesagt: "Falls euch diese Tür je einsperrt: Ihr Panel nimmt eine Master-Passphrase. Ihre vier Wörter habe ich an vier Rechnern da unten versteckt."
>
> Jede und jeder von euch bekommt ein eigenes Terminal auf `door-ctl`. Kommt raus, bevor die Batterie leer ist.

## Überblick

| # | Station | Übt | Braucht |
|---|---|---|---|
| 1 | Sannas Schreibtisch | Sich bewegen: `pwd`, `ls`, `cd`, absolute und relative Pfade, versteckte Dateien mit `ls -a`, eine Datei mit `cat` lesen. | von Anfang an offen |
| 2 | Protokolldrucker | Ein Protokoll lesen: `head`, `tail`, `less`, suchen mit `grep`, Zeilennummern mit `grep -n`, zählen mit `grep -c`, Befehle mit einer Pipe `\|` verbinden. | 🔎 Wanduhr |
| 3 | USV-Konsole | Dateien mit `find -name` und einem Platzhalter finden, Fehlermeldungen mit `2>/dev/null` ausblenden, die `--help` eines Programms und seine Handbuchseite mit `man` lesen. | 1. Sannas Schreibtisch (sein Ergebnis) |
| 4 | Sicherheitsmonitor | Mit einer Pipe zählen: `grep -o`, `sort`, `uniq -c`, `sort -rn`, `head`; einen Wert in anderen Dateien mit `grep` oder `cat` nachschlagen. | von Anfang an offen |
| 5 | Ausweisschrank | Dateien verwalten: `mkdir`, mehrere Dateien mit `cp` kopieren, `rm`, Platzhalter, mit `grep -l` die Dateien finden, die ein Wort enthalten. | 🔎 Schwarzes Brett |
| 6 | Türpanel (Abschluss-Schloss) | Die vier Wörter zusammensetzen. | 2. Protokolldrucker (sein Ergebnis), 3. USV-Konsole (sein Ergebnis), 4. Sicherheitsmonitor (sein Ergebnis), 5. Ausweisschrank (sein Ergebnis) |

**Abschluss-Code:** `orbit tango pixel lemon`

**Rechner:** `intern@door-ctl`, einer pro Spieler, eingerichtet von [setup.sh](../../content/rooms/linux-basement/data/setup.sh)

## Stationen

### 1. Sannas Schreibtisch

**Übt:** Sich bewegen: `pwd`, `ls`, `cd`, absolute und relative Pfade, versteckte Dateien mit `ls -a`, eine Datei mit `cat` lesen.  
**Braucht:** von Anfang an offen

**Aufgabe:**

> Sannas Bildschirm ist noch an `door-ctl` angemeldet. Sie hinterlässt der Nachtschicht immer eine Übergabe im gemeinsamen Ordner `/srv/shared`.
>
> **Welches Rack läuft heute Nacht an der Batterie?** Gib seinen Namen ein.

**Musterlösung:**

```bash
cd /srv/shared/handover
ls
ls -a 2026-12-06
cat 2026-12-06/.night-shift.txt
```

**Antwort:** `gull`

**Zeigt nach dem Lösen:**

> Sannas Übergabe: Heute Nacht laufen nur der Türrechner und Rack **gull** an der Batterie.

**Hinweise:**

1. Die Einleitung sagt, welcher Tag heute ist. `cd /srv/shared` bringt dich in den gemeinsamen Ordner, und `ls` zeigt, was darin liegt.
2. `notes.txt` im Ordner von heute sagt, dass die Übergabe versteckt ist. Namen, die mit einem Punkt beginnen, zeigt erst `ls -a`.
3. `cat /srv/shared/handover/2026-12-06/.night-shift.txt`

### 2. Protokolldrucker

**Übt:** Ein Protokoll lesen: `head`, `tail`, `less`, suchen mit `grep`, Zeilennummern mit `grep -n`, zählen mit `grep -c`, Befehle mit einer Pipe `|` verbinden.  
**Braucht:** 🔎 Wanduhr

**Aufgabe:**

> Der Protokolldrucker an der Tür druckt, was `door-ctl` in `/var/log/doorctl/door.log` schreibt: jedes Durchziehen eines Ausweises an den Türen B1, B2 und L0. Seit der Strom weg ist, weist der Rechner alle ab.
>
> **Wie oft wurde an Tür B2 nach dem Stromausfall ein Ausweis abgewiesen?**

**Musterlösung:**

```bash
grep -n POWER /var/log/doorctl/door.log
tail -n +87 /var/log/doorctl/door.log | grep DENIED | grep -c door=B2
```

**Antwort:** `13`

**Zeigt nach dem Lösen:**

> Unter dem Papierfach des Druckers, in Sannas Handschrift: **1. Wort: ORBIT**.

**Hinweise:**

1. Die Wanduhr über der Tür ist stehen geblieben, als der Strom ausfiel.
2. Der Sturm hat den Strom mehr als einmal kurz unterbrochen. `grep -n POWER /var/log/doorctl/door.log` zeigt jede Stromzeile mit ihrer Zeilennummer, und `tail -n +NUMMER DATEI` gibt eine Datei ab dieser Zeile aus.
3. `tail -n +NUMMER /var/log/doorctl/door.log \| grep DENIED \| grep -c door=B2`, mit der Zeilennummer des Stromausfalls um 23:47.

### 3. USV-Konsole

**Übt:** Dateien mit `find -name` und einem Platzhalter finden, Fehlermeldungen mit `2>/dev/null` ausblenden, die `--help` eines Programms und seine Handbuchseite mit `man` lesen.  
**Braucht:** 1. Sannas Schreibtisch (sein Ergebnis)

**Aufgabe:**

> Die USV-Konsole zeigt ein einziges blinkendes Wort: *battery*. Jedes Rack hat irgendwo unter `/srv/inventory` eine Konfigurationsdatei, und die USV-Geräte (UPS) antworten dem Programm `upsctl`.
>
> **Wie viele Minuten hat die USV des Batterie-Racks von heute Nacht noch?**

**Musterlösung:**

```bash
find /srv/inventory -name '*gull*' 2>/dev/null
grep ups= /srv/inventory/hall-b/row-3/r07-gull.conf
upsctl --runtime north-2
```

**Antwort:** `38`

**Zeigt nach dem Lösen:**

> Seitlich an die Konsole geklebt: **2. Wort: TANGO**.

**Hinweise:**

1. Du brauchst den Namen des Batterie-Racks von heute Nacht, von Sannas Schreibtisch.
2. `find /srv/inventory -name '*NAME*'` findet die Konfigurationsdatei des Racks (`2>/dev/null` blendet die Zeilen *Permission denied* aus). Darin steht die USV, die das Rack versorgt. Im Archiv liegen nur alte Konfigurationen.
3. `upsctl --help` zeigt nur die üblichen Optionen, `man upsctl` alle (`q` beendet). Dann `upsctl --runtime north-2`.

### 4. Sicherheitsmonitor

**Übt:** Mit einer Pipe zählen: `grep -o`, `sort`, `uniq -c`, `sort -rn`, `head`; einen Wert in anderen Dateien mit `grep` oder `cat` nachschlagen.  
**Braucht:** von Anfang an offen

**Aufgabe:**

> Der Sicherheitsmonitor zeigt Ausweisnummern, nie Namen. Jemand war heute Nacht sehr beschäftigt.
>
> **Wessen Ausweis wurde heute Nacht am häufigsten durchgezogen, an irgendeiner Tür?** Gib den vollen Namen der Person ein.

**Musterlösung:**

```bash
grep -o 'badge=[0-9]*' /var/log/doorctl/door.log | sort | uniq -c | sort -rn | head -3
cat /srv/doorctl/backup/b-7031.badge
```

**Antwort:** `Olli Berg`

**Zeigt nach dem Lösen:**

> In den Rahmen des Monitors geritzt: **3. Wort: PIXEL**.

**Hinweise:**

1. Jede Zeile im Türprotokoll `/var/log/doorctl/door.log` nennt einen Ausweis. Die Ausweis-Sicherungen in `/srv/doorctl/backup` sagen, wem welcher gehört.
2. `grep -o 'badge=[0-9]*' DATEI` gibt von jeder Zeile nur den Ausweis aus. `sort \| uniq -c` zählt, wie oft jeder vorkommt, und `sort -rn` setzt die größte Zahl nach oben.
3. `grep -o 'badge=[0-9]*' /var/log/doorctl/door.log \| sort \| uniq -c \| sort -rn \| head -3`, dann `cat /srv/doorctl/backup/b-NUMMER.badge`.

### 5. Ausweisschrank

**Übt:** Dateien verwalten: `mkdir`, mehrere Dateien mit `cp` kopieren, `rm`, Platzhalter, mit `grep -l` die Dateien finden, die ein Wort enthalten.  
**Braucht:** 🔎 Schwarzes Brett

**Aufgabe:**

> Als der Strom ausfiel, hat `door-ctl` seine Allow-Liste verloren: die Liste der Ausweise, die die Türen öffnen dürfen. Seine Einstellungen liegen in `/srv/doorctl`, neben einer Sicherung jedes Ausweises.
>
> **Setze die Ausweise der Nachtschicht von heute wieder auf die Allow-Liste, und keine anderen.** Drücke dann **Prüfen**.

**Musterlösung:**

```bash
mkdir /srv/doorctl/allow
cd /srv/doorctl/backup
grep -l shift=night *.badge
cp $(grep -l shift=night *.badge) /srv/doorctl/allow/
rm /srv/doorctl/allow/b-7031.badge
ls /srv/doorctl/allow
```

**Geprüftes Ergebnis** (was das Prüfskript ausgibt, [check-allow.sh](../../content/rooms/linux-basement/data/check-allow.sh)):

```text
b-2208.badge  Ines Moreau
b-3315.badge  Tariq Haddad
b-4471.badge  Mei Lin
b-5902.badge  Ruth Okafor
b-9001.badge  Night-shift interns
```

**Zeigt nach dem Lösen:**

> Der Ausweisschrank piept und lädt die Liste neu. Innen auf seinem Deckel: **4. Wort: LEMON**.

**Hinweise:**

1. Lies das Schwarze Brett, bevor du etwas zurücklegst.
2. `cat /srv/doorctl/doorctl.conf` sagt, wohin die Allow-Liste gehört, und `mkdir` legt diesen Ordner neu an. `grep -l shift=night /srv/doorctl/backup/*.badge` listet die Ausweisdateien der Nachtschicht.
3. `cp DATEI1 DATEI2 ... /srv/doorctl/allow/` kopiert mehrere Dateien auf einmal. Lass den verlorenen Ausweis weg, oder entferne ihn danach mit `rm /srv/doorctl/allow/b-NUMMER.badge`.

### 6. Türpanel (Abschluss-Schloss)

**Übt:** Die vier Wörter zusammensetzen.  
**Braucht:** 2. Protokolldrucker (sein Ergebnis), 3. USV-Konsole (sein Ergebnis), 4. Sicherheitsmonitor (sein Ergebnis), 5. Ausweisschrank (sein Ergebnis)

**Aufgabe:**

> Das Panel neben der Tür des Serverraums hat eine kleine Tastatur und ein Display: *MASTER PASSPHRASE: _____ _____ _____ _____*.
>
> **Gib die vier Wörter der Master-Passphrase der Reihe nach ein, durch Leerzeichen getrennt.**

**Antwort:** `orbit tango pixel lemon`

**Hinweise:**

1. Der Protokolldrucker, die USV-Konsole, der Sicherheitsmonitor und der Ausweisschrank verraten je ein Wort, sobald sie gelöst sind.

## Hinweise im Raum

### 🔎 Wanduhr

*Gebraucht von: 2. Protokolldrucker*

> Eine runde Uhr über der Tür des Serverraums. Ihre Zeiger sind stehen geblieben, als der Strom ausfiel: **23:47**.

### 🔎 Schwarzes Brett

*Gebraucht von: 5. Ausweisschrank*

> Zwischen einem Kantinenplan und einem Flyer fürs Sommerfest angepinnt:
>
> **AUSWEIS VERLOREN.** Olli Berg hat am Freitag seinen Ausweis verloren. Die Haustechnik sperrt ihn am Montag. Bis dahin setzt ihn niemand wieder auf eine Türliste! *Sanna*

### 🔎 Sturmwarnung

*Gebraucht von: nur Atmosphäre*

> Ein Ausdruck vom Wetterdienst: **Sturmwarnung** für die Küste bis Sonntagmorgen. Böen bis 130 km/h, Stromausfälle wahrscheinlich.

### 🔎 Regeln für den Serverraum

*Gebraucht von: nur Atmosphäre*

> 1. Kein Essen und keine Getränke an den Racks.
> 2. Niemals etwas mit `rm` löschen, das du nicht selbst angelegt hast.
> 3. Tab vervollständigt Namen, und die Pfeiltaste nach oben holt deinen letzten Befehl zurück. Nutzt das!

## Handbuch im Raum: 📖 Handbuch der Nachtschicht: das Terminal

**Sich bewegen:** [`pwd`](https://man7.org/linux/man-pages/man1/pwd.1.html), [`ls  ls -a  ls -l`](https://man7.org/linux/man-pages/man1/ls.1.html), [`cd FOLDER`](https://www.gnu.org/software/bash/manual/bash.html#index-cd), [`/srv/shared  shared  ~`](https://man7.org/linux/man-pages/man7/path_resolution.7.html), [`Tab  ↑`](https://www.gnu.org/software/bash/manual/bash.html#Commands-For-Completion)

**Dateien lesen:** [`cat FILE`](https://man7.org/linux/man-pages/man1/cat.1.html), [`less FILE`](https://man7.org/linux/man-pages/man1/less.1.html), [`head -n 5 FILE  tail -n 5 FILE`](https://man7.org/linux/man-pages/man1/head.1.html), [`tail -n +20 FILE`](https://man7.org/linux/man-pages/man1/tail.1.html)

**Suchen und finden:** [`grep WORD FILE`](https://man7.org/linux/man-pages/man1/grep.1.html), [`grep -o 'badge=[0-9]*'`](https://man7.org/linux/man-pages/man1/grep.1.html), [`find FOLDER -name 'PATTERN'`](https://man7.org/linux/man-pages/man1/find.1.html), [`2>/dev/null`](https://www.gnu.org/software/bash/manual/bash.html#Redirections)

**Zählen mit Pipes:** [`COMMAND1 | COMMAND2`](https://www.gnu.org/software/bash/manual/bash.html#Pipelines), [`wc -l`](https://man7.org/linux/man-pages/man1/wc.1.html), [`sort  sort -rn`](https://man7.org/linux/man-pages/man1/sort.1.html), [`uniq -c`](https://man7.org/linux/man-pages/man1/uniq.1.html)

**Dateien verwalten:** [`mkdir FOLDER`](https://man7.org/linux/man-pages/man1/mkdir.1.html), [`cp FILE... FOLDER`](https://man7.org/linux/man-pages/man1/cp.1.html), [`mv FILE TARGET`](https://man7.org/linux/man-pages/man1/mv.1.html), [`rm FILE`](https://man7.org/linux/man-pages/man1/rm.1.html)

**Hilfe holen:** [`COMMAND --help`](https://www.gnu.org/prep/standards/html_node/_002d_002dhelp.html), [`man COMMAND`](https://man7.org/linux/man-pages/man1/man.1.html)
