# Bestellschluss: Lösungsweg

<!-- Erzeugt mit `npm run walkthrough` aus dem Raum-Manifest und seinen Referenzlösungen. Nicht von Hand bearbeiten. -->

## Geschichte

> Krautbox, ein Kochboxen-Start-up in einer alten Lagerhallenküche in Kleeberg. Sonntag, 1. November, halb zwölf in der Nacht. Morgen um neun pitcht Gründerin Lena Fuchs bei Nordwind Ventures um das Geld, von dem die Küche lebt, und Folie 7 ihres Decks sagt es in großen grünen Buchstaben: Das Wachstum ist großartig.
>
> Kim, die Analystin, die aufgeschrieben hat, was jede Zahl bedeutet, ist im September gegangen, und seitdem hat niemand mehr etwas nachgeprüft. Lena hat euch das Büro und die Datenbank überlassen: jedes Konto, jede Bestellung und jeden Euro, der bis Samstagabend ins Marketing geflossen ist. Findet heraus, was die Zahlen wirklich sagen, bevor das Deck um Mitternacht rausgeht.

## Überblick

| # | Station | Übt | Braucht |
|---|---|---|---|
| 1 | Das Wand-Dashboard | Eine Kennzahl nach einer schriftlichen Definition: `COUNT(DISTINCT …)` pro Monat mit `strftime('%Y-%m', …)`, ohne stornierte und erstattete Bestellungen und ohne Testkonten | 🔎 Kims Whiteboard |
| 2 | Der Growth-Schreibtisch | Ein Conversion-Trichter: ein `LEFT JOIN`, der Anmeldungen ohne Bestellung behält, der Bestellfilter im `ON` statt im `WHERE`, Stufen zählen mit `SUM(Bedingung)` | 🔎 Das Trichterplakat, 🔎 Kims Whiteboard |
| 3 | Kims Schreibtisch | Monatliche Kohorten-Retention: Datumsrechnung mit `date(…, 'start of month', '+1 month')`, eine CTE aktiver Kunden-Monate, ein `LEFT JOIN` über zwei Spalten | 🔎 Kims Notizbuch, 🔎 Kims Whiteboard |
| 4 | Das Terminal an der Packstraße | Mittelwert und Median: `AVG` gegen den mittleren Wert, gefunden mit `ROW_NUMBER()` und `COUNT(*) OVER ()` (oder `median()`), ein aus zwei Spalten berechneter Wert, Zeilen mit einem Aggregat in einer Unterabfrage vergleichen | 🔎 Ein Zettel am Kühlschrank, 🔎 Kims Whiteboard |
| 5 | Der Marketing-Schreibtisch | Unit Economics pro Kanal: jede Tabelle für sich aggregieren, bevor man sie verbindet (ein Join monatlicher Zeilen an Kunden vervielfacht die Ausgaben), ganzzahlige Division, `ROUND` | 🔎 Die Zettelwand, 🔎 Das Trichterplakat, 🔎 Kims Whiteboard |
| 6 | Lenas Laptop (Abschluss-Schloss) | Behauptungen an schriftlichen Definitionen prüfen; Churn aus zwei Monaten aktiver Kunden mit einer CTE, die mit sich selbst verbunden wird | 1. Das Wand-Dashboard (sein Ergebnis), 2. Der Growth-Schreibtisch (sein Ergebnis), 3. Kims Schreibtisch (sein Ergebnis), 4. Das Terminal an der Packstraße (sein Ergebnis), 5. Der Marketing-Schreibtisch (sein Ergebnis), 🔒 1. Das Wand-Dashboard, 🔎 Der Pitch-Bildschirm, 🔎 Eine ausgedruckte E-Mail, 🔎 Kims Whiteboard |

**Abschluss-Code:** `245`

## Stationen

### 1. Das Wand-Dashboard

**Übt:** Eine Kennzahl nach einer schriftlichen Definition: `COUNT(DISTINCT …)` pro Monat mit `strftime('%Y-%m', …)`, ohne stornierte und erstattete Bestellungen und ohne Testkonten  
**Braucht:** 🔎 Kims Whiteboard  
**Daten:** [krautbox.sql](../../content/rooms/sql-metrics/data/krautbox.sql)

**Aufgabe:**

