# The Weather Station Archive: flow

What a team has to carry from where to where in `pandas-weather`. Hand-maintained with the `room-flow` skill; update it when the room's puzzles, clues, reveals or locks change. Values and solutions: [the walkthrough](../walkthroughs/pandas-weather.en.md).

```mermaid
flowchart LR
  mastphoto[/"🔎 The photo of the north mast"/]
  codecard[/"🔎 The code card"/]
  preface[/"🔎 Last year's yearbook"/]
  letter[/"🔎 The committee's letter"/]
  wallmap[/"🔎 The map on the archive wall"/]

  d_register[("register.py<br/>register_json")]
  d_yearbook[("yearbook.py<br/>logger")]
  d_logbook[("logbook.py<br/>logbook")]
  d_mast[("mast.py<br/>api_get")]
  d_website[("website.py<br/>saved_pages")]

  subgraph p1["Open from the start"]
    register["1 · The instrument cabinet<br/>json_normalize, record_path and meta"]
    yearbook["2 · The yearbook shelf<br/>resample by local days"]
    logbook["3 · Agnes's logbook<br/>tz_localize, the missing and doubled hour"]
    mast["4 · The mast computer<br/>paged API, next cursor, a voided window"]
  end

  subgraph p2["Needs an earlier code"]
    website["5 · The archive computer 🔒<br/>BeautifulSoup, read_html, decimal commas"]
  end

  subgraph p3["Final lock"]
    radio{{"6 · The radio<br/>final code 197 0250A 3"}}
  end

  d_register --> register
  d_yearbook --> yearbook
  d_logbook --> logbook
  d_mast --> mast
  d_website --> website

  mastphoto -->|"🔎 the mast computer reads the anemometer at the top, 10 m"| register
  preface -->|"🔎 ice day: max < 0 °C, frost day: min < 0 °C,<br/>days on the station clock"| yearbook
  codecard -->|"🔎 E = anemometer de-iced"| logbook
  letter -->|"🔎 readings within 10 min of work on the instrument are void"| mast
  wallmap -->|"🔎 within 30 km, gust ≥ 140 km/h"| website
  letter -->|"🔎 gust × calibration factor, whole km/h;<br/>time on the station clock"| radio

  logbook ==>|"📤 de-iced at 21:10 and 01:45 UTC"| mast
  yearbook ==>|"🔒 password 204 = ice days"| website

  mast ==>|"🔢 205 km/h at 00:50 UTC"| radio
  register ==>|"🔢 factor 0.962"| radio
  website ==>|"🔢 3 stations confirm"| radio

  classDef station fill:#8fb8de,stroke:#2b5d8a,color:#10263b
  classDef locked fill:#e0b36a,stroke:#8a5a12,color:#3a2504
  classDef clue fill:#e8e2b0,stroke:#8a7f2b,color:#2e2a0b
  classDef data fill:#b9c4cc,stroke:#55636e,color:#1c2329
  classDef final fill:#9fd4a3,stroke:#2f7a36,color:#0f2e12
  class register,yearbook,logbook,mast station
  class website locked
  class mastphoto,codecard,preface,letter,wallmap clue
  class d_register,d_yearbook,d_logbook,d_mast,d_website data
  class radio final
```

| Arrow | Meaning |
|---|---|
| `==>` thick | A result, lock code or final part moves from one station to another |
| `-->` solid | A clue or data file the station can't be solved without |
| `-.->` dotted | Context only (none in this room) |

## Phases

- **Start:** 4 stations open at once (instrument cabinet, yearbook shelf, logbook, mast computer), one per corner of the station except the kitchen. A team of 4 takes one each; the mast computer can be started at once (paging, flattening, duplicates) but needs the logbook's de-icing times to finish.
- **Second wave:** the archive computer, behind the yearbook's 204 ice days.
- **Final:** the radio needs the mast computer's 205 km/h at 00:50 UTC, the cabinet's factor 0.962 and the archive computer's 3, plus the letter's rule (multiply, round) and its own A/B convention. The team still has to compute 205 × 0.962 = 197.2 and turn 00:50 UTC into 02:50 summer time (A).

## Chains

- Logbook → mast computer → radio and yearbook → archive computer → radio: 3 stations each.
- Instrument cabinet → radio: 2.
- Every station is on a hard path into the final; none can be skipped.

## Hand-offs

- Between stations: 1 result (de-icing times into the mast computer), 1 lock code (204) and 3 final parts.
- Clue to station: 6 hard edges from 5 clues; the letter serves both the mast computer and the radio.

## Where things are

- Instrument room (top left): mast computer and instrument cabinet, the mast photo hung right beside the cabinet. The mast computer's rule is on the letter in the office (top right), and its de-icing times come from the logbook in the same office: someone walks across the hall.
- Entrance hall (top middle): exit, radio, handbook and the code card, which the logbook in the office needs.
- Office (top right): the logbook and Agnes's desk with the letter, which the final at the radio needs again.
- Archive (bottom left): yearbook shelf with the preface on the reading desk by the window, and the archive computer under the wall map. The archive's two stations chain (204 opens the computer) without leaving the room.
- Kitchen (bottom right): decoration only.

## Findings

- **The final's last part is a single digit** (3 confirming stations), but the gust and the A/B time can't be guessed.
- **The doubled hour is tested twice:** the logbook's check rejects a de-icing read as summer time (00:45 UTC) with its own message, and the final needs the gust's own time on the station clock (00:50 UTC = 02:50A), the other side of the clock change from the de-icing (02:45B). A team that has only seen "02:45" in the logbook and "02:50" on the form may wonder why the gust at 02:50 survives a de-icing at 02:45: the letters A and B are the answer.
- **The mast computer's wrong answers each get a message:** only the first page, 149 rows with the page-boundary repeats, the raw 214, and 209 from voiding only the 01:40 reading.
- **The logbook's starter parses the dates** (`format="%d.%m.%Y %H:%M"`), so the station is about time zones only.
- **The yearbook's traps:** counting in UTC days (199 / 346 instead of 204 / 340) and counting the one-hour 1 January 2026 at the end (205 / 341) each get their own message.
- **The archive computer's traps:** reading `152,4` as 1524 (pandas' default `thousands=","`) and including stations beyond 30 km get their own messages; a station's "–" must become NaN.
- No `requires`; the one lock is a code from a reveal.
