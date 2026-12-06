# Der letzte Wärter: Lösungsweg

<!-- Erzeugt mit `npm run walkthrough` aus dem Raum-Manifest und seinen Referenzlösungen. Nicht von Hand bearbeiten. -->

## Geschichte

> Skarvholmen, ein Leuchtturm auf einer kahlen Schäre, zwei Stunden mit dem Boot vor der Küste. 31 Jahre lang war Edvin hier Wärter. Vor einer Woche ist er in Rente gegangen, und das Büro in der Stadt hat sein Konto gelöscht. Seitdem bleibt die Lampe dunkel: Ihre Steuerung, `beacon`, hat ihre Einstellungen verloren, und sonst kennt sie niemand.
>
> Das Boot hat euch, die Ablösung, am Steg abgesetzt und ist vor dem Sturm umgekehrt. Die Fähre *Skarv* fährt nach Einbruch der Dunkelheit an der Schäre vorbei, und sie braucht das Licht.
>
> Jeder Bildschirm im Turm ist ein Terminal auf `beacon`, und jede und jeder von euch bekommt ein eigenes. Ihr dürft `sudo` benutzen. Bringt die Lampe zum Leuchten.

## Überblick

| # | Station | Übt | Braucht |
|---|---|---|---|
| 1 | Drehmotor | `ls -l` lesen, der numerische Besitzer eines gelöschten Kontos, `chown` und `chmod` mit Oktalzahlen, `sudo` und `sudo -u`, die `#!`-Zeile, ein *bad interpreter*-Fehler durch Windows-Zeilenenden, `file` und `sed`. | 🔎 Klebezettel |
| 2 | Nebelhorn | Prozesse: `ps aux`, `pgrep -a`, `kill` und Signale (TERM, das ein Programm ignorieren darf, und KILL, das es nicht kann), warum `pkill` mit einem ungenauen Muster zu viel trifft, `sudo` für die Prozesse anderer Benutzer. | von Anfang an offen |
| 3 | Wetterstation | Ein erstes Skript: die Zeile `#!/bin/bash`, `chmod +x`, `~/bin`; Umleitungen: `>` überschreibt, `>>` hängt an, `2>` und `2>>` fangen Fehlermeldungen; eine Datei mit `nano` bearbeiten. | von Anfang an offen |
| 4 | Edvins Kiste | Archive: `tar -tzf`, um hineinzuschauen, `tar -xzf … -C`, um woanders auszupacken; symbolische Links: `ls -l` und `readlink`, ein Link ins Leere, `ln -sf`, um einen Link neu zu setzen. | 🔎 Wandkalender |
| 5 | Wärterbuch | Benutzer und Gruppen: die Felder von `/etc/passwd` (Name, ID, Home-Ordner, Login-Shell), `/etc/group` und seine Mitgliederliste, `id` und `getent`, Konten, die sich nicht anmelden können (`/usr/sbin/nologin`, `/bin/false`), und Mitglieder, die es nicht mehr gibt. | von Anfang an offen |
| 6 | Lampenpult (Abschluss-Schloss) | Eine Datei von root mit `sudo nano` bearbeiten, einen Befehl mit `sudo` als root ausführen, die fünf Einstellungen zusammensetzen. | 1. Drehmotor (sein Ergebnis), 2. Nebelhorn (sein Ergebnis), 3. Wetterstation (sein Ergebnis), 4. Edvins Kiste (sein Ergebnis), 5. Wärterbuch (sein Ergebnis) |

**Rechner:** `relief@beacon`, einer pro Spieler, eingerichtet von [setup.sh](../../content/rooms/linux-lighthouse/data/setup.sh)

## Stationen

### 1. Drehmotor

**Übt:** `ls -l` lesen, der numerische Besitzer eines gelöschten Kontos, `chown` und `chmod` mit Oktalzahlen, `sudo` und `sudo -u`, die `#!`-Zeile, ein *bad interpreter*-Fehler durch Windows-Zeilenenden, `file` und `sed`.  
**Braucht:** 🔎 Klebezettel

**Aufgabe:**