> Ein Fernseher an der Wand der Pitch-Ecke zeigt eine riesige grüne Zahl: KUNDEN 1.026. Sie steigt mit jedem neuen Konto, und seit Kim weg ist, hat niemand mehr dahintergeschaut. Lena will wissen, wie viele Leute Krautbox wirklich nutzen.
>
> Wie viele aktive Kunden hatte Krautbox in jedem Monat des Jahres 2026? Zeigt den Monat als `YYYY-MM` und die Zahl der aktiven Kunden, den frühesten zuerst.

<details><summary>Startcode</summary>

```sql
-- Die Tabellen und ihre Spalten stehen links. Probiert:
SELECT *
FROM orders
LIMIT 5;
```

</details>

**Musterlösung:**

```sql
SELECT strftime('%Y-%m', o.order_date) AS month,
       COUNT(DISTINCT o.customer_id) AS active_customers
FROM orders AS o
JOIN customers AS c ON c.customer_id = o.customer_id
WHERE o.status = 'delivered'
  AND c.email NOT LIKE '%@krautbox.de'
GROUP BY month
ORDER BY month;
```

**Geprüftes Ergebnis** (Zeilen, Spaltennamen egal, in dieser Reihenfolge):

```json
[["2026-01",30],["2026-02",45],["2026-03",67],["2026-04",83],["2026-05",121],["2026-06",134],["2026-07",154],["2026-08",237],["2026-09",264],["2026-10",314]]
```

**Zeigt nach dem Lösen:**

> Aktive Kunden pro Monat, Januar bis Oktober 2026: 30, 45, 67, 83, 121, 134, 154, 237, 264 und **314**.

**Hinweise:**

1. Kims Whiteboard im Büro sagt, wann ein Kunde aktiv ist, welche Bestellungen zählen und welche Konten nie zählen. Der Fernseher zählt Konten; ihr braucht Kunden mit Bestellungen.
2. Verbindet `orders` mit `customers`, um die E-Mail zu sehen, behaltet die Bestellungen, die zählen (`o.status = 'delivered'` und `c.email NOT LIKE '%@krautbox.de'`), gruppiert nach `strftime('%Y-%m', o.order_date)` und zählt jeden Kunden einmal pro Monat: `COUNT(DISTINCT o.customer_id)`.
3. `SELECT strftime('%Y-%m', o.order_date) AS month, COUNT(DISTINCT o.customer_id) AS active_customers FROM orders AS o JOIN customers AS c ON c.customer_id = o.customer_id WHERE o.status = 'delivered' AND c.email NOT LIKE '%@krautbox.de' GROUP BY month ORDER BY month;`

### 2. Der Growth-Schreibtisch

**Übt:** Ein Conversion-Trichter: ein `LEFT JOIN`, der Anmeldungen ohne Bestellung behält, der Bestellfilter im `ON` statt im `WHERE`, Stufen zählen mit `SUM(Bedingung)`  
**Braucht:** 🔎 Das Trichterplakat, 🔎 Kims Whiteboard  
**Daten:** [krautbox.sql](../../content/rooms/sql-metrics/data/krautbox.sql)

**Aufgabe:**

> Jonas, der sich ums Wachstum kümmert, hat seinen gebogenen Monitor angelassen: ein Trichterdiagramm, noch ohne eine einzige Zahl.
>
> Wie weit kommen die Leute, die sich anmelden? Zeigt in einer Zeile, wie viele Leute jede Stufe des Krautbox-Trichters erreicht haben, von der ersten Stufe bis zur letzten.

<details><summary>Startcode</summary>

```sql
-- Die Tabellen und ihre Spalten stehen links. Probiert:
SELECT *
FROM customers
LIMIT 5;
```

</details>

**Musterlösung:**

```sql
WITH per_person AS (
  SELECT c.customer_id, COUNT(o.order_id) AS orders
  FROM customers AS c
  LEFT JOIN orders AS o
    ON o.customer_id = c.customer_id AND o.status = 'delivered'
  WHERE c.email NOT LIKE '%@krautbox.de'
  GROUP BY c.customer_id
)
SELECT COUNT(*) AS signups,
       SUM(orders >= 1) AS customers,
       SUM(orders >= 2) AS regulars
FROM per_person;
```

**Geprüftes Ergebnis** (Zeilen, Spaltennamen egal, in beliebiger Reihenfolge):

```json
[[1020,658,280]]
```

**Zeigt nach dem Lösen:**

> Von **1.020** Anmeldungen wurden **658** zu Kunden und **280** zu Stammkunden.

**Hinweise:**

