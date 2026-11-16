# Generates data/krautbox.sql for Last Orders. Not bundled with the site.
# Standard library only. Run from this folder:  python3 generate_data.py
# It prints the answers of every station and checks that the usual wrong queries give other results.
# After changing anything, rerun `npm run hash-answer -- sql-metrics --write` and
# `npm run walkthrough -- sql-metrics`, and update the numbers in the manifest's reveals and the slide clue.
import random
import sqlite3
from datetime import date, timedelta

SEED = 1122
rng = random.Random(SEED)
START, END = date(2026, 1, 1), date(2026, 10, 31)

CHANNELS = [
    # channel, label, first-order chance, chance to become a regular
    ("organic", "Found us on their own (search, word of mouth)", 0.66, 0.62),
    ("referral", "Invited by a customer (refer-a-friend bonus)", 0.80, 0.70),
    ("social_ads", "Paid ads on social media", 0.55, 0.46),
    ("podcast", "Podcast sponsorship", 0.60, 0.52),
    ("voucher", "FREEBOX voucher campaign: 60 % off the first box", 0.88, 0.07),
    ("staff", "Created by the Krautbox team", 1.0, 1.0),
]
CH = {c[0]: c for c in CHANNELS}


def signups_per_month(channel, m):
    """New accounts in month m (1 = January)."""
    if channel == "organic":
        return 26 + m
    if channel == "referral":
        return 8 + m // 2
    if channel == "social_ads":
        return 14 + 2 * m
    if channel == "podcast":
        return 0 if m < 4 else 10
    if channel == "voucher":
        return {8: 70, 9: 95, 10: 115}.get(m, 0)
    return 0


# Monthly spend in euros per paid channel (organic and staff cost nothing).
def spend(channel, m):
    if channel == "social_ads":
        return 900 + 60 * m
    if channel == "podcast":
        return 0 if m < 4 else 900
    if channel == "voucher":
        return {8: 1500, 9: 1800, 10: 2100}.get(m, 0)
    if channel == "referral":
        return 25 * signups_per_month("referral", m)
    return 0


FIRST = ["anna", "ben", "clara", "deniz", "elif", "finn", "greta", "hannes", "ida", "jonas", "kaya", "lea", "milan",
         "nora", "ole", "paula", "quentin", "rosa", "sami", "tilda", "umut", "vera", "wim", "yara", "zoe", "malte",
         "emre", "lina", "theo", "mia", "jakob", "selin", "noah", "lotte", "arne", "frieda"]
DOMAINS = ["posteo.de", "mail.de", "gmx.net", "web.de", "proton.me", "example.org"]


def month_days(y, m):
    nxt = date(y + (m == 12), m % 12 + 1, 1)
    return (nxt - date(y, m, 1)).days


RECIPES = [449, 479, 499, 529, 549, 579, 599, 649, 699]  # cents per portion


def basket():
    """A box of two to four recipes for two or four people, plus delivery, in cents."""
    portions = rng.choice([2, 2, 2, 4])
    return 499 + sum(portions * rng.choice(RECIPES) for _ in range(rng.choice([2, 3, 3, 4])))