> Der Drehmotor dreht die Linse um die Lampe. Sein Skript ist `/opt/beacon/bin/rotate`, und der Lampendienst führt es als Benutzer `lampd` aus.
>
> **Mach das Skript fit für die Lampe.** Es soll dem Benutzer `lampd` und der Gruppe `lamp` gehören. `lampd` darf es lesen, ändern und ausführen, die Gruppe darf es lesen und ausführen, und sonst darf niemand etwas damit. Und es muss ohne Fehler laufen. Drücke dann **Prüfen**.

**Musterlösung:**

```bash
ls -l /opt/beacon/bin/rotate
sudo -u lampd /opt/beacon/bin/rotate
file /opt/beacon/bin/rotate
sudo sed -i 's/\r$//' /opt/beacon/bin/rotate
sudo chown lampd:lamp /opt/beacon/bin/rotate
sudo chmod 750 /opt/beacon/bin/rotate
sudo -u lampd /opt/beacon/bin/rotate
```

**Geprüftes Ergebnis** (was das Prüfskript ausgibt, [check-rotate.sh](../../content/rooms/linux-lighthouse/data/check-rotate.sh)):

```text
lampd:lamp 750
rotation motor: ok, one turn every 12 s
```

**Zeigt nach dem Lösen:**

> Die Linse beginnt sich zu drehen: eine volle Umdrehung alle 12 Sekunden. Für die Einstellungen der Lampe: **period=12**.

**Hinweise:**

1. Edvin hat einen Klebezettel am Motorgehäuse hinterlassen.
2. `ls -l /opt/beacon/bin/rotate` zeigt Besitzer, Gruppe und Rechte. `sudo chown lampd:lamp DATEI` ändert Besitzer und Gruppe, und `sudo chmod 750 DATEI` setzt die Rechte (7 = rwx, 5 = r-x, 0 = ---).
3. `file /opt/beacon/bin/rotate` meldet *CRLF line terminators*, und `sudo sed -i 's/\r$//' /opt/beacon/bin/rotate` entfernt sie. Probiere es mit `sudo -u lampd /opt/beacon/bin/rotate` aus.

### 2. Nebelhorn

**Übt:** Prozesse: `ps aux`, `pgrep -a`, `kill` und Signale (TERM, das ein Programm ignorieren darf, und KILL, das es nicht kann), warum `pkill` mit einem ungenauen Muster zu viel trifft, `sudo` für die Prozesse anderer Benutzer.  
**Braucht:** von Anfang an offen

**Aufgabe:**

> Das Nebelhorn tutet seit heute Morgen alle paar Sekunden, obwohl kein Fetzen Nebel zu sehen ist. Irgendwo auf `beacon` hängt ein Programm namens `foghorn`. Die Nebelwache, die die Sicht misst und das Horn bei Nebel einschaltet, muss weiterlaufen.
>
> **Bring das hängende Nebelhorn zum Schweigen, ohne die Nebelwache anzuhalten.** Drücke dann **Prüfen**.

**Musterlösung:**

```bash
pgrep -a fog
sudo kill $(pgrep -x foghorn)
pgrep -a fog
sudo kill -9 $(pgrep -x foghorn)
pgrep -a fog
```

**Geprüftes Ergebnis** (was das Prüfskript ausgibt, [check-foghorn.sh](../../content/rooms/linux-lighthouse/data/check-foghorn.sh)):

```text
foghorn: stopped
fogwatch: running
```

**Zeigt nach dem Lösen:**

> Stille. Die Nebelwache blinkt grün: Ab jetzt schaltet sie das Horn selbst ein, wenn Nebel aufzieht. Für die Einstellungen der Lampe: **horn=auto**.

**Hinweise:**

1. `ps aux \| grep fog` oder `pgrep -a fog` listet die Prozesse mit ihren Nummern (PIDs). Sie gehören `lampd`, deshalb braucht man zum Anhalten `sudo`.
2. `kill PID` schickt das Signal TERM, eine höfliche Bitte aufzuhören, die dieses Nebelhorn ignoriert. `kill -9 PID` (KILL) lässt sich nicht ignorieren. Vorsicht: `pkill fog` träfe jeden Prozess, in dessen Namen *fog* vorkommt.
3. `sudo kill -9 $(pgrep -x foghorn)`