1. Das Plakat an der Bürowand nennt die Stufen des Trichters, und Kims Whiteboard sagt, welche Bestellungen und Konten zählen. Beginnt mit einer Zeile pro Person, die sich angemeldet hat, und der Zahl ihrer Bestellungen, die zählen.
2. Ein einfaches `JOIN` verliert alle ohne Bestellung, und ein `LEFT JOIN` mit anschließendem `WHERE o.status = 'delivered'` ebenso: Bei diesen Leuten ist `o.status` `NULL`. Setzt die Statusprüfung in den Join, `LEFT JOIN orders AS o ON o.customer_id = c.customer_id AND o.status = 'delivered'`, zählt mit `COUNT(o.order_id)` in einer CTE und dann `SUM(orders >= 1)` und `SUM(orders >= 2)`.
3. `WITH per_person AS (SELECT c.customer_id, COUNT(o.order_id) AS orders FROM customers AS c LEFT JOIN orders AS o ON o.customer_id = c.customer_id AND o.status = 'delivered' WHERE c.email NOT LIKE '%@krautbox.de' GROUP BY c.customer_id) SELECT COUNT(*) AS signups, SUM(orders >= 1) AS customers, SUM(orders >= 2) AS regulars FROM per_person;`

### 3. Kims Schreibtisch

**Übt:** Monatliche Kohorten-Retention: Datumsrechnung mit `date(…, 'start of month', '+1 month')`, eine CTE aktiver Kunden-Monate, ein `LEFT JOIN` über zwei Spalten  
**Braucht:** 🔎 Kims Notizbuch, 🔎 Kims Whiteboard  
**Daten:** [krautbox.sql](../../content/rooms/sql-metrics/data/krautbox.sql)

**Aufgabe:**

> Kims Laptop steht noch auf ihrem Schreibtisch, offen bei einer leeren Tabelle namens KOHORTEN.
>
> Bestellen die Leute, die sich anmelden, weiter? Zeigt für jede Anmelde-Kohorte von Januar bis September 2026 die Kohorte als `YYYY-MM`, ihre Größe und wie viele von ihr in Monat 1 gehalten wurden, die früheste zuerst.

<details><summary>Startcode</summary>

```sql
-- Die Tabellen und ihre Spalten stehen links. Probiert:
SELECT *
FROM customers
LIMIT 5;
```

</details>

**Musterlösung:**

```sql
WITH active AS (
  SELECT DISTINCT o.customer_id, strftime('%Y-%m', o.order_date) AS month
  FROM orders AS o
  JOIN customers AS c ON c.customer_id = o.customer_id
  WHERE o.status = 'delivered' AND c.email NOT LIKE '%@krautbox.de'
),
cohorts AS (
  SELECT customer_id,
         strftime('%Y-%m', signup_date) AS cohort,
         strftime('%Y-%m', signup_date, 'start of month', '+1 month') AS month_1
  FROM customers
  WHERE email NOT LIKE '%@krautbox.de'
)
SELECT k.cohort, COUNT(*) AS size, COUNT(a.customer_id) AS retained
FROM cohorts AS k
LEFT JOIN active AS a ON a.customer_id = k.customer_id AND a.month = k.month_1
WHERE k.cohort <= '2026-09'
GROUP BY k.cohort
ORDER BY k.cohort;
```

**Geprüftes Ergebnis** (Zeilen, Spaltennamen egal, in dieser Reihenfolge):

```json
[["2026-01",51,19],["2026-02",55,21],["2026-03",58,24],["2026-04",72,29],["2026-05",75,26],["2026-06",79,33],["2026-07",82,38],["2026-08",156,31],["2026-09",184,45]]
```

**Zeigt nach dem Lösen:**

> In Monat 1 gehalten, nach Kohorte: Januar 19 von 51 (37 %), Februar 21 von 55 (38 %), März 24 von 58 (41 %), April 29 von 72 (40 %), Mai 26 von 75 (35 %), Juni 33 von 79 (42 %), Juli 38 von 82 (46 %), August 31 von 156 (20 %), September 45 von 184 (24 %).

**Hinweise:**

