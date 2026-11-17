# The Miracle Spa: flow

What a team has to carry from where to where in `stats-spa`. Hand-maintained with the `room-flow` skill; update it when the room's puzzles, clues, reveals or locks change. Values and solutions: [the walkthrough](../walkthroughs/stats-spa.en.md).

```mermaid
flowchart LR
  doctorchart[/"🔎 The spa doctor's intake chart"/]
  curecard[/"🔎 The cure card"/]
  bathnotice[/"🔎 The notice by the bath hall door"/]
  registration[/"🔎 The study registration"/]
  clipping[/"🔎 The newspaper clipping"/]
  factbox[/"🔎 Mira's fact box"/]

  d_poster[("pump_room.py<br/>guests")]
  d_wall[("guestbook.py<br/>stays, replies")]
  d_diaries[("diaries.py<br/>diaries")]
  d_lab[("lab.py<br/>study")]
  d_towns[("pharmacies.py<br/>sales")]

  subgraph p1["Open from the start"]
    poster["1 · The pump room poster<br/>confounding, stratifying by age band"]
    wall["2 · The wall of thanks<br/>survivorship bias, nights from dates"]
    lab["5 · The spa's laboratory<br/>20 t-tests, Bonferroni"]
  end

  subgraph p2["Needs an earlier code"]
    survey["3 · The director's filing cabinet 🔒<br/>selection bias, reweighting the replies"]
    diaries["4 · Dr. Albrecht's study 🔒<br/>regression to the mean, control group"]
    towns["6 · The spa administration 🔒<br/>difference in differences"]
  end

  subgraph p3["Final lock"]
    press{{"7 · The night porter's telephone<br/>final code 64 62 42 31"}}
  end

  d_poster --> poster
  d_wall --> wall
  d_wall --> survey
  d_diaries --> diaries
  d_lab --> lab
  d_towns --> towns

  doctorchart -->|"🔎 bands under 40 / 40–59 / 60+"| poster
  curecard -->|"🔎 a full cure = 21 nights"| wall
  bathnotice -->|"🔎 cures starting 3 Feb – 30 Mar 2025 cancelled"| diaries
  registration -->|"🔎 α = 0.05 for the whole study, Welch"| lab
  clipping -->|"🔎 Elisa water in the taps from 1 July 2024"| towns
  factbox -->|"🔎 four lines: share better, survey share,<br/>cancelled drop %, Talheim drop %"| press

  wall ==>|"🔒 combination 179 = guests who left early"| survey
  poster ==>|"🔒 dial 71 = % of heavy drinkers aged 60+"| diaries
  lab ==>|"🔒 code 73 = headache p × 20 in hundredths"| towns

  wall ==>|"🔢 64 in 100 felt better"| press
  survey ==>|"🔢 about 62 in 100"| press
  diaries ==>|"🔢 cancelled cures: −42 %"| press
  towns ==>|"🔢 Talheim: −31 %"| press

  classDef station fill:#8fb8de,stroke:#2b5d8a,color:#10263b
  classDef locked fill:#e0b36a,stroke:#8a5a12,color:#3a2504
  classDef clue fill:#e8e2b0,stroke:#8a7f2b,color:#2e2a0b
  classDef data fill:#b9c4cc,stroke:#55636e,color:#1c2329
  classDef final fill:#9fd4a3,stroke:#2f7a36,color:#0f2e12
  class poster,wall,lab station
  class survey,diaries,towns locked
  class doctorchart,curecard,bathnotice,registration,clipping,factbox clue
  class d_poster,d_wall,d_diaries,d_lab,d_towns data
  class press final
```

| Arrow | Meaning |
|---|---|
| `==>` thick | A lock code or a fact box number moves from one station to another |
| `-->` solid | A clue or data file the station can't be solved without |
| `-.->` dotted | Context only (none in this room) |

## Phases

- **Start:** 3 stations open at once (pump room poster, wall of thanks, laboratory), one per room of the upper floor, each with its clue in the same room. A team of 3 takes one each; a team of 5 pairs up.
- **Second wave:** 3 locked stations, each opened by the result of exactly one first-wave station: the director's filing cabinet by the wall (179), Dr. Albrecht's cabinet by the poster (71), the administration's file by the lab (73). So the team runs as three parallel lanes of two stations.
- **Final:** the telephone needs four bold numbers from four reveals (wall, survey, diaries, towns) and the fact box's order.

## Chains

- Wall of thanks → filing cabinet → telephone, pump room poster → Dr. Albrecht's study → telephone, laboratory → spa administration → telephone: 3 stations each.
- The wall also feeds the telephone directly (64).
- No chain is longer than the others; the lab lane (20 tests, then the difference in differences) is probably the slowest.

## Hand-offs

- 3 lock codes and 4 fact box numbers move between stations (7 station-to-station hand-offs).
- 6 clues, each needed by exactly one station; 5 data files, `guestbook.py` shared by the wall and the survey (the survey needs the departure cards from the same guest list).

## Where things are

- Every station's clue is in its own room: the intake chart above the fountain (6,1) for the poster (4,5); the cure card (26,1) next to the wall of thanks (22,1) in the foyer; the registration (16,1) right above the lab bench (15,2); the bath notice (4,10) across the bath hall from Dr. Albrecht's cabinet (12,11); the clipping (16,10) beside the administration desk (19,12).
- The fact box lies on the writing desk in the administration office (22,16), while the telephone is in the foyer by the exit (26,3): someone has to walk it over or read it out.
- The locks connect rooms: the foyer opens the administration's filing cabinet, the pump room opens the bath hall cabinet, the lab opens the administration's file.

## Findings

- **The registration's α is guessable.** 0.05 only appears on the registration (the task says "at the study's registered level"), but it is everyone's default, so a team can skip the clue. Its other content (main outcome back pain, Welch) is story; the grader accepts Welch and Student p-values alike.
- **Each naive reading fails its check:** the pooled difference as `adjusted_diff` (−2.17 vs −0.09), the plain mean of the bands, the share among all guests as `plaque_share`, the brochure's 0.75 as `corrected_share`, all guests in `cure_drop` and a t-test of the after months only, `n_corrected = n_raw` (3), and a difference in differences against all 24 earlier months (−0.93 vs +0.22) each get their own message.
- **The final is four two-digit numbers,** not true/false choices, so it can't be guessed; each number is in bold in its station's reveal, and the fact box says which.
- **The poster and the lab feed no fact box line;** they open locks instead, so every station is on a path to the final.
- **The survey station has no clue of its own;** it needs the lock code and the departure cards from the shared guest list.