### 3. Wetterstation

**Übt:** Ein erstes Skript: die Zeile `#!/bin/bash`, `chmod +x`, `~/bin`; Umleitungen: `>` überschreibt, `>>` hängt an, `2>` und `2>>` fangen Fehlermeldungen; eine Datei mit `nano` bearbeiten.  
**Braucht:** von Anfang an offen

**Aufgabe:**

> Die Wetterstation auf der Galerie antwortet auf `readsensors`. Ihre Messwerte gehören in ein Protokoll und ihre Fehlermeldungen in ein anderes, damit die Lampe weiß, welchen Sensoren sie trauen kann.
>
> **Schreib ein Skript `~/bin/log-weather`, das `readsensors` aufruft und dessen Messwerte ans Ende von `~/weather.log` und dessen Fehlermeldungen ans Ende von `~/sensor-errors.log` anhängt.** Es muss ausführbar sein und mit einer `#!`-Zeile beginnen. **Prüfen** führt es einmal aus und zeigt, was es angehängt hat.

**Musterlösung:**

```bash
readsensors
mkdir -p ~/bin
printf '#!/bin/bash\nreadsensors >> ~/weather.log 2>> ~/sensor-errors.log\n' > ~/bin/log-weather
chmod +x ~/bin/log-weather
~/bin/log-weather
cat ~/weather.log ~/sensor-errors.log
```

**Geprüftes Ergebnis** (was das Prüfskript ausgibt, [check-weather.sh](../../content/rooms/linux-lighthouse/data/check-weather.sh)):

```text
new in ~/weather.log:
temperature=3.8
pressure=978
wind_south=24
new in ~/sensor-errors.log:
readsensors: wind_north: no answer (anemometer offline)
on the screen:
```

**Zeigt nach dem Lösen:**

> `~/sensor-errors.log` sagt es deutlich: Der Windmesser im Norden ist tot, also muss die Lampe den Wind vom südlichen nehmen. Für die Einstellungen der Lampe: **wind=south**.

**Hinweise:**

1. Führe zuerst `readsensors` aus. Manche Zeilen sind Messwerte (Standardausgabe), manche Fehler (Standardfehlerausgabe): `readsensors > out.txt` zeigt, welche Zeilen in der Datei landen.
2. `mkdir -p ~/bin`, dann `nano ~/bin/log-weather` (Strg+O speichert, Strg+X beendet). Die erste Zeile ist `#!/bin/bash`, und `chmod +x ~/bin/log-weather` macht das Skript ausführbar.
3. Die zweite Zeile des Skripts: `readsensors >> ~/weather.log 2>> ~/sensor-errors.log`

### 4. Edvins Kiste

**Übt:** Archive: `tar -tzf`, um hineinzuschauen, `tar -xzf … -C`, um woanders auszupacken; symbolische Links: `ls -l` und `readlink`, ein Link ins Leere, `ln -sf`, um einen Link neu zu setzen.  
**Braucht:** 🔎 Wandkalender

**Aufgabe:**

> Die Lampe schaltet sich nach einem Zeitplan an und aus, den sie aus `/opt/beacon/etc/schedule` liest. Das ist ein Link in Edvins Home-Ordner, der mit seinem Konto gelöscht wurde. Bevor er ging, hat Edvin seine Dateien in ein Archiv gepackt, und das liegt jetzt in deinem Home-Ordner.
>
> **Pack das Archiv nach `/opt/beacon/share` aus und lass `/opt/beacon/etc/schedule` auf den Zeitplan zeigen, der zu dieser Jahreszeit gilt.** Drücke dann **Prüfen**.

**Musterlösung:**

```bash
ls -l /opt/beacon/etc/schedule
tar -tzf ~/edvin-files.tar.gz
sudo tar -xzf ~/edvin-files.tar.gz -C /opt/beacon/share
cat /opt/beacon/share/edvin/notes.txt
sudo ln -sf /opt/beacon/share/edvin/schedules/winter.txt /opt/beacon/etc/schedule
cat /opt/beacon/etc/schedule
```

