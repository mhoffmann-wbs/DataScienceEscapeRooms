# The Pass Road: flow

What a team has to carry from where to where in `ml-avalanche`. Hand-maintained with the `room-flow` skill; update it when the room's puzzles, clues, reveals or locks change. Values and solutions: [the walkthrough](../walkthroughs/ml-avalanche.en.md).

```mermaid
flowchart LR
  officerule[/"🔎 The note by the door"/]
  logbooks[/"🔎 The logbooks"/]
  jurypos[/"🔎 The poster"/]
  measurementboard[/"🔎 The measurement board"/]
  apprenticeboard[/"🔎 The apprenticeship board"/]
  councilminutes[/"🔎 The commission's minutes"/]
  bulletinstandard[/"🔎 The bulletin standard"/]

  d_all[("records.py<br/>days: 15 winters, 8 measurements + avalanche; today: 5 slopes")]

  subgraph p1["Open from the start"]
    forecasters["1 · One forecaster<br/>variance: 5 unpruned trees on bootstrap samples"]
    committee["2 · The committee<br/>bagging: majority vote, BaggingClassifier"]
    forest["3 · The forest<br/>max_features, bootstrap, OOB, feature_importances_"]
    apprentices["4 · The apprentices<br/>boosting: learning_rate, staged log loss"]
  end

  subgraph p2["Needs a lock code"]
    council["5 · The council 🔒<br/>VotingClassifier hard and soft, recall at 0.5"]
  end

  subgraph p3["Final lock"]
    bulletin{{"6 · The bulletin 🔒<br/>final code 9556, ensemble, threshold from the cost of a miss,<br/>sealed recall 85 and accuracy 80, closed slopes 5, 7, 12"}}
  end

  d_all -->|"📄 days"| forecasters
  d_all -->|"📄 days"| committee
  d_all -->|"📄 days"| forest
  d_all -->|"📄 days, show_plot"| apprentices
  d_all -->|"📄 days"| council
  d_all -->|"📄 days, today"| bulletin

  officerule -->|"🔎 test_size 0.25, stratify, random_state 6"| forecasters
  officerule -->|"🔎 test_size 0.25, stratify, random_state 6"| committee
  officerule -->|"🔎 test_size 0.25, stratify, random_state 6"| forest
  officerule -->|"🔎 same split, again for the exam"| apprentices
  officerule -->|"🔎 test_size 0.25, stratify, random_state 6"| council
  officerule -->|"🔎 test_size 0.25, stratify, random_state 6"| bulletin
  logbooks -.->|"🔎 winters 1987, 1994, 2003, 2011, 2019 as seeds"| forecasters
  logbooks -.->|"🔎 the same five winters"| committee
  jurypos -.->|"🔎 members must differ"| forest
  measurementboard -->|"🔎 measurements numbered from 1: new_snow 6, wind 3"| forest
  apprenticeboard -->|"🔎 max_depth 5, exam = quarter of the training days"| apprentices
  councilminutes -->|"🔎 logreg, 25 neighbours (both scaled), tree depth 5"| council
  bulletinstandard -->|"🔎 recall 85, accuracy 80, a jury not a single tree"| bulletin

  forecasters -.->|"📤 the same five trees, rebuilt"| committee
  forest ==>|"🔒 code digits 1–2: top two = 3 and 6"| council
  committee ==>|"🔒 code digits 3–4: bagged = 87 %"| council
  apprentices ==>|"🔒 code digits 1–2: best_n = 95"| bulletin
  council ==>|"🔒 code digits 3–4: soft recall 56 %"| bulletin
  council ==>|"📤 a miss costs more than a closed road: lower the threshold"| bulletin
  forecasters -.->|"📤 one tree is too unstable"| bulletin
  committee -.->|"📤 bagging as a jury"| bulletin
  forest -.->|"📤 a forest as a jury"| bulletin

  classDef station fill:#8fb8de,stroke:#2b5d8a,color:#10263b
  classDef locked fill:#e0b36a,stroke:#8a5a12,color:#3a2504
  classDef clue fill:#e8e2b0,stroke:#8a7f2b,color:#2e2a0b
  classDef data fill:#b9c4cc,stroke:#55636e,color:#1c2329
  classDef final fill:#9fd4a3,stroke:#2f7a36,color:#0f2e12
  class forecasters,committee,forest,apprentices station
  class council locked
  class officerule,logbooks,jurypos,measurementboard,apprenticeboard,councilminutes,bulletinstandard clue
  class d_all data
  class bulletin final
```

| Arrow | Meaning |
|---|---|
| `==>` thick | A result or lock code moves from one station to another |
| `-->` solid | A clue or data file the station can't be solved without |
| `-.->` dotted | Context only: the value is also in the task text, starter or hints, or it only helps to judge a result that the check verifies anyway |

The intro only says that Python loads slowly on the first puzzle, so it has no node. The manifest's `uses` lists are drawn where they carry something: station 2's `uses` of station 1 is dotted, and the final's `uses` of 1, 2 and 3 are dotted (only 4 and 5 give lock digits). The final lock's `from` names only station 4; the digits from station 5 come from the lock text.

## Phases

