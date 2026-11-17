# The Midnight Edition: flow

What a team has to carry from where to where in `stats-press`. Hand-maintained with the `room-flow` skill; update it when the room's puzzles, clues, reveals or locks change. Values and solutions: [the walkthrough](../walkthroughs/stats-press.en.md).

```mermaid
flowchart LR
  intro(["Intro · five charts from press releases,<br/>the press is locked"])

  logbook[/"🔎 The harbour master's logbook"/]
  minutes[/"🔎 The council minutes"/]
  proof[/"🔎 The page 3 proof"/]
  yearbook[/"🔎 The statistical yearbook"/]
  annualreport[/"🔎 FitFabrik's annual report"/]
  editornote[/"🔎 Ida's note"/]

  d_algae[("lab.py<br/>samples")]
  d_harbour[("council.py<br/>budget")]
  d_burglaries[("police.py<br/>reports")]
  d_flu[("health.py<br/>flu")]
  d_gym[("fitfabrik.py<br/>gym")]

  subgraph p1["Open from the start"]
    algae["1 · The science desk<br/>log axis, doubling times"]
    burglaries["3 · The graphics desk<br/>truncated axis, lie factor"]
    flu["4 · The health desk<br/>counts against rates"]
    gym["5 · The advertising desk<br/>cumulative against current members"]
  end

  subgraph p2["Needs earlier results"]
    harbour["2 · The council reporter's laptop 🔒<br/>dual axes, indexing to 100"]
  end

  subgraph p3["Final lock"]
    press{{"6 · The printing press<br/>final code 34521"}}
  end

  intro -.->|"📜 the five charts are wrong somewhere"| algae

  d_algae --> algae
  d_harbour --> harbour
  d_burglaries --> burglaries
  d_flu --> flu
  d_gym --> gym

  logbook -.->|"🔎 dosing began 19 May"| algae
  minutes -->|"🔎 review when costs ≥ 25 index points above revenue"| harbour
  proof -->|"🔎 y axis starts at 400"| burglaries
  yearbook -->|"🔎 residents per district (Altstadt 9,600 ...)"| flu
  annualreport -->|"🔎 2,860 members on 1 Jan 2023"| gym
  editornote -->|"🔎 order: lie factor, doubling days now, year (last two digits)"| press

  gym ==>|"🔒 PIN 03.. = peak month, March"| harbour
  flu ==>|"🔒 PIN ..41 = highest flu rate, 41 per 1,000"| harbour

  burglaries ==>|"🔢 34 = lie factor, 34-fold"| press
  algae ==>|"🔢 5 = doubling days now"| press
  harbour ==>|"🔢 21 = review year 2021"| press

  classDef station fill:#8fb8de,stroke:#2b5d8a,color:#10263b
  classDef locked fill:#e0b36a,stroke:#8a5a12,color:#3a2504
  classDef clue fill:#e8e2b0,stroke:#8a7f2b,color:#2e2a0b
  classDef data fill:#b9c4cc,stroke:#55636e,color:#1c2329
  classDef final fill:#9fd4a3,stroke:#2f7a36,color:#0f2e12
  classDef intro fill:#d6c3e6,stroke:#6b4a8a,color:#24102f
  class algae,burglaries,flu,gym station
  class harbour locked
  class logbook,minutes,proof,yearbook,annualreport,editornote clue
  class d_algae,d_harbour,d_burglaries,d_flu,d_gym data
  class press final
  class intro intro
```

| Arrow | Meaning |
|---|---|
| `==>` thick | A lock code or a final digit group moves from one station to another |
| `-->` solid | A clue or data file the station can't be solved without |
| `-.->` dotted | Context only: the check passes without it, or the intro only sets the scene |

## Phases

- **Start:** 4 stations open at once (science desk, graphics desk, health desk, advertising desk), each with its own clue and data file. A team of 4 or 5 takes one each; a team of 2 or 3 pairs up.
- **Second wave:** only the council reporter's laptop, locked until the advertising desk (peak month) and the health desk (highest flu rate) are done. Its PIN 0341 is the two numbers side by side, so both first-wave stations are needed.
- **Final:** the press needs the graphics desk, the science desk and the council laptop.

## Chains

- Advertising desk / health desk → council laptop → press: 3 stations, the longest path.
- Science desk → press and graphics desk → press: 2 stations each, and short; the algae station is probably the slowest of the open ones (log2, polyfit, two slopes).
- Width is 4, then 1, then the final: after the first wave, three people wait for the laptop while one or two work on it.

## Hand-offs

- 3 lock or final hand-offs into the laptop (2 numbers, one PIN) and 3 digit groups into the press (34, 5, 21): 5 station-to-station values.
- 6 clues, each used by exactly one station; 5 data files, one per station, none shared. The press has no data of its own.
- The final's clue (Ida's note) only gives the order and the rule; every number comes from a reveal.

## Where things are

- Close by their station: the logbook (16,2) beside the science desk (13,2), the annual report (18,5) beside the advertising desk (16,5), the council minutes (9,11) next to the laptop (7,13), Ida's note (24,14) at the press (23,14).
- Apart: the yearbook (3,11) is about 10 tiles from the health desk (13,5); the page 3 proof (3,1) is only a few tiles from the graphics desk (5,5).
- The laptop (7,13) is far from the advertising desk (16,5) and the health desk (13,5) whose numbers it needs, and the press (23,14) is far from the science and graphics desks: someone has to carry 03 and 41 to the laptop and 34, 5 and 21 to the press.

## Findings

- **The algae station's clue is only loosely needed.** The kink at 19 May is visible on the log chart, so a team can read the split off the plot without the logbook, and a split a day off still passes the check. The logbook is context, drawn dotted. A tighter check or a less visible bend would make the date necessary.
- **The final's code just copies three reveal numbers** (34, 5, 21). Nothing needs to be computed or combined at the press; its only work is Ida's order. A little more thought, for example asking for a ratio or a difference between two reveals, would make the last step a puzzle of its own.
- **The gym and flu stations feed only the harbour laptop's PIN.** Nothing from them reaches the final code, so once the laptop is open their content never matters again; they are a side branch, not part of the final's chain.
- **The laptop's `uses` and lock overlap:** it lists the gym and flu as `uses` and also locks on `gym`, so one lock covers both; only the PIN's two halves carry real knowledge.
- **Each naive reading has its own check:** the walkthrough's wrong answers (counts instead of rates, the advert's running total, plain euros on one axis, a truncated bar axis) are what the stations are built to catch.
- **The harbour station needs its clue:** the 25-point rule is only in the minutes, so the review year can't be guessed; likewise the proof's 400 and the yearbook's residents and the 2,860 starting members are hard.