**Geprüftes Ergebnis** (was das Prüfskript ausgibt, [check-schedule.sh](../../content/rooms/linux-lighthouse/data/check-schedule.sh)):

```text
schedule -> /opt/beacon/share/edvin/schedules/winter.txt
# Winter schedule (October to March) / Winterplan (Oktober bis März)
on=15:20
```

**Zeigt nach dem Lösen:**

> Die Uhr der Lampe klickt: an um 15:20, aus um 08:40. Für die Einstellungen der Lampe: **schedule=winter**.

**Hinweise:**

1. Welcher Zeitplan gilt, hängt vom Monat ab, und an der Wand hängt ein Kalender.
2. `tar -tzf ~/edvin-files.tar.gz` listet, was darin ist, und `sudo tar -xzf ~/edvin-files.tar.gz -C /opt/beacon/share` packt es dort aus. Edvins Notizen erklären die Zeitpläne.
3. `sudo ln -sf /opt/beacon/share/edvin/schedules/winter.txt /opt/beacon/etc/schedule`

### 5. Wärterbuch

**Übt:** Benutzer und Gruppen: die Felder von `/etc/passwd` (Name, ID, Home-Ordner, Login-Shell), `/etc/group` und seine Mitgliederliste, `id` und `getent`, Konten, die sich nicht anmelden können (`/usr/sbin/nologin`, `/bin/false`), und Mitglieder, die es nicht mehr gibt.  
**Braucht:** von Anfang an offen

**Aufgabe:**

> Die Lampe nimmt Befehle nur von ihrem Wärter an: einem Mitglied der Gruppe `lamp`, dessen Konto sich noch anmelden kann. Seit Edvin weg ist, weiß niemand, wer das ist.
>
> **Welches Konto ist jetzt der Wärter der Lampe?** Gib den Kontonamen ein.

**Musterlösung:**

```bash
getent group lamp
getent passwd lampd ferry edvin harbour
```

**Antwort:** `harbour`

**Zeigt nach dem Lösen:**

> Die Wärterin ist Ingrid, die Hafenmeisterin. Für die Einstellungen der Lampe: **keeper=harbour**.

**Hinweise:**

1. `getent group lamp` (oder `grep lamp /etc/group`) zeigt die Mitglieder der Gruppe nach dem letzten Doppelpunkt.
2. Jede Zeile von `/etc/passwd` endet mit der Login-Shell des Kontos. Ein Konto mit `/usr/sbin/nologin` oder `/bin/false` kann sich nicht anmelden, und ein Mitglied ohne Zeile in `/etc/passwd` gibt es nicht mehr. `getent passwd NAME` zeigt ein Konto.
3. `getent passwd lampd ferry edvin harbour`

### 6. Lampenpult (Abschluss-Schloss)

**Übt:** Eine Datei von root mit `sudo nano` bearbeiten, einen Befehl mit `sudo` als root ausführen, die fünf Einstellungen zusammensetzen.  
**Braucht:** 1. Drehmotor (sein Ergebnis), 2. Nebelhorn (sein Ergebnis), 3. Wetterstation (sein Ergebnis), 4. Edvins Kiste (sein Ergebnis), 5. Wärterbuch (sein Ergebnis)

**Aufgabe:**

> Oben im Laternenraum wartet die Lampensteuerung auf ihre Einstellungen. Sie stehen in `/etc/beacon/lamp.conf`, die nur root ändern darf, und `lampctl start` zündet die Lampe, sobald sie stimmen.
>
> **Trag die Einstellungen der Lampe ein und zünde die Lampe.** Drücke dann **Prüfen**.

**Musterlösung:**

```bash
sudo sed -i -e 's/^period=.*/period=12/' -e 's/^schedule=.*/schedule=winter/' -e 's/^wind=.*/wind=south/' -e 's/^horn=.*/horn=auto/' -e 's/^keeper=.*/keeper=harbour/' /etc/beacon/lamp.conf
cat /etc/beacon/lamp.conf
sudo lampctl start
lampctl status
```