- **Start:** 4 stations open at once (one forecaster, the committee, the forest, the apprentices), each with its own data load and none needs a result from another: a team of 4 gets one each, a team of 2 or 3 shares them. The committee's manifest `uses` of station 1 is not enforced, and its task re-builds the five trees anyway.
- **Second wave:** only the council. Its cabinet opens with 3687 (forest's two measurements, 3 and 6, then the committee's 87 %), so it waits for two stations, not one, even though its `lock.from` names only the forest.
- **Final:** the teleprinter opens with 9556 (apprentices' 95 trees, the council's 56 % recall). The final's task then needs the threshold lesson from the council's reveal and the standard clue.
- Width is 4, then 1, then 1: the middle and the end are single file, and the council and the bulletin can't be worked on in parallel (the bulletin's lock needs the council's recall).

## Chains

- Committee → council → bulletin and forest → council → bulletin: 3 stations each, both through the council's lock.
- Apprentices → bulletin: 2 stations; the apprentices are the only station that feeds the final alone.
- Longest by story: one forecaster → committee → council → bulletin, 4 stations, but the first link is soft (the committee re-builds the trees from the same recipe), so the hard chain is 3.

## Hand-offs

- Between stations: 5 pieces of lock code in two codes (3 and 6 from the forest, 87 from the committee, 95 from the apprentices, 56 from the council), 1 lesson (the threshold, from the council's reveal), and 4 dotted context links (3 into the final, 1 into the committee).
- From clues: 7 clues, 5 hard (the note by the door feeds all 6 stations; measurement board, apprenticeship board, minutes and bulletin standard feed one each), 2 soft (the logbooks, the poster).

## Where things are

- The room (x, y in px; tiles are 32 px): the entrance and handbook in the north-centre, with the note by the door (416, 32) and the measurement board (512, 32) beside the exit. The forest sits north-west (128, 64) and the apprentices north-east (768, 64); the one forecaster in the centre (416, 352), the committee south-west (256, 448); the council east (800, 320) and the bulletin south-east (768, 448).
- Next to their station: the poster next to the forest (4 tiles), the apprenticeship board next to the apprentices (3 tiles), the minutes next to the council (3 tiles).
- Away from their station: the note by the door hangs in the north-centre and feeds every station, 10 to 12 tiles from the apprentices, council and bulletin; the measurement board hangs 12 tiles from the forest that needs it; the logbooks are in the west (96, 288), 10 tiles from the forecaster's terminal; the bulletin standard (608, 288) is between the council and the bulletin, 5 tiles from the teleprinter.
- The council's lock is at the east wall but its two code pieces come from the north-west (forest) and south-west (committee): the longest walk in the room, and the forest, committee and council are in three corners.

## Findings

- **Station 1 can be skipped without cost.** Nothing leaves it: no lock digit, no number. The committee asks the team to rebuild the same five trees with `_five_trees` (the same check), so a team that starts at the committee has done station 1's work and lost only the 308-disagreements lesson. It is the best candidate for the station a fast team skips, and its reveal is not needed later. It works as a warm-up, which is its job, but then its `uses` entries in the committee and the final overstate it.
- **The logbooks are soft.** The check compares `disagree` and `vote_acc` with the team's own trees, so any bootstrap seeds pass; the winters only make a team's numbers match the reveal (308, 85.9 %). The poster is soft too: the starter shows the clones' `max_features=None, bootstrap=False`, and the check names the problem in its message.
- **The final's `uses` list overstates the dependency.** It names 5 stations, but only the apprentices (95) and the council (56) hand over something; the forecasters, committee and forest results are never used (the check only needs an ensemble class and a threshold). That is fine as story, but the walkthrough's "Needs" column reads as if all 5 were required.
- **The codes are guessable, partly.** Both are 4 digits. Once the forest is solved, the council's last two digits are the bagged score in whole percent, in practice 85 to 89, so a team could try 5 to 10 codes and skip the committee. The bulletin lock's recall digits (56) are likely 40 to 70, so about 30 tries. I did not find an attempt limit in the checks; if the game has none, brute force works on the second halves. The apprentices' 95 is harder to guess (two digits from 4 up to 300).
- **The council's lock has two sources but one `from`.** The code needs the forest (3 and 6) and the committee (87), and the lock text says so, but the manifest's `lock.from` only names the forest. The same goes for the bulletin: `from` is the apprentices, the recall digits come from the council. Harmless in the game; the summary table understates what the lock needs.
- **The measurement board is hard only through numbering.** `top_two` must use the office's 1-based numbers, and `X.columns` shows the order, so a team could derive the numbers; the check message ("counts from 0") also names the mistake. The walkthrough computes the numbers with `list(X.columns).index(...) + 1`.
- **The bulletin standard can be bypassed by trial.** The task text doesn't give 85 and 80, but the check's messages say how many avalanches per 100 were missed, so a team that lowers the threshold until the message goes away passes without ever reading the clue.
- **The final's content lesson is carried by one reveal.** The council's reveal (56 % at 0.5, "a miss costs more") and the standard clue are the only sources for the threshold idea; both are on the path, since the council's recall is also a lock digit. The final's closed list is designed to be the same for every passing threshold (the generator checks the windows), so a passing threshold doesn't fail on the list.
- To check in playtests: the first-puzzle load time of Python with scikit-learn, and whether 30 minutes is enough with the council behind a two-station lock. (Lock digits come from the reveals, not from the team's own runs, so a team whose bagging seed scores 86 or 88 % still reads 87 in the committee's reveal.)