1. Kims schwarzes Notizbuch liegt auf dem Stahlregal an der Packstraße: Es sagt, was eine Kohorte und die Retention in Monat 1 sind. Wann ein Kunde aktiv ist, steht auf ihrem Whiteboard.
2. Baut zwei CTEs: `active` mit einer Zeile pro Kunde und Monat, in dem er aktiv war (`SELECT DISTINCT customer_id, strftime('%Y-%m', order_date) …`), und `cohorts` mit der Kohorte jeder Anmeldung und dem Monat danach. Für diesen Monat geht `date(signup_date, '+1 month')` am Monatsende schief (vom 31. Januar landet es am 3. März); `date(signup_date, 'start of month', '+1 month')` geht zuerst auf den 1. Verbindet die beiden dann mit `LEFT JOIN` über Kunde und Monat, damit Kohortenmitglieder ohne Bestellung in der Größe mitzählen.
3. `WITH active AS (SELECT DISTINCT o.customer_id, strftime('%Y-%m', o.order_date) AS month FROM orders AS o JOIN customers AS c ON c.customer_id = o.customer_id WHERE o.status = 'delivered' AND c.email NOT LIKE '%@krautbox.de'), cohorts AS (SELECT customer_id, strftime('%Y-%m', signup_date) AS cohort, strftime('%Y-%m', signup_date, 'start of month', '+1 month') AS month_1 FROM customers WHERE email NOT LIKE '%@krautbox.de') SELECT k.cohort, COUNT(*) AS size, COUNT(a.customer_id) AS retained FROM cohorts AS k LEFT JOIN active AS a ON a.customer_id = k.customer_id AND a.month = k.month_1 WHERE k.cohort <= '2026-09' GROUP BY k.cohort ORDER BY k.cohort;`

### 4. Das Terminal an der Packstraße

**Übt:** Mittelwert und Median: `AVG` gegen den mittleren Wert, gefunden mit `ROW_NUMBER()` und `COUNT(*) OVER ()` (oder `median()`), ein aus zwei Spalten berechneter Wert, Zeilen mit einem Aggregat in einer Unterabfrage vergleichen  
**Braucht:** 🔎 Ein Zettel am Kühlschrank, 🔎 Kims Whiteboard  
**Daten:** [krautbox.sql](../../content/rooms/sql-metrics/data/krautbox.sql)

**Aufgabe:**

> Das Terminal an der Packstraße druckt ein Etikett für jede Box, die die Küche verlässt. Die meisten Boxen auf den Paletten sind kleine.
>
> Was ist eine typische Bestellung im Oktober wert? Zeigt in einer Zeile den Mittelwert der Bestellwerte im Oktober und ihren Median, beide auf Cent gerundet, und wie viele dieser Bestellungen mehr wert sind als der Mittelwert.

<details><summary>Startcode</summary>

```sql
-- Die Tabellen und ihre Spalten stehen links. Probiert:
SELECT *
FROM orders
LIMIT 5;
```

</details>

**Musterlösung:**

```sql
WITH october AS (
  SELECT o.total - o.voucher AS value
  FROM orders AS o
  JOIN customers AS c ON c.customer_id = o.customer_id
  WHERE o.status = 'delivered'
    AND c.email NOT LIKE '%@krautbox.de'
    AND o.order_date BETWEEN '2026-10-01' AND '2026-10-31'
),
ranked AS (
  SELECT value,
         ROW_NUMBER() OVER (ORDER BY value) AS rn,
         COUNT(*) OVER () AS n
  FROM october
)
SELECT
  (SELECT ROUND(AVG(value), 2) FROM october) AS mean,
  (SELECT ROUND(AVG(value), 2) FROM ranked WHERE rn IN ((n + 1) / 2, (n + 2) / 2)) AS median,
  (SELECT COUNT(*) FROM october WHERE value > (SELECT AVG(value) FROM october)) AS above_mean;
```

**Geprüftes Ergebnis** (Zeilen, Spaltennamen egal, in beliebiger Reihenfolge):

```json
[[63.87,39.33,78]]
```

**Zeigt nach dem Lösen:**

> Die Bestellungen im Oktober: Mittelwert **63,87 €**, Median **39,33 €**. Nur 78 von 480 Bestellungen sind mehr wert als der Mittelwert: Ein paar große Büro-Catering-Bestellungen ziehen ihn nach oben.

**Hinweise:**

