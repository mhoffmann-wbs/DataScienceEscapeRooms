# The Last Keeper: flow

What a team has to carry from where to where in `linux-lighthouse`. Hand-maintained with the `room-flow` skill; update it when the room's puzzles, clues, reveals or locks change. Values and solutions: [the walkthrough](../walkthroughs/linux-lighthouse.en.md).

Every player has their own Linux machine (`beacon`, set up by `setup.sh`), so nothing a player changes on it reaches teammates. That is why the final needs only knowledge from the other stations (one setting each), never their changes to the machine.

```mermaid
flowchart LR
  postit[/"🔎 Sticky note"/]
  calendar[/"🔎 Wall calendar"/]
  card[/"🔎 Farewell card"/]
  radio[/"🔎 Radio message"/]

  d_rotate[("setup.sh<br/>/opt/beacon/bin/rotate: owner 1077, mode 644, CRLF")]
  d_fog[("setup.sh<br/>foghorn (ignores TERM), fogwatch, both as lampd")]
  d_sensors[("setup.sh<br/>readsensors: 3 readings, 1 error")]
  d_archive[("setup.sh<br/>~/edvin-files.tar.gz, dangling schedule link")]
  d_accounts[("setup.sh<br/>/etc/passwd, /etc/group lamp")]
  d_lamp[("setup.sh<br/>/etc/beacon/lamp.conf, lampctl")]

  subgraph p1["Open from the start"]
    rotate["1 · Rotation motor<br/>chown, chmod 750, CRLF, sudo -u"]
    foghorn["2 · Foghorn<br/>pgrep, kill -9, TERM vs KILL"]
    weather["3 · Weather station<br/>a script, >>, 2>>, chmod +x"]
    archive["4 · Edvin's box<br/>tar -xzf -C, ln -sf"]
    register["5 · Keeper's register<br/>/etc/passwd, /etc/group, nologin"]
  end

  subgraph p2["Final lock"]
    lantern{{"6 · Lantern panel<br/>sudo nano lamp.conf, sudo lampctl start"}}
  end

  d_rotate --> rotate
  d_fog --> foghorn
  d_sensors --> weather
  d_archive --> archive
  d_accounts --> register
  d_lamp --> lantern

  postit -.->|"🔎 bad interpreter = Windows line endings"| rotate
  calendar -->|"🔎 December: winter schedule"| archive
  card -.->|"🔎 Edvin's account deleted on Friday"| register
  radio -.->|"🔎 context only"| lantern

  rotate ==>|"🔢 period=12"| lantern
  foghorn ==>|"🔢 horn=auto"| lantern
  weather ==>|"🔢 wind=south"| lantern
  archive ==>|"🔢 schedule=winter"| lantern
  register ==>|"🔢 keeper=harbour"| lantern

  classDef station fill:#8fb8de,stroke:#2b5d8a,color:#10263b
  classDef clue fill:#e8e2b0,stroke:#8a7f2b,color:#2e2a0b
  classDef data fill:#b9c4cc,stroke:#55636e,color:#1c2329
  classDef final fill:#9fd4a3,stroke:#2f7a36,color:#0f2e12
  class rotate,foghorn,weather,archive,register station
  class postit,calendar,card,radio clue
  class d_rotate,d_fog,d_sensors,d_archive,d_accounts,d_lamp data
  class lantern final
```

| Arrow | Meaning |
|---|---|
| `==>` thick | A setting for the lamp moves from a station to the final |
| `-->` solid | A clue or data the station can't be solved without |
| `-.->` dotted | Helps or explains, but the check passes without it |

## Phases

- **Start:** all 5 stations are open at once, one per player for a team of 5; smaller teams take two each.
- **Final:** the lantern panel needs all five settings.

## Chains

- Every station → lantern panel: 2 stations. No chains between stations, so the room is wide rather than deep.

## Hand-offs

- Between stations: 5 settings into the final, none between the five stations.
- From clues: 1 hard (the calendar's month picks the winter schedule), 2 helpful (the sticky note explains the *bad interpreter* error; the farewell card explains why `edvin` has no account), 1 flavour (the radio message).

## Where things are

- Players arrive in the entrance hall (exit at x 1, y 8) with the handbook and the wall calendar (x 7, y 1).
- The service room holds the rotation motor (x 12, y 4) with the sticky note next to it (x 13, y 4) and the foghorn box (x 15, y 7).
- The lantern room, farthest from the exit, has the weather station (x 21, y 1) and the lantern panel (x 22, y 6).
- The keeper's office has Edvin's sea chest (x 12, y 15), the register (x 15, y 14), the farewell card (x 22, y 11) and the radio (x 24, y 13).
- The calendar hangs in the entrance hall, away from the sea chest in the office, so whoever unpacks the archive has to walk or ask.

## Findings

- **The final has nothing to guess:** five settings, checked by a fingerprint in `lampctl`, and the check (`lampctl status`) prints only *ON* or *dark*. Reading `lampctl` shows the five keys but not their values.
- **Traps that teach:** `kill` (TERM) doesn't stop the foghorn; `pkill fog` also kills the fog watch (the player then needs *Reset machine*); `>` instead of `>>` adds nothing new to the logs, which the check shows; the archive extracted elsewhere gives a different link target; `chmod 755` or a fix without `chown` shows in the check's first line.
- **The five stations are independent,** so the room has no chain and no station waits for another; teams split without talking until the final. A later version could chain one setting through another station.
- **`sudo` without a password** lets players change anything on their machine; checks test the exact state, so `chmod 777` or a hand-written state file doesn't pass.
- **Tool output is English** (`readsensors`, `lampctl`); Edvin's notes and the schedules are in both languages.
- **Untested:** whether the weather station's script (the first script for many) fits in 6 minutes, and whether CRLF plus ownership plus mode is too much for one station.
