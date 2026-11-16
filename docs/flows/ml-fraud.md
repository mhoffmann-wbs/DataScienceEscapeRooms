# The Fraud Desk: flow

What a team has to carry from where to where in `ml-fraud`. Hand-maintained with the `room-flow` skill; update it when the room's puzzles, clues, reveals or locks change. Values and solutions: [the walkthrough](../walkthroughs/ml-fraud.en.md).

```mermaid
flowchart LR
  vendorreport[/"🔎 The vendor's report"/]
  auditrule[/"🔎 The audit rule"/]
  complaints[/"🔎 The customers' letters"/]
  callscript[/"🔎 The call script"/]
  pricelist[/"🔎 The price list"/]
  boardmemo[/"🔎 The board's memo"/]

  d_all[("payments.py<br/>payments: 6,190 card payments of 1,200 customers + fraud; tonight: 8 waiting payments")]

  subgraph p1["Open from the start"]
    slide["1 · The slide<br/>accuracy against DummyClassifier"]
    brochure["2 · The brochure<br/>ROC AUC against average precision"]
    folds["3 · The audit<br/>StratifiedKFold, spread of fold scores"]
    customers["4 · The dispute counter<br/>leakage, StratifiedGroupKFold"]
  end

  subgraph p2["Needs a lock code"]
    calls["5 · The call centre 🔒<br/>out-of-fold probabilities, calibration_curve, CalibratedClassifierCV"]
  end

  subgraph p3["Final lock"]
    golive{{"6 · The switch 🔒<br/>final code 3727, threshold 10 / 200 from the price list,<br/>calibrated model saves 35 % on sealed new customers, blocks 90417, 90438, 90452"}}
  end

  d_all -->|"📄 payments"| slide
  d_all -->|"📄 payments, show_plot"| brochure
  d_all -->|"📄 payments"| folds
  d_all -->|"📄 payments"| customers
  d_all -->|"📄 payments, show_plot"| calls
  d_all -->|"📄 payments, tonight"| golive

  vendorreport -->|"🔎 test_size 0.2, random_state 207"| slide
  vendorreport -->|"🔎 test_size 0.2, random_state 207"| brochure
  vendorreport -->|"🔎 the vendor's split, to count shared customers"| customers
  auditrule -->|"🔎 5 folds, stratified, shuffled, random_state 1857"| folds
  auditrule -->|"🔎 the same settings, now grouped"| customers
  auditrule -->|"🔎 the grouped folds again, for p"| calls
  complaints -.->|"🔎 a stolen card is emptied in a burst: group by customer"| customers
  callscript -->|"🔎 calls from 30 %"| calls
  pricelist -->|"🔎 miss 190 €, block 10 €: threshold 0.05"| golive
  boardmemo -.->|"🔎 save 35 of every 100 € on unseen customers"| golive

  brochure ==>|"📤 vendor AP 0.91, for lucky"| folds
  customers ==>|"🔒 PIN 783 = shared customers"| calls
  customers ==>|"🔒 code digits 1–2: honest AP 37"| golive
  calls ==>|"🔒 code digits 3–4: 27 of 100 calls are fraud"| golive
  calls -.->|"📤 a calibrated model"| golive
  slide -.->|"📤 if the test was fair"| customers

  classDef station fill:#8fb8de,stroke:#2b5d8a,color:#10263b
  classDef locked fill:#e0b36a,stroke:#8a5a12,color:#3a2504
  classDef clue fill:#e8e2b0,stroke:#8a7f2b,color:#2e2a0b
  classDef data fill:#b9c4cc,stroke:#55636e,color:#1c2329
  classDef final fill:#9fd4a3,stroke:#2f7a36,color:#0f2e12
  class slide,brochure,folds,customers station
  class calls locked
  class vendorreport,auditrule,complaints,callscript,pricelist,boardmemo clue
  class d_all data
  class golive final
```