def main():
    customers, orders = [], []
    emails = set()

    def new_email():
        while True:
            e = f"{rng.choice(FIRST)}.{rng.choice('abcdefghijklmnoprstvwz')}{rng.randint(1, 99)}@{rng.choice(DOMAINS)}"
            if e not in emails:
                emails.add(e)
                return e

    # The team's own accounts, opened in January: they place test orders every month.
    staff = [("lena@krautbox.de", date(2026, 1, 5)), ("kim@krautbox.de", date(2026, 1, 5)),
             ("test1@krautbox.de", date(2026, 1, 7)), ("test2@krautbox.de", date(2026, 1, 7)),
             ("kitchen@krautbox.de", date(2026, 1, 12)), ("jonas@krautbox.de", date(2026, 2, 2))]
    rows = []  # (email, signup, channel)
    for e, d in staff:
        rows.append((e, d, "staff"))
    for m in range(1, 11):
        for channel in ("organic", "referral", "social_ads", "podcast", "voucher"):
            for _ in range(signups_per_month(channel, m)):
                n = month_days(2026, m)
                # more sign-ups towards the month's end (paydays, newsletters), so the last days are well filled
                day = min(n, 1 + int(n * rng.random() ** 0.8))
                rows.append((new_email(), date(2026, m, day), channel))
    rows.sort(key=lambda r: (r[1], r[0]))

    corporate = set()
    for cid, (email, signup, channel) in enumerate(rows, start=101):
        customers.append((cid, email, signup.isoformat(), channel))
        _, _, p_first, p_regular = CH[channel]
        if channel == "staff":
            d = signup
            while d <= END:
                status = rng.choice(["delivered", "delivered", "cancelled", "refunded"])
                orders.append([cid, d, status, rng.choice([100, 500, 3990, 0]), 0])
                d += timedelta(days=rng.randint(4, 12))
            continue
        if rng.random() > p_first:
            continue
        # voucher sign-ups redeem their code at once; everyone else takes a few days
        wait = rng.randint(0, 1) if channel == "voucher" else min(int(rng.expovariate(1 / 6)), 40)
        first = signup + timedelta(days=wait)
        if first > END:
            continue
        is_corporate = channel in ("organic", "referral") and rng.random() < 0.06
        if is_corporate:
            corporate.add(cid)
        voucher_first = 0
        total = basket()
        if channel == "voucher":
            voucher_first = round(total * 0.6)
        elif channel == "referral":
            voucher_first = 1000
        # a cancelled first order sometimes ends it all
        status = "cancelled" if rng.random() < 0.06 else "delivered"
        orders.append([cid, first, status, total, voucher_first])
        if status == "cancelled" and rng.random() < 0.6:
            continue
        regular = rng.random() < p_regular
        if not regular:
            # a one-off customer: sometimes one more try a few weeks later
            if rng.random() < 0.1:
                d = first + timedelta(days=rng.randint(10, 80))
                if d <= END:
                    orders.append([cid, d, "delivered", basket(), 0])
            continue
        # a regular orders every one to three weeks until they stop
        d = first
        while True:
            d += timedelta(days=rng.choice([7, 7, 14, 14, 14, 21, 28]))
            if d > END or rng.random() < 0.06:
                break
            status = "delivered"
            r = rng.random()
            if r < 0.04:
                status = "cancelled"
            elif r < 0.06:
                status = "refunded"
            total = rng.randint(28000, 96000) // 10 * 10 if is_corporate and rng.random() < 0.8 else basket()
            orders.append([cid, d, status, total, 0])

    orders.sort(key=lambda o: (o[1], o[0]))
    order_rows = [(i, c, d.isoformat(), s, t / 100, v / 100) for i, (c, d, s, t, v) in enumerate(orders, start=50001)]
    spend_rows = [(f"2026-{m:02d}", ch, spend(ch, m)) for m in range(1, 11) for ch in ("social_ads", "podcast", "voucher", "referral")
                  if spend(ch, m) > 0]
    return customers, order_rows, spend_rows


def sql_value(v):
    if v is None:
        return "NULL"
    if isinstance(v, float):
        return f"{v:.2f}"
    if isinstance(v, int):
        return str(v)
    return "'" + str(v).replace("'", "''") + "'"


def insert(table, columns, rows):
    body = ",\n".join("(" + ",".join(sql_value(v) for v in row) + ")" for row in rows)
    return f"INSERT INTO {table} ({', '.join(columns)}) VALUES\n{body};\n"


