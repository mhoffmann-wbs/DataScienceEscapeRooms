# The Loan Committee: flow

What a team has to carry from where to where in `ml-loans`. Hand-maintained with the `room-flow` skill; update it when the room's puzzles, clues, reveals or locks change. Values and solutions: [the walkthrough](../walkthroughs/ml-loans.en.md).

```mermaid
flowchart LR
  foundersphoto[/"🔎 The founders' photograph"/]
  statute[/"🔎 The statute"/]
  leylaletter[/"🔎 Leyla's letter"/]
  lendingpolicy[/"🔎 The lending policy"/]
  applicationform[/"🔎 The application forms"/]
  newspaper[/"🔎 The newspaper clippings"/]

  d_all[("loans.py<br/>history: 2,000 loans 2012–2019; recent: 800 loans 2020–2023;<br/>members: register with born_abroad; leyla: application 26412")]

  subgraph p1["Open from the start"]
    importance["1 · The vendor's chart<br/>feature_importances_ against permutation_importance on held-out loans"]
    sheet["2 · The transparency sheet<br/>scaled coefficients, near-duplicate income columns"]
    leyla["3 · Leyla's file<br/>one applicant: what-if over the amount and the address"]
    register["4 · The members' register<br/>proxy found with a small tree per column"]
  end

  subgraph p2["Needs a lock code from two stations"]
    audit["5 · The audit terminal 🔒<br/>approval rates vs. rates among those who repaid, threshold 0.5"]
  end

  subgraph p3["Final lock"]
    committee{{"6 · The committee table 🔒<br/>final code 25938; a model without the postcode,<br/>≥ 75 % right and gap ≤ 5 points on sealed loans; approves Leyla"}}
  end

  d_all -->|"📄 history, recent"| importance
  d_all -->|"📄 history"| sheet
  d_all -->|"📄 history, leyla"| leyla
  d_all -->|"📄 history, recent, members"| register
  d_all -->|"📄 history, recent, members"| audit
  d_all -->|"📄 history, recent, members, leyla"| committee

  applicationform -.->|"🔎 field 7 as stated, 7b from the payslip"| sheet
  lendingpolicy -->|"🔎 approve from 0.6"| leyla
  leylaletter -->|"🔎 son's postcode 47104"| leyla
  foundersphoto -.->|"🔎 founders from Kayseri, Cosenza, Kavala, Izmir"| register
  lendingpolicy -->|"🔎 approve from 0.6"| audit
  statute -.->|"🔎 § 3: same chance for every member who repays"| audit
  statute -->|"🔎 ≥ 3 in 4 right, gap ≤ 5 points"| committee
  lendingpolicy -->|"🔎 approve from 0.6"| committee
  newspaper -.->|"🔎 Nordstadt's loans failed 2014–2017"| committee

  register ==>|"🔒 PIN 76·· = born-abroad share in 47112"| audit
  leyla ==>|"🔒 PIN ··78 = her score in her son's postcode"| audit
  audit ==>|"🔒 code 25··· = gap among those who repaid"| committee
  sheet ==>|"🔒 code ··93· = income correlation 0.93"| committee
  importance ==>|"🔒 code ····8 = chart's 8 % for missed payments"| committee
  register ==>|"📤 postcode is the proxy: leave it out"| committee
  leyla -.->|"📤 her address decides, not her finances"| register
  importance -.->|"📤 the postcode barely matters for accuracy"| committee
  sheet -.->|"📤 keep income_declared: overstating predicts defaults"| committee

  classDef station fill:#8fb8de,stroke:#2b5d8a,color:#10263b
  classDef locked fill:#e0b36a,stroke:#8a5a12,color:#3a2504
  classDef clue fill:#e8e2b0,stroke:#8a7f2b,color:#2e2a0b
  classDef data fill:#b9c4cc,stroke:#55636e,color:#1c2329
  classDef final fill:#9fd4a3,stroke:#2f7a36,color:#0f2e12
  class importance,sheet,leyla,register station
  class audit locked
  class foundersphoto,statute,leylaletter,lendingpolicy,applicationform,newspaper clue
  class d_all data
  class committee final
```

| Arrow | Meaning |
|---|---|
| `==>` thick | A result or lock code moves from one station to another |
| `-->` solid | A clue or data file the station can't be solved without |
| `-.->` dotted | Context only: the value is also in the task text, starter or hints, or it only helps to judge a result that the check verifies anyway |

The intro sets the story (Leyla Arslan, founder no. 17, rejected; committee at 9:00; the EU AI Act) and says Python loads slowly; it carries no value, so it has no node. LoanScore's spec (`RandomForestClassifier(n_estimators=100, random_state=0)`) is in every starter that needs it, so no clue carries it.

## Phases

- **Start:** 4 stations open at once (vendor's chart, transparency sheet, Leyla's file, register), each with its own data and none needing another's result. A team of 4 gets one each; a pair takes Leyla and the register first (they open the audit), then the chart and the sheet while the audit runs.
- **Second wave:** only the audit, behind PIN 7678: the born-abroad share in Leyla's postcode (register, 76) and her score from her son's address (Leyla's file, 78).
- **Final:** the committee table, behind 25938: the audit's gap among those who repaid (25), the income correlation (sheet, 93) and the vendor's chart's share for missed payments (8). Its task needs the register's lesson (leave the postcode out), the statute's two numbers and the lending policy's 0.6.

## Chains

- Longest: register → audit → committee and Leyla's file → audit → committee, 3 stations each.
- The vendor's chart and the sheet go straight into the final's code; every station is on a hard path, so none can be skipped.

## Hand-offs

- Between stations: 5 lock-code pieces (76 and 78 into the audit's PIN; 25, 93 and 8 into the final's code) and 1 hard result (postcode is the proxy), plus 4 soft ones.
- Clue to station: 6 hard edges (lending policy ×3, Leyla's letter, statute → final), 4 soft (application forms, founders' photograph, statute → audit, newspaper).

## Where things are

- Credit office (top right): Leyla's file and the sheet, with Leyla's letter and the lending policy on the wall above them. The lending policy is also needed at the audit (archive, bottom left) and the final (boardroom, top left), so someone walks back to it or remembers 0.6.
- Boardroom (top left): the committee table under the founders' photograph and the statute. The statute is also the audit's soft clue, a room away.
- Archive (bottom left): register and audit terminal side by side, the newspaper on the wall. The audit's PIN also needs Leyla's score from the credit office, across the room.
- Hall: handbook and the application forms, which belong to the sheet in the credit office next door. Data corner (bottom right): only the vendor's chart, far from everything else; its digit and the sheet's number travel to the boardroom.

## Findings

- **The chart's piece is a single digit.** The final's last digit (8, the chart's share for missed payments) is small to guess, but the code's other four digits still need the audit and the sheet, and the chart's station is the cheapest way to it.
- **Soft clues:** the application forms (the sheet's lesson works without them), the founders' photograph and the newspaper are context only; the statute is soft for the audit (the task text defines both gaps) and hard only for the final.
- **Guessable parts:** the sheet's `income_hurts` and the final's `approve_leyla` are booleans, but each is checked together with computed values (`strongest`, `income_corr`; the model on sealed loans and its `repaid_gap`).
- **The chart needs held-out loans.** Permutation importance on the training loans gives the same top three, but `postcode_drop` tells them apart: shuffling the postcode costs 0.03–0.04 of ROC AUC on the training loans and under 0.02 on the loans of 2020–2023, and the check rejects the training value with its own message.
- No `requires`; both locks are codes from reveals, as the design rules ask.
