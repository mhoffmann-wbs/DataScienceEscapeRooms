# The Inherited Ledger: flow

What a team has to carry from where to where in `pandas-ledger`. Hand-maintained with the `room-flow` skill; update it when the room's puzzles, clues, reveals or locks change. Values and solutions: [the walkthrough](../walkthroughs/pandas-ledger.en.md).

```mermaid
flowchart LR
  plaque[/"🔎 The bronze plaque"/]
  itmemo[/"🔎 The IT memo"/]
  registrarrule[/"🔎 The registrar's rule"/]
  conditions[/"🔎 The insurer's binder"/]

  d_ledger[("ledger.py<br/>register.csv, schedule.csv")]

  subgraph p1["Open from the start"]
    stocktake["1 · Jonas's laptop<br/>info, dtypes, isna, impossible sizes, dropna"]
    valuations["2 · The old Access computer<br/>numbers as text, a rule per source"]
    dates["3 · The accession books<br/>to_datetime with format, coerce, NaT"]
    twins["4 · The depot racks<br/>fuzzy duplicates, a clean key"]
    gaps["5 · The card catalogue<br/>drop vs fill, groupby transform median"]
  end

  subgraph p2["Needs a code"]
    schedule["6 · The insurer's laptop 🔒<br/>merge that multiplies rows, validate"]
  end

  subgraph p3["Final lock"]
    inspector{{"7 · The director's safe 🔒<br/>anti-join with indicator; code 6876"}}
  end

  d_ledger --> stocktake
  d_ledger --> valuations
  d_ledger --> dates
  d_ledger --> twins
  d_ledger --> gaps
  d_ledger --> schedule
  d_ledger --> inspector

  plaque -->|"🔎 founded 14 October 1903"| dates
  itmemo -.->|"🔎 Access dates are month first"| dates
  registrarrule -->|"🔎 a painting = artist + title + year"| twins
  registrarrule -->|"🔎 a painting = artist + title + year"| schedule
  registrarrule -.->|"🔎 the key for the anti-join"| inspector
  conditions -->|"🔎 fill with the artist's median, else €5,000"| gaps

  stocktake ==>|"🔒 PIN 9456 = 9 blank rows, 4 bad sizes, 56 survivors"| schedule
  stocktake -.->|"📤 blank rows aren't paintings"| twins
  stocktake -.->|"📤 blank rows aren't paintings"| gaps
  valuations -.->|"📤 how the cards write money"| gaps
  dates ==>|"🔢 6 rows before the founding"| inspector
  gaps ==>|"🔢 €876,041 → 876"| inspector
  twins -.->|"📤 the dedup code, 141 paintings"| inspector
  schedule -.->|"📤 merge on all three, validate"| inspector

  classDef station fill:#8fb8de,stroke:#2b5d8a,color:#10263b
  classDef locked fill:#e0b36a,stroke:#8a5a12,color:#3a2504
  classDef clue fill:#e8e2b0,stroke:#8a7f2b,color:#2e2a0b
  classDef data fill:#b9c4cc,stroke:#55636e,color:#1c2329
  classDef final fill:#9fd4a3,stroke:#2f7a36,color:#0f2e12
  class stocktake,valuations,dates,twins,gaps station
  class schedule locked
  class plaque,itmemo,registrarrule,conditions clue
  class d_ledger data
  class inspector final
```

| Arrow | Meaning |
|---|---|
| `==>` thick | A result, lock code or code digits move from one station to another |
| `-->` solid | A clue or data file the station can't be solved without |
| `-.->` dotted | Context only: the team can work it out in the station, or it only saves time |

## Phases

- **Start:** 5 stations open at once (Jonas's laptop, the Access computer, the accession books, the depot racks, the card catalogue). Enough for a team of 5; a team of 2–3 takes two or three each.
- **Second wave:** the insurer's laptop opens with the PIN from Jonas's laptop, the easiest station, so it opens early.
- **Final:** the director's safe needs the accession books' count (6) and the card catalogue's sum (876); its task reuses the depot racks' deduplication and the insurer's laptop's merge.

## Chains

- Jonas's laptop → insurer's laptop → (context) safe: 3 stations, the longest path.
- Accession books → safe and card catalogue → safe: 2 stations each, both hard.
- The card catalogue softly follows the Access computer (the same money format), so a team that splits by topic does those two in one lane.

## Hand-offs

- Between stations: 1 lock code (PIN 9456), 2 pieces of the final code (6, 876), and 5 soft hand-offs of code or context.
- From clues: 4 clues; 3 hard (plaque, registrar's rule, insurer's binder), 1 soft (the IT memo).
- One data file feeds every station: `register.csv` (168 rows from three systems) and `schedule.csv` (140 insured paintings), plus the graders `_twins_check` and `_inspector_check`.

## Where things are

- Players arrive in the terrazzo entrance hall (top centre), with the handbook lectern by the spawn and the bronze plaque beside the exit.
- Next to their station: the IT memo (one tile from the Access computer, archive), the registrar's rule (above Jonas's desk, registrar's office), the insurer's binder (meeting room, three tiles from the insurer's laptop).
- Away from their station: the plaque is in the hall, the accession books in the far south-east corner of the archive; the registrar's rule also serves the depot racks (bottom centre) and the safe (director's office, bottom right), so those teams walk up to the registrar's office.

## Findings

- **The IT memo is soft.** The Access rows the starter prints already show `10/31/1921`, which can only be month first. The memo confirms it and saves a guess; parsing Access day first gives `n_before = 8` instead of 6, so the station still catches a wrong guess.
- **The registrar's rule is the key's only source,** and three stations need it. A team that dedups on artist and title alone gets 137 at the depot racks and finds no uninsured painting at the safe: the 1924 harbour hides behind its 1921 twin's schedule row. That's the room's main lesson, so the rule stays hard on purpose.
- **Wrong approaches checked to give a different answer:** one number rule for all three systems (the Access computer), `format="mixed"` with or without `dayfirst` (8 or 10 rows before the founding instead of 6), counting every NaT as unreadable (16), exact `drop_duplicates` (152), each cleaning step left out (142–147), keeping a blank row (142), `dropna()` on the card catalogue (22 rows), `fillna(0)`, the mean, the overall median or no €5,000 fallback (all a different thousand), Jonas's merge with or without `drop_duplicates` afterwards.
- **The depot racks and the safe check the team's own table,** not just a count: `_twins_check` compares the `(artist, title, year)` set of `paintings` with the reference worked out from the files, so the 141 that the intro hints at (140 + 1) can't be typed in.
- **The safe repeats the depot racks' work.** By design (a cleaning pipeline is reused), but it makes the final the longest station; the hints point back to the depot racks.