def build_sql(customers, orders, spend_rows):
    return "\n".join([
        "-- Krautbox, a meal-kit start-up: every account and every order up to Saturday 31 October 2026.",
        "-- Generated by generate_data.py; built fresh for every query.",
        "-- Dates are text in the form 'YYYY-MM-DD', so they compare and sort correctly; amounts are in euros.",
        "",
        "CREATE TABLE channels (\n  channel TEXT PRIMARY KEY,\n  description TEXT NOT NULL\n);\n",
        insert("channels", ["channel", "description"], [(c[0], c[1]) for c in CHANNELS]),
        "CREATE TABLE customers (\n  customer_id INTEGER PRIMARY KEY,\n  email TEXT NOT NULL UNIQUE,\n"
        "  signup_date TEXT NOT NULL,  -- the day the account was opened\n"
        "  channel TEXT NOT NULL REFERENCES channels (channel)  -- where the customer came from\n);\n",
        insert("customers", ["customer_id", "email", "signup_date", "channel"], customers),
        "CREATE TABLE orders (\n  order_id INTEGER PRIMARY KEY,\n  customer_id INTEGER NOT NULL REFERENCES customers (customer_id),\n"
        "  order_date TEXT NOT NULL,\n  status TEXT NOT NULL,  -- 'delivered', 'cancelled' or 'refunded'\n"
        "  total REAL NOT NULL,  -- the price of the box and its add-ons\n"
        "  voucher REAL NOT NULL  -- the discount from a voucher code, 0 if none\n);\n",
        insert("orders", ["order_id", "customer_id", "order_date", "status", "total", "voucher"], orders),
        "CREATE TABLE marketing_spend (\n  month TEXT NOT NULL,  -- 'YYYY-MM'\n  channel TEXT NOT NULL REFERENCES channels (channel),\n"
        "  spend INTEGER NOT NULL,  -- euros\n  PRIMARY KEY (month, channel)\n);\n",
        insert("marketing_spend", ["month", "channel", "spend"], spend_rows),
    ])


COUNTED = "o.status = 'delivered' AND c.email NOT LIKE '%@krautbox.de'"
ACTIVE = f"""SELECT DISTINCT o.customer_id, strftime('%Y-%m', o.order_date) AS month
  FROM orders AS o JOIN customers AS c ON c.customer_id = o.customer_id WHERE {COUNTED}"""
COHORTS = f"""WITH active AS ({ACTIVE}),
cohorts AS (SELECT customer_id, strftime('%Y-%m', signup_date) AS cohort, {{NEXT}} AS next_month
  FROM customers WHERE email NOT LIKE '%@krautbox.de')
SELECT k.cohort, COUNT(*), COUNT(a.customer_id)
FROM cohorts AS k LEFT JOIN active AS a ON a.customer_id = k.customer_id AND a.month = k.next_month
WHERE k.cohort <= '2026-09' GROUP BY k.cohort ORDER BY k.cohort"""
FUNNEL = """WITH n AS (SELECT c.customer_id, COUNT(o.order_id) AS orders
  FROM customers AS c {JOIN} orders AS o ON o.customer_id = c.customer_id {ON}
  WHERE c.email NOT LIKE '%@krautbox.de' {WHERE} GROUP BY c.customer_id)
SELECT COUNT(*), SUM(orders >= 1), SUM(orders >= 2) FROM n"""