**Geprüftes Ergebnis** (was das Prüfskript ausgibt, [check-lamp.sh](../../content/rooms/linux-lighthouse/data/check-lamp.sh)):

```text
Skarvholmen light: ON
```

**Hinweise:**

1. Jede der anderen fünf Stationen gibt eine Einstellung, sobald sie gelöst ist.
2. `sudo nano /etc/beacon/lamp.conf` öffnet die Datei als root (Strg+O speichert, Strg+X beendet). Schreib jeden Wert direkt hinter sein `=`.
3. Dann `sudo lampctl start`; `lampctl status` sagt, ob die Lampe brennt.

## Hinweise im Raum

### 🔎 Klebezettel

*Gebraucht von: 1. Drehmotor*

> Am Motorgehäuse, in Edvins Handschrift: *Habe rotate zu Hause auf dem Laptop bearbeitet. Wenn Linux über einen 'bad interpreter' meckert, sind die Zeilenenden des Laptops schuld! E.*

### 🔎 Wandkalender

*Gebraucht von: 4. Edvins Kiste*

> Ein Gezeitenkalender vom Hafenbüro, aufgeschlagen im **Dezember 2026**. Das heutige Datum ist rot eingekreist.

### 🔎 Abschiedskarte

*Gebraucht von: nur Atmosphäre*

> *31 Jahre auf Skarvholmen! Danke, Edvin, und genieß das Festland. Das Büro räumt am Freitag dein Konto auf.*

### 🔎 Funkspruch

*Gebraucht von: nur Atmosphäre*

> Im Funkbuch notiert: *Fähre Skarv an Skarvholmen: Wir passieren euch um 18:10. Bitte macht das Licht an.*

## Handbuch im Raum: 📖 Handbuch für Wärter: einen Linux-Rechner betreiben

**Benutzer und Gruppen:** [`/etc/passwd`](https://man7.org/linux/man-pages/man5/passwd.5.html), [`/etc/group`](https://man7.org/linux/man-pages/man5/group.5.html), [`id NAME`](https://man7.org/linux/man-pages/man1/id.1.html), [`getent passwd NAME  getent group NAME`](https://man7.org/linux/man-pages/man1/getent.1.html)

**Rechte:** [`ls -l`](https://man7.org/linux/man-pages/man1/ls.1.html), [`chmod 750 FILE  chmod u+x FILE`](https://man7.org/linux/man-pages/man1/chmod.1.html), [`chown USER:GROUP FILE`](https://man7.org/linux/man-pages/man1/chown.1.html), [`sudo COMMAND  sudo -u USER COMMAND`](https://www.sudo.ws/docs/man/sudo.man/)

**Skripte:** [`#!/bin/bash`](https://www.gnu.org/software/bash/manual/bash.html#Shell-Scripts), [`nano FILE`](https://www.nano-editor.org/dist/latest/nano.html), [`file FILE`](https://man7.org/linux/man-pages/man1/file.1.html), [`sed -i 's/OLD/NEW/' FILE`](https://www.gnu.org/software/sed/manual/sed.html#The-_0022s_0022-Command)

**Umleitungen:** [`COMMAND > FILE  COMMAND >> FILE`](https://www.gnu.org/software/bash/manual/bash.html#Redirections), [`COMMAND 2> FILE  COMMAND 2>> FILE`](https://www.gnu.org/software/bash/manual/bash.html#Redirections)

**Prozesse:** [`ps aux`](https://man7.org/linux/man-pages/man1/ps.1.html), [`pgrep -a NAME  pgrep -x NAME`](https://man7.org/linux/man-pages/man1/pgrep.1.html), [`kill PID  kill -9 PID`](https://man7.org/linux/man-pages/man7/signal.7.html)

**Archive und Links:** [`tar -tzf FILE.tar.gz`](https://www.gnu.org/software/tar/manual/tar.html), [`tar -xzf FILE.tar.gz -C FOLDER`](https://www.gnu.org/software/tar/manual/tar.html), [`ln -s TARGET LINK  ln -sf TARGET LINK`](https://man7.org/linux/man-pages/man1/ln.1.html)