1. Ein Zettel am Getränkekühlschrank in der Testküche sagt, was der Wert einer Bestellung ist, und Kims Whiteboard sagt, welche Bestellungen zählen. Mittelwert und Median derselben Bestellungen können weit auseinanderliegen.
2. Steckt die Werte in eine CTE: `SELECT o.total - o.voucher AS value …`, mit den Bestellungen aus dem Oktober, die zählen. Dieses SQLite hat `median(value)`, viele Datenbanken aber nicht; der übertragbare Weg nummeriert die Werte mit `ROW_NUMBER() OVER (ORDER BY value)` und `COUNT(*) OVER ()` und mittelt die mittlere Zeile oder die beiden mittleren Zeilen (`rn IN ((n + 1) / 2, (n + 2) / 2)`). Bei einer geraden Zahl von Bestellungen ist eine einzelne mittlere Zeile falsch. Die Bestellungen über dem Mittelwert zählt ihr mit `WHERE value > (SELECT AVG(value) FROM …)`.
3. `WITH october AS (SELECT o.total - o.voucher AS value FROM orders AS o JOIN customers AS c ON c.customer_id = o.customer_id WHERE o.status = 'delivered' AND c.email NOT LIKE '%@krautbox.de' AND o.order_date BETWEEN '2026-10-01' AND '2026-10-31'), ranked AS (SELECT value, ROW_NUMBER() OVER (ORDER BY value) AS rn, COUNT(*) OVER () AS n FROM october) SELECT (SELECT ROUND(AVG(value), 2) FROM october) AS mean, (SELECT ROUND(AVG(value), 2) FROM ranked WHERE rn IN ((n + 1) / 2, (n + 2) / 2)) AS median, (SELECT COUNT(*) FROM october WHERE value > (SELECT AVG(value) FROM october)) AS above_mean;`

### 5. Der Marketing-Schreibtisch

**Übt:** Unit Economics pro Kanal: jede Tabelle für sich aggregieren, bevor man sie verbindet (ein Join monatlicher Zeilen an Kunden vervielfacht die Ausgaben), ganzzahlige Division, `ROUND`  
**Braucht:** 🔎 Die Zettelwand, 🔎 Das Trichterplakat, 🔎 Kims Whiteboard  
**Daten:** [krautbox.sql](../../content/rooms/sql-metrics/data/krautbox.sql)

**Aufgabe:**

> Zwei Monitore auf dem Marketing-Schreibtisch zeigen die Werbe-Dashboards, neben der Tastatur liegt ein Stapel FREEBOX-Flyer. `marketing_spend` enthält, was Krautbox jedem Kanal jeden Monat gezahlt hat.
>
> Welcher Kanal gewinnt günstig Kunden, und welcher gewinnt günstig Stammkunden? Zeigt für jeden Kanal, für den Krautbox bezahlt, den Kanal, seine CAC und seine Kosten pro Stammkunde, beide auf Cent gerundet.

<details><summary>Startcode</summary>

```sql
-- Die Tabellen und ihre Spalten stehen links. Probiert:
SELECT *
FROM marketing_spend
LIMIT 5;
```

</details>

**Musterlösung:**

```sql
WITH per_person AS (
  SELECT c.customer_id, c.channel, COUNT(o.order_id) AS orders
  FROM customers AS c
  LEFT JOIN orders AS o
    ON o.customer_id = c.customer_id AND o.status = 'delivered'
  WHERE c.email NOT LIKE '%@krautbox.de'
  GROUP BY c.customer_id
),
funnel AS (
  SELECT channel, SUM(orders >= 1) AS customers, SUM(orders >= 2) AS regulars
  FROM per_person
  GROUP BY channel
),
spend AS (
  SELECT channel, SUM(spend) AS spend
  FROM marketing_spend
  GROUP BY channel
)
SELECT s.channel,
       ROUND(1.0 * s.spend / f.customers, 2) AS cac,
       ROUND(1.0 * s.spend / f.regulars, 2) AS cost_per_regular
FROM spend AS s
JOIN funnel AS f ON f.channel = s.channel;
```

**Geprüftes Ergebnis** (Zeilen, Spaltennamen egal, in beliebiger Reihenfolge):

```json
[["podcast",165.79,331.58],["referral",33.23,45.26],["social_ads",96.85,186.36],["voucher",24.66,216]]
```

**Zeigt nach dem Lösen:**

> CAC und Kosten pro Stammkunde: podcast 165,79 € und 331,58 €, referral 33,23 € und 45,26 €, social_ads 96,85 € und 186,36 €, voucher (FREEBOX) **24,66 €** und **216,00 €**.

**Hinweise:**

