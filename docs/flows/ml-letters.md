# The Anonymous Letters: flow

What a team has to carry from where to where in `ml-letters`. Hand-maintained with the `room-flow` skill; update it when the room's puzzles, clues, reveals or locks change. Values and solutions: [the walkthrough](../walkthroughs/ml-letters.en.md).

```mermaid
flowchart LR
  collectioncard[/"🔎 The card on the post box"/]
  theonote[/"🔎 Theo's note"/]
  magistrateletter[/"🔎 The magistrate's letter"/]
  noticeboard[/"🔎 The parish noticeboard"/]

  d_all[("letters.py<br/>letters: 12 anonymous letters en/de; envelopes: their texts;<br/>archive: 140 texts by 5 suspects en/de; stop_words en/de")]

  subgraph p1["Open from the start"]
    postmarks["1 · The envelopes<br/>re.search with groups, three stamp formats, pd.to_datetime"]
    tally["2 · The tally sheet<br/>split vs re.findall, lower, Counter, stop words"]
    phrase["3 · The typewriter<br/>CountVectorizer n-grams, binary document frequency"]
    odd["4 · The corkboard<br/>TfidfVectorizer, cosine_similarity, heaviest word"]
    trial["5 · Theo's laptop<br/>fit vs transform, Pipeline, MultinomialNB, accuracy"]
  end

  subgraph p3["Final lock"]
    verdict{{"6 · The evidence cupboard 🔒<br/>final code 10097, Pipeline + MultinomialNB on the archive,<br/>≥ 9 in 10 on sealed texts, writer Hollmann, letter 7 by Lerch"}}
  end

  d_all -->|"📄 envelopes"| postmarks
  d_all -->|"📄 letters, stop_words, show_bars"| tally
  d_all -->|"📄 letters"| phrase
  d_all -->|"📄 letters"| odd
  d_all -->|"📄 archive"| trial
  d_all -->|"📄 archive, letters"| verdict

  collectioncard -->|"🔎 franked the morning after posting: minus 1 day"| postmarks
  theonote -->|"🔎 test_size 0.25, stratify, random_state 52"| trial
  magistrateletter -.->|"🔎 at least 9 of 10 sealed texts right"| verdict
  noticeboard -.->|"🔎 who the five suspects are"| verdict

  postmarks ==>|"🔢 code digits 1–4: first letter posted 10.09"| verdict
  odd ==>|"🔢 code digit 5: letter 7 is the odd one"| verdict
  odd -.->|"📤 which letter is the copycat's"| verdict
  trial -.->|"📤 a repaired Pipeline to reuse"| verdict

  classDef station fill:#8fb8de,stroke:#2b5d8a,color:#10263b
  classDef locked fill:#e0b36a,stroke:#8a5a12,color:#3a2504
  classDef clue fill:#e8e2b0,stroke:#8a7f2b,color:#2e2a0b
  classDef data fill:#b9c4cc,stroke:#55636e,color:#1c2329
  classDef final fill:#9fd4a3,stroke:#2f7a36,color:#0f2e12
  class postmarks,tally,phrase,odd,trial station
  class collectioncard,theonote,magistrateletter,noticeboard clue
  class d_all data
  class verdict final
```

| Arrow | Meaning |
|---|---|
| `==>` thick | A result or lock code moves from one station to another |
| `-->` solid | A clue or data file the station can't be solved without |
| `-.->` dotted | Context only: the value is also in the task text, starter or hints, or it only helps to judge a result that the check verifies anyway |

The intro sets the story (twelve letters before Saturday's jam contest, five names on the constable's list), says Python loads slowly and that every text is there as `"en"` and `"de"`; it carries no value, so it has no node. The final lock's `from` names only the corkboard; its first four digits come from the envelopes' reveal, as the lock text says.

## Phases

- **Start:** all 5 stations are open at once, each on the one data file. None needs another station's result, so a team of 2–5 can split freely: the envelopes (regex) and Theo's laptop (needs a clue) are the longest, the tally and the typewriter the shortest.
- **Final:** the evidence cupboard, behind 10097 (the envelopes' first posting date 10.09, the corkboard's letter 7).
- Width 5, then 1.

## Chains

- Envelopes → cupboard and corkboard → cupboard: 2 stations each, the only hard chains.
- Tally, typewriter and Theo's laptop feed nothing hard: they teach the steps the final reuses (stop words, n-grams, a Pipeline that fits the vectorizer once).

## Hand-offs

- Between stations: 2 hard (1009 and 7 into the final code) and 2 soft (which letter is the copycat's, the repaired Pipeline).
- From clues: 4 clues, 2 hard (the post box card, Theo's note) and 2 soft (the magistrate's letter, the noticeboard).

## Where things are

- (x, y in px; tiles are 32 px.) The hall is north-west with the exit (256, 32), the handbook on the parcel scales (384, 64) and the post box with its card (320, 64) beside the door. The counter runs across the hall: Theo's laptop (160, 128) with his note next to it (192, 128). The constable's desk (96, 192) and the typewriter (352, 192) stand below it; the noticeboard hangs on the hall's north wall (96, 32). The sorting room is north-east: the corkboard (544, 32) and the sorting frame with the envelopes (544, 96). The back office is south, through the opening below the hall: the evidence cupboard (544, 384) with the magistrate's letter framed beside it (576, 352).
- Next to their station: Theo's note on the same counter as the laptop, the magistrate's letter beside the cupboard.
- Away from their station: the post box card is by the hall's door, about 7 tiles from the sorting frame in the next room; the noticeboard is in the hall, far from the cupboard. The lock's two numbers come from the sorting room's two stations, so whoever solved them reports to the back office.

## Findings

- **Tally and typewriter feed nothing.** They are self-contained exercises; their reveals (the contest words, "believe you me" in 8 letters) are story. The model learns the pet phrase anyway, so this is by design, but a team that skips them still escapes.
- **The magistrate's letter is soft.** The grader enforces the 0.9 and its message says how far a model falls short; every word-level vectorizer setting tried scores 0.94–1.0 on the sealed texts.
- **The noticeboard is soft.** `archive["author"]` already holds the surnames the final asks for; the board only puts faces to them (and Thursday evenings to the postmarks).
- **Naive paths fail with their own message:** `split()` without lowercasing or stripping punctuation (tally), counting stop words (tally), raw phrase counts (typewriter gives "shame on you", 10 times in 3 letters), raw counts for the heaviest word (corkboard gives "the"), the postmark date instead of the posting date, a regex that reads only one stamp format (the grader tries 36 envelopes, 24 of them sealed).
- **Not every naive path fails:** plain counts with cosine similarity also find letter 7 as the odd one; only the heaviest-word part of the corkboard needs TF-IDF.
- **The final names from a small set** (5 × 4 writer pairs), so the check also requires a fitted `Pipeline` ending in `MultinomialNB` that scores ≥ 0.9 on sealed texts and whose own predictions give `writer` and `copycat_by`.
- **Run times** (Node Pyodide on a fast laptop): every reference solution with its check runs in under 0.1 s.
