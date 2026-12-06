# Lights Out: flow

What a team has to carry from where to where in `linux-basement`. Hand-maintained with the `room-flow` skill; update it when the room's puzzles, clues, reveals or locks change. Values and solutions: [the walkthrough](../walkthroughs/linux-basement.en.md).

Every player has their own Linux machine (`door-ctl`, set up by `setup.sh`), so nothing a player changes on it reaches teammates; only answers, reveals and the solved state are shared.

```mermaid
flowchart LR
  clock[/"🔎 Wall clock"/]
  noticeboard[/"🔎 Noticeboard"/]
  storm[/"🔎 Storm warning"/]
  rules[/"🔎 Server room rules"/]
  intro(["Intro · Saturday 6 December"])

  d_shared[("setup.sh<br/>/srv/shared/handover/…")]
  d_log[("setup.sh<br/>/var/log/doorctl/door.log")]
  d_inv[("setup.sh<br/>/srv/inventory, upsctl + man page")]
  d_badges[("setup.sh<br/>/srv/doorctl: doorctl.conf, backup/*.badge")]

  subgraph p1["Open from the start"]
    handover["1 · Sanna's desk<br/>cd, ls -a, hidden files, cat"]
    doorlog["2 · Log printer<br/>grep -n, tail -n +N, grep -c"]
    monitor["4 · Security monitor<br/>grep -o, sort, uniq -c, sort -rn"]
    badges["5 · Badge cabinet<br/>mkdir, grep -l, cp, rm (shell check)"]
  end

  subgraph p2["Needs an earlier result"]
    ups["3 · UPS console<br/>find -name, 2>/dev/null, --help vs man"]
  end

  subgraph p3["Final lock"]
    keypad{{"6 · Door panel<br/>orbit tango pixel lemon"}}
  end

  d_shared --> handover
  d_log --> doorlog
  d_log --> monitor
  d_badges --> monitor
  d_inv --> ups
  d_badges --> badges

  intro -->|"📜 tonight = 2026-12-06 folder, not 12-05 (tern)"| handover
  clock -->|"🔎 power cut at 23:47, not the dips at 21:10, 22:31"| doorlog
  noticeboard -->|"🔎 Olli Berg's badge stays off the list"| badges
  storm -.->|"🔎 context only"| doorlog
  rules -.->|"🔎 Tab, up arrow, careful with rm"| badges

  handover ==>|"📤 battery rack = gull"| ups
  monitor -.->|"📤 7031 = Olli Berg, used all evening"| badges

  doorlog ==>|"🔢 ORBIT (13 denied at B2)"| keypad
  ups ==>|"🔢 TANGO (north-2: 38 min)"| keypad
  monitor ==>|"🔢 PIXEL (Olli Berg)"| keypad
  badges ==>|"🔢 LEMON (5 night-shift badges)"| keypad

  classDef station fill:#8fb8de,stroke:#2b5d8a,color:#10263b
  classDef locked fill:#e0b36a,stroke:#8a5a12,color:#3a2504
  classDef clue fill:#e8e2b0,stroke:#8a7f2b,color:#2e2a0b
  classDef data fill:#b9c4cc,stroke:#55636e,color:#1c2329
  classDef final fill:#9fd4a3,stroke:#2f7a36,color:#0f2e12
  classDef intro fill:#d4b8e0,stroke:#6a3d80,color:#2a1236
  class handover,doorlog,monitor,badges,ups station
  class clock,noticeboard,storm,rules clue
  class d_shared,d_log,d_inv,d_badges data
  class keypad final
  class intro intro
```

| Arrow | Meaning |
|---|---|
| `==>` thick | A result or code word moves from one station to another |
| `-->` solid | A clue, data or intro fact the station can't be solved without |
| `-.->` dotted | Context only: helps, but the check passes without it |

## Phases

- **Start:** 4 stations open at once (Sanna's desk, log printer, security monitor, badge cabinet): enough for a team of 4, and a team of 5 pairs up on the badge cabinet.
- **Second wave:** the UPS console needs the battery rack's name from Sanna's desk (the first station most teams try).
- **Final:** the door panel needs all four words.

## Chains

- Sanna's desk → UPS console → door panel: 3 stations, the longest path.
- Every other station → door panel: 2 stations.

## Hand-offs

- Between stations: 1 hard (gull), 1 soft (the monitor's Olli Berg confirms the noticeboard), plus 4 code words into the panel.
- From clues: 2 hard (clock, noticeboard), 2 flavour (storm warning, rules poster), and 1 from the intro (the date picks the handover folder).

## Where things are

- Players arrive in the anteroom by the exit (x 1, y 8), with the handbook, the door panel (x 2, y 6) and the log printer (x 2, y 11) right there; the wall clock (x 2, y 1) and the noticeboard (x 6, y 1) hang on the anteroom's top wall.
- The UPS console stands at the back of the server hall (x 16, y 2), the rules poster on the hall's top wall (x 23, y 1).
- Sanna's desk (x 20, y 14), the security monitor (x 14, y 14), the badge cabinet (x 12, y 12) and the storm printout (x 24, y 14) are in the ops corner.
- The clock is next to the log printer's corner of the anteroom; the noticeboard is in the anteroom, away from the badge cabinet in the ops corner, so whoever works the cabinet has to walk or be told.

## Findings

- **The final can't be shortcut by guessing.** The panel first took four digits, so three known digits left ten tries for the fourth; it now takes four code words (ORBIT, TANGO, PIXEL, LEMON), spelled the same in English and German.
- **Decoys keep each station honest:** the 12-05 hidden handover names rack tern; the log has two short power dips before the cut (all B2 denials: 19, all denials: 28, after the cut at B2: 13); an archived gull config names an offline UPS; badge 9001 (the interns themselves) has 16 swipes against Olli's 19; copying every night-shift badge includes the lost one.
- **The man page and tool output are English only** (`upsctl --help`, `man upsctl`), unlike the handovers and notes, which are in both languages. Real man pages are English too, but German-speaking beginners may need the third hint.
- **Two clues are flavour** (storm warning, rules poster). The rules poster carries useful tips (Tab, up arrow).
- **Untested:** the 30-minute fit for beginners who have never used a terminal; Sanna's desk is meant as the gentle first station, and its third hint is the full command.