1. Die Haftzettel an der Bürowand sagen, wie CAC und Kosten pro Stammkunde berechnet werden. Kunden und Stammkunden sind Stufen auf dem Trichterplakat, und Kims Whiteboard sagt, welche Bestellungen und Konten zählen.
2. Summiert jede Seite für sich, bevor ihr verbindet: eine CTE mit den gesamten Ausgaben jedes Kanals (`SUM(spend) … GROUP BY channel`), eine mit den Kunden und Stammkunden jedes Kanals. Verbindet ihr die Monatszeilen von `marketing_spend` direkt mit den Kunden, wiederholt sich die Ausgabe jedes Monats einmal pro Kunde. Teilt mit `1.0 * spend / customers`, sonst lässt SQLite die Cent weg.
3. `WITH per_person AS (SELECT c.customer_id, c.channel, COUNT(o.order_id) AS orders FROM customers AS c LEFT JOIN orders AS o ON o.customer_id = c.customer_id AND o.status = 'delivered' WHERE c.email NOT LIKE '%@krautbox.de' GROUP BY c.customer_id), funnel AS (SELECT channel, SUM(orders >= 1) AS customers, SUM(orders >= 2) AS regulars FROM per_person GROUP BY channel), spend AS (SELECT channel, SUM(spend) AS spend FROM marketing_spend GROUP BY channel) SELECT s.channel, ROUND(1.0 * s.spend / f.customers, 2) AS cac, ROUND(1.0 * s.spend / f.regulars, 2) AS cost_per_regular FROM spend AS s JOIN funnel AS f ON f.channel = s.channel;`

### 6. Lenas Laptop (Abschluss-Schloss)

**Übt:** Behauptungen an schriftlichen Definitionen prüfen; Churn aus zwei Monaten aktiver Kunden mit einer CTE, die mit sich selbst verbunden wird  
**Braucht:** 1. Das Wand-Dashboard (sein Ergebnis), 2. Der Growth-Schreibtisch (sein Ergebnis), 3. Kims Schreibtisch (sein Ergebnis), 4. Das Terminal an der Packstraße (sein Ergebnis), 5. Der Marketing-Schreibtisch (sein Ergebnis), 🔒 1. Das Wand-Dashboard, 🔎 Der Pitch-Bildschirm, 🔎 Eine ausgedruckte E-Mail, 🔎 Kims Whiteboard  
**Daten:** [krautbox.sql](../../content/rooms/sql-metrics/data/krautbox.sql)

**Zahlenschloss** (öffnet mit `314`):

> Lenas Laptop ist gesperrt. Auf dem Deckel klebt ein Zettel in Kims Handschrift: „Neue PIN = die Zahl der Kunden, die im Oktober wirklich aktiv waren. Lern sie auswendig, Lena!“

**Aufgabe:**

> Das Deck ist offen, die E-Mail an Nordwind Ventures halb geschrieben. Lena schaut euch über die Schulter: „Welche meiner sechs Behauptungen kann ich behalten?“
>
> Prüft jede Behauptung mit Zahlen, die so gezählt sind, wie Kim sie definiert hat. Kreuzt die Behauptungen an, die stimmen.
>
> Ihr könnt die Datenbank hier weiter abfragen.

<details><summary>Startcode</summary>

```sql
-- Die Tabellen und ihre Spalten stehen links. Probiert:
SELECT *
FROM customers
LIMIT 5;
```

</details>

**Musterlösung:**

```sql
WITH counted AS (
  SELECT o.*, c.channel
  FROM orders AS o
  JOIN customers AS c ON c.customer_id = o.customer_id
  WHERE o.status = 'delivered' AND c.email NOT LIKE '%@krautbox.de'
),
active AS (
  SELECT DISTINCT customer_id, strftime('%Y-%m', order_date) AS month
  FROM counted
),
per_person AS (
  SELECT c.customer_id, c.channel, strftime('%Y-%m', c.signup_date) AS cohort,
         strftime('%Y-%m', c.signup_date, 'start of month', '+1 month') AS month_1,
         COUNT(k.order_id) AS orders
  FROM customers AS c
  LEFT JOIN counted AS k ON k.customer_id = c.customer_id
  WHERE c.email NOT LIKE '%@krautbox.de'
  GROUP BY c.customer_id
),
retention AS (
  SELECT p.cohort, 100.0 * COUNT(a.customer_id) / COUNT(*) AS pct
  FROM per_person AS p
  LEFT JOIN active AS a ON a.customer_id = p.customer_id AND a.month = p.month_1
  WHERE p.cohort <= '2026-09'
  GROUP BY p.cohort
),
churn AS (
  SELECT 100.0 * SUM(o.customer_id IS NULL) / COUNT(*) AS pct
  FROM active AS s
  LEFT JOIN active AS o ON o.customer_id = s.customer_id AND o.month = '2026-10'
  WHERE s.month = '2026-09'
),
claims (claim, holds) AS (
  SELECT 1, (SELECT COUNT(*) FROM active WHERE month = '2026-10') = 332
  UNION ALL
  SELECT 2, (SELECT ROUND(100.0 * SUM(orders >= 1) / COUNT(*), 1) FROM per_person) = 64.5
  UNION ALL
  SELECT 3, (SELECT MIN(pct) FROM retention) >= 30
  UNION ALL
  SELECT 4, (SELECT ROUND(AVG(total - voucher), 2) FROM counted WHERE order_date LIKE '2026-10-%') = 63.87
  UNION ALL
  SELECT 5, (SELECT ROUND(1.0 * (SELECT SUM(spend) FROM marketing_spend WHERE channel = 'voucher') / SUM(orders >= 1), 2)
             FROM per_person WHERE channel = 'voucher') = 24.66
  UNION ALL
  SELECT 6, (SELECT ROUND(pct, 1) FROM churn) = 10.2
)
SELECT group_concat(claim, '') AS claims_that_hold
FROM claims
WHERE holds;
```

