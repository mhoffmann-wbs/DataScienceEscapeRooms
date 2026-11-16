# Last Orders: flow

What a team has to carry from where to where in `sql-metrics`. Hand-maintained with the `room-flow` skill; update it when the room's puzzles, clues, reveals or locks change. Values and solutions: [the walkthrough](../walkthroughs/sql-metrics.en.md).

```mermaid
flowchart LR
  metricsboard[/"🔎 Kim's whiteboard"/]
  funnelposter[/"🔎 The funnel poster"/]
  kimnotebook[/"🔎 Kim's notebook"/]
  financenote[/"🔎 A note on the fridge"/]
  marketingwall[/"🔎 The sticky-note wall"/]
  pitchslide[/"🔎 The pitch screen"/]
  investoremail[/"🔎 A printed email"/]

  d_krautbox[("krautbox.sql<br/>channels, customers, orders, marketing_spend")]

  subgraph p1["Open from the start"]
    dashboard["1 · The wall dashboard<br/>active customers per month, COUNT DISTINCT, strftime"]
    funnel["2 · The growth desk<br/>funnel, LEFT JOIN with the filter in ON, SUM of conditions"]
    cohorts["3 · Kim's desk<br/>cohort retention, date start of month +1 month"]
    basket["4 · The packing line terminal<br/>mean vs median, ROW_NUMBER, scalar subquery"]
    channels["5 · The marketing desk<br/>CAC and cost per regular, aggregate before joining"]
  end

  subgraph p3["Final lock"]
    deck{{"6 · Lena's laptop 🔒<br/>churn by self-join; ticks claims 2, 4, 5"}}
  end

  d_krautbox --> dashboard
  d_krautbox --> funnel
  d_krautbox --> cohorts
  d_krautbox --> basket
  d_krautbox --> channels
  d_krautbox --> deck

  metricsboard -->|"🔎 delivered only, no @krautbox.de,<br/>active = a counted order in the calendar month"| dashboard
  metricsboard -->|"🔎 which orders and accounts count"| funnel
  metricsboard -->|"🔎 active, counted orders"| cohorts
  metricsboard -->|"🔎 counted orders"| basket
  metricsboard -->|"🔎 counted orders and accounts"| channels
  metricsboard -->|"🔎 active, for churn"| deck
  funnelposter -->|"🔎 sign-up → customer = 1st counted order<br/>→ regular = 2nd counted order"| funnel
  funnelposter -->|"🔎 customer and regular"| channels
  kimnotebook -->|"🔎 cohort = sign-up month; month-1 retention =<br/>active in the next calendar month, of all sign-ups"| cohorts
  financenote -->|"🔎 value = total − voucher"| basket
  marketingwall -->|"🔎 CAC = spend ÷ customers,<br/>cost per regular = spend ÷ regulars, by sign-up channel"| channels
  pitchslide -->|"🔎 six claims: 332, 64.5 %, ≥ 30 %,<br/>€63.87, €24.66, 10.2 %"| deck
  investoremail -->|"🔎 churn = share of September's active<br/>customers not active in October"| deck

  dashboard ==>|"🔒 PIN 314 = active customers in October;<br/>🔢 claim 1 fails"| deck
  funnel ==>|"🔢 658 of 1,020 = 64.5 %: claim 2 holds"| deck
  cohorts ==>|"🔢 Aug 20 %, Sep 24 %: claim 3 fails"| deck
  basket ==>|"🔢 mean €63.87: claim 4 holds"| deck
  channels ==>|"🔢 FREEBOX CAC €24.66, cheapest: claim 5 holds"| deck

  classDef station fill:#8fb8de,stroke:#2b5d8a,color:#10263b
  classDef locked fill:#e0b36a,stroke:#8a5a12,color:#3a2504
  classDef clue fill:#e8e2b0,stroke:#8a7f2b,color:#2e2a0b
  classDef data fill:#b9c4cc,stroke:#55636e,color:#1c2329
  classDef final fill:#9fd4a3,stroke:#2f7a36,color:#0f2e12
  class dashboard,funnel,cohorts,basket,channels station
  class metricsboard,funnelposter,kimnotebook,financenote,marketingwall,pitchslide,investoremail clue
  class d_krautbox data
  class deck final
```

| Arrow | Meaning |
|---|---|
| `==>` thick | A result or lock code moves from one station to another |
| `-->` solid | A clue or data file the station can't be solved without |
| `-.->` dotted | Context only (none in this room) |

## Phases

- **Start:** all 5 stations open at once and share one database. A team of 5 can take one each; a team of 2–3 takes two or three.
- **Final:** Lena's laptop opens with the October active count from the wall dashboard (PIN 314). Its answer needs the verdicts on claims 1–5 from the five stations plus the churn the team works out at the laptop itself.

## Chains

- Every chain is 2 stations long: any station → Lena's laptop. The wall dashboard is the one station the final can't even be opened without; it should be done first.
- The final's own query (churn) is the room's sixth piece of SQL work, so the last step isn't only a lookup.

## Hand-offs

- Between stations: 1 lock code plus 5 verdicts into the final (each a reveal compared with a claim on the slide).
- From clues: 7 clues, all hard. Kim's whiteboard feeds all six stations (which orders count, test accounts, "active"); the funnel poster feeds two (funnel, channels). The other five clues feed one station each.

## Where things are

- Players arrive in the entrance lounge (bottom right) by the exit and the binder on its lectern. The office is top left (growth desk, Kim's desk, marketing desk), the pitch corner top right (pitch screen, wall dashboard, printer, Lena's standing desk), the packing line across the middle and the test kitchen bottom left.
- Next to their station: the funnel poster (above the growth desk), the sticky-note wall (above the marketing desk), the pitch screen (above Lena's desk) and the printed email (on the printer in the pitch corner).
- Away from their station: Kim's notebook lies on the rack by the packing line, 12 tiles from Kim's desk; Bea's note is on the fridge in the test kitchen, 5 rows below the packing line terminal; Kim's whiteboard is in the office's top-left corner, far from the dashboard TV and the packing line. So the cohort, basket and dashboard stations each need a walk, and Kim's whiteboard is something every team member has to read.

## Findings

- **No station needs another station's result,** only the final does. That is deliberate (five parallel lanes for a team of 5), but it means a team of 2 never has to talk until the end; the shared whiteboard definitions are the only reason to compare notes earlier.
- **The final answer is 6 yes/no verdicts, 64 combinations.** A team could try them all at the laptop once it's unlocked. The PIN keeps the dashboard station mandatory, and the debrief records hints, but a team that guesses learns little from claims 3 and 6.
- **The final's third hint gives the answer outright** (as the other rooms' last hints do).
- **This SQLite (sql.js 1.15, SQLite 3.54) has `median()`,** so the basket station's median is one function call for a team that finds it in the binder. The ROW_NUMBER way is in the hints and the model solution, and the station still needs the value definition, the counted orders and a subquery against the mean.
- **Claims 4 and 5 hold literally but mislead** (the median is €39.33, a regular from FREEBOX costs €216.00). Teams may argue they "don't hold"; the task asks which claims hold, so it is worth saying so in the debrief.
- Wrong queries tested against the data (all give other results): cancelled orders or staff accounts counted, `COUNT(*)` instead of `COUNT(DISTINCT …)`, an inner join or the status test in `WHERE` in the funnel, `date(…, '+1 month')` or `+30 days` for the cohorts' next month, an inner join in the cohorts, `AVG(total)` without vouchers, a single middle row for the median, joining monthly spend to customers (fan-out), integer division. `generate_data.py` checks most of them on every run.