| Arrow | Meaning |
|---|---|
| `==>` thick | A result or lock code moves from one station to another |
| `-->` solid | A clue or data file the station can't be solved without |
| `-.->` dotted | Context only: the value is also in the task text, starter or hints, or it only helps to judge a result that the check verifies anyway |

The intro sets the story (99 % on a slide, live at 6:00) and says Python loads slowly; it carries no value, so it has no node. The final lock's `from` names only the call centre; its first two digits come from the dispute counter's reveal, as the lock text says.

## Phases

- **Start:** 4 stations open at once (slide, brochure, audit, dispute counter), each loading its own data. The audit needs the brochure's 0.91 for `lucky`, so it is open but finishes after the brochure. A team of 4 gets one each; the slide and brochure are short openers (one fit each) and suit a pair.
- **Second wave:** only the call centre, behind PIN 783 from the dispute counter.
- **Final:** the switch, with 3727 (dispute counter's 0.37, call centre's 27 %). Its task also needs the price list and, in practice, the call centre's lesson (a calibrated model).
- Width 4, then 1, then 1, as in the other advanced ML rooms.

## Chains

- Dispute counter → call centre → switch: 3 stations, the hard spine of the room.
- Brochure → audit: 2 stations; the audit feeds nothing further.
- The slide feeds nothing hard: its reveal only teases "if the test was fair".

## Hand-offs

- Between stations: 4 hard (0.91 into the audit, 783 into the call centre's lock, 37 and 27 into the final code) and 2 soft (the calibrated model into the final, the slide's doubt into the dispute counter).
- From clues: 6 clues, 4 hard (the vendor's report feeds 3 stations, the audit rule 3, the call script 1, the price list 1) and 2 soft (the customers' letters, the board's memo).

## Where things are

- (x, y in px; tiles are 32 px.) The exit and the handbook are in the hall (north-centre). The board room is north-west: the slide's laptop (160, 128) with the vendor's report on the same table (192, 128), the brochure stand (64, 192). The call centre is north-east: the call centre lead's desk (800, 96), the call script on the wall (672, 32), 4 tiles away. The fraud desk is south-west: the audit terminal (224, 352) and the dispute counter (352, 352), with the audit rule (192, 288) and the letters (256, 288) on the wall above them. The server room is south-east: the switch (768, 448), the price list (544, 288) and the board's memo (672, 288).
- Next to their station: the vendor's report on the slide's table, the audit rule and the letters above the fraud desk's two stations, the price list and memo in the server room.
- Away from their station: the vendor's report is also needed at the dispute counter (south-west, about 8 tiles); the audit rule at the call centre (north-east, about 19 tiles); the brochure's number at the audit terminal. These make the team walk and talk.

## Findings

- **The slide is a pure opener.** Nothing leaves it; it overlaps in topic with `ml-customs`'s dashboard (accuracy paradox) on purpose, kept to one quick fit with `DummyClassifier`.
- **The customers' letters are soft.** The task text already says "five folds that keep each customer's payments together", and the starter imports `StratifiedGroupKFold`; the letters explain *why* (bursts per card), which the reveal repeats. Consider dropping "keep each customer's payments together" from the task to make the clue hard.
- **The board's memo is soft.** The grader enforces the 35 % and its message says by how much a model falls short, so a team can pass without reading it. The price list is hard: the check requires the threshold 0.05 exactly.
- **The final's lock code is partly guessable**: 37 is FraudGuard's grouped mean AP (plausible range 30–45) and 27 the call share (20–35); with no attempt limit, about 200 tries.
- **`lucky` is computed against the brochure's 0.91.** The check compares against the stored vendor AP, so a team that recomputes the vendor's AP itself in the audit station also passes; the brochure edge is hard only in the sense that the number must come from somewhere.
- **Run times** (Node Pyodide on a fast laptop): slide and brochure 0.15 s; audit 0.6 s + 0.6 s check; dispute counter 0.8 s + 0.8 s; call centre 1.3 s + 0.8 s; switch 0.8 s. A laptop 3–4 times slower stays under the 10 s limit, the call centre is the tightest.