**Antwort:** `245` (Behauptung 2, Behauptung 4, Behauptung 5)

**Hinweise:**

1. Die Behauptungen stehen auf dem großen Bildschirm in der Pitch-Ecke. Fünf davon betreffen Zahlen, die ihr an den anderen Stationen gefunden habt. Behauptung 6 ist der Churn: Die E-Mail der Investorin am Drucker sagt, wie Nordwind ihn definiert.
2. Für den Churn nehmt ihr die Kunden, die im September aktiv waren, und schaut für jeden nach, ob er im Oktober aktiv war: eine CTE aktiver Kunden-Monate, mit sich selbst verbunden, `FROM active AS s LEFT JOIN active AS o ON o.customer_id = s.customer_id AND o.month = '2026-10' WHERE s.month = '2026-09'`; wer `o.customer_id IS NULL` hat, ist abgewandert. Eine Behauptung stimmt nur, wenn ihre Zahl genau die ist, die die Definitionen ergeben.
3. Behauptung 1: 314 aktive Kunden, nicht 332. Behauptung 2: 658 von 1.020 = 64,5 %, stimmt. Behauptung 3: August und September hielten nur 20 % und 24 %. Behauptung 4: Der Mittelwert ist 63,87 €, stimmt (der Median ist 39,33 €). Behauptung 5: Die CAC von FREEBOX ist 24,66 €, die günstigste, stimmt (ein Stammkunde daraus kostet 216,00 €). Behauptung 6: 105 der 264 im September aktiven Kunden waren im Oktober nicht aktiv, 39,8 %. Kreuzt die Behauptungen 2, 4 und 5 an.

## Hinweise im Raum

### 🔎 Kims Whiteboard

*Gebraucht von: 1. Das Wand-Dashboard, 2. Der Growth-Schreibtisch, 3. Kims Schreibtisch, 4. Das Terminal an der Packstraße, 5. Der Marketing-Schreibtisch, 6. Lenas Laptop*

> WAS WIR ZÄHLEN (Kim, bitte nicht wegwischen!)
>
> Eine Bestellung zählt, sobald sie geliefert ist: `status = 'delivered'`. Stornierte und erstattete Bestellungen zählen nie.
> Adressen, die auf @krautbox.de enden, sind unsere eigenen Test- und Mitarbeiterkonten. Sie zählen nie, in keiner Zahl.
> Ein Kunde ist in einem Monat **aktiv**, wenn er in diesem Kalendermonat mindestens eine Bestellung hat, die zählt.

### 🔎 Das Trichterplakat

*Gebraucht von: 2. Der Growth-Schreibtisch, 5. Der Marketing-Schreibtisch*

> DER KRAUTBOX-TRICHTER
>
> 1 **Anmeldung**: Jemand hat ein Konto eröffnet.
> 2 **Kunde**: Er hat seine erste Bestellung aufgegeben, die zählt.
> 3 **Stammkunde**: Er hat seine zweite Bestellung aufgegeben, die zählt.
>
> Jede Stufe ist eine Person, keine Bestellung.

### 🔎 Kims Notizbuch

*Gebraucht von: 3. Kims Schreibtisch*