def checks(sql):
    """Every station's answer, and the usual mistakes, which must give other results. Returns the problems found."""
    db = sqlite3.connect(":memory:")
    db.executescript(sql)
    q = lambda s: db.execute(s).fetchall()
    problems = []

    def differs(name, right, wrong):
        if q(right) == q(wrong):
            problems.append(name)

    active = f"SELECT strftime('%Y-%m', o.order_date) AS m, COUNT(DISTINCT o.customer_id) FROM orders AS o JOIN customers AS c ON c.customer_id = o.customer_id WHERE {COUNTED} GROUP BY m"
    print("active per month:", q(active))
    differs("active: cancelled orders", active, active.replace("o.status = 'delivered' AND ", ""))
    differs("active: staff accounts", active, active.replace(" AND c.email NOT LIKE '%@krautbox.de'", ""))
    differs("active: orders, not customers", active, active.replace("DISTINCT o.customer_id", "*"))
    funnel = FUNNEL.format(JOIN="LEFT JOIN", ON="AND o.status = 'delivered'", WHERE="")
    print("funnel:", q(funnel))
    differs("funnel: inner join", funnel, FUNNEL.format(JOIN="JOIN", ON="AND o.status = 'delivered'", WHERE=""))
    differs("funnel: status in WHERE", funnel, FUNNEL.format(JOIN="LEFT JOIN", ON="", WHERE="AND o.status = 'delivered'"))
    differs("funnel: every status", funnel, FUNNEL.format(JOIN="LEFT JOIN", ON="", WHERE=""))
    cohorts = COHORTS.format(NEXT="strftime('%Y-%m', signup_date, 'start of month', '+1 month')")
    print("cohorts:", q(cohorts))
    differs("cohorts: date(signup, '+1 month')", cohorts, COHORTS.format(NEXT="strftime('%Y-%m', signup_date, '+1 month')"))
    differs("cohorts: +30 days", cohorts, COHORTS.format(NEXT="strftime('%Y-%m', signup_date, '+30 days')"))
    differs("cohorts: inner join", cohorts, cohorts.replace("LEFT JOIN active", "JOIN active").replace("COUNT(*)", "COUNT(DISTINCT k.customer_id)"))
    values = [v for (v,) in q(f"SELECT ROUND(o.total - o.voucher, 2) FROM orders AS o JOIN customers AS c ON c.customer_id = o.customer_id WHERE {COUNTED} AND o.order_date LIKE '2026-10-%' ORDER BY 1")]
    n = len(values)
    lo, hi = values[(n - 1) // 2], values[n // 2]
    print(f"October: {n} orders, mean {sum(values) / n:.4f}, middle values {lo} and {hi}")
    if n % 2 or lo == hi:
        problems.append("basket: the two middle values must differ")
    if round(lo * 100 + hi * 100) % 2:
        problems.append("basket: the median must not end in half a cent")
    mean = round(sum(values) / n, 4)
    if abs(mean * 100 - round(mean * 100) - 0.5) < 0.02 or abs(mean * 100 - round(mean * 100) + 0.5) < 0.02:
        problems.append("basket: the mean is too close to half a cent")
    spend = """SELECT s.channel, ROUND(1.0 * s.spend / f.customers, 2), ROUND(1.0 * s.spend / f.regulars, 2) FROM
  (SELECT channel, SUM(spend) AS spend FROM marketing_spend GROUP BY channel) AS s JOIN
  (SELECT c.channel, SUM(n >= 1) AS customers, SUM(n >= 2) AS regulars FROM customers AS c JOIN
     (SELECT c.customer_id, COUNT(o.order_id) AS n FROM customers AS c LEFT JOIN orders AS o ON o.customer_id = c.customer_id AND o.status = 'delivered' GROUP BY c.customer_id) AS k
     ON k.customer_id = c.customer_id GROUP BY c.channel) AS f ON f.channel = s.channel"""
    print("channels:", q(spend))
    churn = f"""WITH active AS ({ACTIVE}) SELECT COUNT(*), SUM(o.customer_id IS NULL) FROM active AS s
  LEFT JOIN active AS o ON o.customer_id = s.customer_id AND o.month = '2026-10' WHERE s.month = '2026-09'"""
    print("churn Sep -> Oct:", q(churn))
    return problems


if __name__ == "__main__":
    customers, orders, spend_rows = main()
    sql = build_sql(customers, orders, spend_rows)
    problems = checks(sql)
    if problems:
        raise SystemExit("problems: " + "; ".join(problems))
    with open("data/krautbox.sql", "w", encoding="utf-8") as f:
        f.write(sql)
    print(f"{len(customers)} customers, {len(orders)} orders, {len(sql) / 1024:.0f} KB")