> Ein schwarzes Notizbuch, innen im Deckel Kims Name. Bei einer Seite ist die Ecke umgeknickt:
>
> KOHORTEN
> Die **Kohorte** eines Kunden ist der Kalendermonat, in dem er sich angemeldet hat.
> **Retention in Monat 1** einer Kohorte: von allen in der Kohorte, ob sie je bestellt haben oder nicht, diejenigen, die im Kalendermonat nach dem Monat der Kohorte aktiv sind.

### 🔎 Ein Zettel am Kühlschrank

*Gebraucht von: 4. Das Terminal an der Packstraße*

> Ein gelber Zettel am Getränkekühlschrank, von Bea aus der Buchhaltung:
>
> Für alle, die immer wieder fragen: Der **Wert** einer Bestellung ist das, was der Kunde wirklich bezahlt hat, also `total` minus `voucher`. Vergesst die Gutscheine nicht!

### 🔎 Die Zettelwand

*Gebraucht von: 5. Der Marketing-Schreibtisch*

> Haftzettel in allen Farben. Über einer Reihe steht MARKETING-MATHE:
>
> **CAC** (Kundenakquisekosten) eines Kanals = alles, was wir diesem Kanal gezahlt haben ÷ die Kunden, die er uns gebracht hat.
> **Kosten pro Stammkunde** = alles, was wir diesem Kanal gezahlt haben ÷ die Stammkunden, die er uns gebracht hat.
> Ein Kunde gehört zu dem Kanal, über den er sich angemeldet hat.

### 🔎 Der Pitch-Bildschirm

*Gebraucht von: 6. Lenas Laptop*

> Folie 7 von 12, in großen grünen Buchstaben: **KRAUTBOX: DAS WACHSTUM IST GROSSARTIG**
>
> 1. 332 aktive Kunden im Oktober.
> 2. 64,5 % aller, die sich anmelden, werden Kunden.
> 3. Jede Kohorte seit Januar hält in Monat 1 mindestens 30 %.
> 4. Durchschnittlicher Bestellwert im Oktober: 63,87 €.
> 5. Unser günstigster Kanal: FREEBOX gewinnt einen Kunden für nur 24,66 €.
> 6. Churn im Oktober: nur 10,2 %.

### 🔎 Eine ausgedruckte E-Mail

*Gebraucht von: 6. Lenas Laptop*

> Noch warm im Ausgabefach des Druckers:
>
> Von: Dr. Helga Brandt, Nordwind Ventures
> An: Lena Fuchs
> Betreff: Morgen, 9:00
>
> Liebe Lena, ich freue mich auf morgen. Bitte bring euren **Churn** für Oktober mit. Wir definieren ihn bei jeder Firma, die wir uns ansehen, gleich: von allen Kunden, die im September aktiv waren, der Anteil, der im Oktober nicht aktiv war. Viele Grüße, Helga

## Handbuch im Raum: 📖 Der Kennzahlen-Ordner

**Personen zählen, nicht Zeilen:** [`COUNT(DISTINCT x)`](https://www.sqlite.org/lang_aggfunc.html#count), [`SUM(condition)`](https://www.sqlite.org/lang_aggfunc.html#sumunc), [`x LIKE '%…' / x NOT LIKE '%…'`](https://www.sqlite.org/lang_expr.html#like)

**Joins, die alle behalten:** [`a LEFT JOIN b ON … AND …`](https://www.sqlite.org/lang_select.html#fromclause), [`WITH a AS (…), b AS (…) SELECT …`](https://www.sqlite.org/lang_with.html#ordinarycte), [`(SELECT AVG(x) FROM t)`](https://www.sqlite.org/lang_expr.html#subq)

**Datumsangaben:** [`strftime('%Y-%m', d)`](https://www.sqlite.org/lang_datefunc.html#strftm), [`date(d, 'start of month', '+1 month')`](https://www.sqlite.org/lang_datefunc.html#dtmods)

**Mittelwerte und Mitten:** [`AVG(x)`](https://www.sqlite.org/lang_aggfunc.html#avg), [`median(x)`](https://www.sqlite.org/lang_aggfunc.html#median), [`ROW_NUMBER() OVER (ORDER BY x) / COUNT(*) OVER ()`](https://www.sqlite.org/windowfunctions.html#builtins), [`1.0 * a / b`](https://www.sqlite.org/lang_expr.html#binaryops), [`ROUND(x, 2)`](https://www.sqlite.org/lang_corefunc.html#round)
