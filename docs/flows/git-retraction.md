# The Retraction: flow

What a team has to carry from where to where in `git-retraction`. Hand-maintained with the `room-flow` skill; update it when the room's puzzles, clues, reveals or locks change. Values and solutions: [the walkthrough](../walkthroughs/git-retraction.en.md).

Every player has their own Linux machine (`holt-lab`, set up by `setup.sh`) with their own copy of both repositories, so nothing a player commits reaches teammates. The final therefore needs knowledge from other stations (two commit hashes and a tag name), never their commits.

```mermaid
flowchart LR
  email[/"🔎 The editor's email"/]
  postit[/"🔎 Sticky note on the screen"/]
  printout[/"🔎 Printout of the paper"/]
  photo[/"🔎 Group photo"/]

  d_eel[("setup.sh<br/>~/eelgrass: 13 commits, tag paper-v1,<br/>deleted branch dedupe in the reflog")]
  d_ms[("setup.sh<br/>~/manuscript: fig2-cover.csv deleted,<br/>branch maren-edits")]

  subgraph p1["Open from the start"]
    submitted["1 · The submitted version<br/>git tag, git log, switch --detach"]
    bisect["2 · The wrong number<br/>git bisect run, exit codes"]
    dedupe["3 · Lukas's lost branch<br/>git reflog, git branch NAME COMMIT (shell check)"]
    figure["4 · The missing figure<br/>git log -- PATH, git restore --source (shell check)"]
    merge["5 · Two authors, one paragraph<br/>git merge, conflict markers (shell check)"]
  end

  subgraph p2["Final lock"]
    release{{"6 · Reply to the journal<br/>revert 663d2a7, merge b45de9d, tag v1.1 → 31.7 %"}}
  end

  d_eel --> submitted
  d_eel --> bisect
  d_eel --> dedupe
  d_eel --> release
  d_ms --> figure
  d_ms --> merge

  submitted -.->|"📤 paper-v1 prints 34.2 %: a good commit"| bisect
  printout -.->|"🔎 figure 2's data: figures/fig2-cover.csv"| figure
  postit -->|"🔎 Maren's abstract, Tomas's methods"| merge
  email -->|"🔎 tag the fix v1.1"| release
  photo -.->|"🔎 flavour"| submitted

  bisect ==>|"📤 culprit 663d2a7 (surveys[1] is 2025)"| release
  dedupe ==>|"📤 Lukas's fix b45de9d"| release

  classDef station fill:#8fb8de,stroke:#2b5d8a,color:#10263b
  classDef clue fill:#e8e2b0,stroke:#8a7f2b,color:#2e2a0b
  classDef data fill:#b9c4cc,stroke:#55636e,color:#1c2329
  classDef final fill:#9fd4a3,stroke:#2f7a36,color:#0f2e12
  class submitted,bisect,dedupe,figure,merge station
  class email,postit,printout,photo clue
  class d_eel,d_ms data
  class release final
```

| Arrow | Meaning |
|---|---|
| `==>` thick | A result moves from one station to another |
| `-->` solid | A clue or data the station can't be solved without |
| `-.->` dotted | Helps, but the check passes without it |

## Phases

- **Start:** all 5 stations are open at once; the two manuscript stations (figure, merge) work on a second repository, so a team can split by repository.
- **Final:** the reply needs the culprit's hash from the wrong number station, Lukas's commit from his lost branch, and the tag name from the email.

## Chains

- Submitted version → wrong number → reply: 3 stations (the first link is soft: `paper-v1` is visible in `git tag` anyway).
- Lukas's lost branch → reply: 2 stations.
- The two manuscript stations feed nothing into the final.

## Hand-offs

- Between stations: 2 hard (663d2a7, b45de9d), 1 soft (paper-v1 as a known good commit).
- From clues: 2 hard (the sticky note's merge rule, the email's tag name), 1 soft (the printout names the file, which `git log --diff-filter=D` also finds), 1 flavour (the photo).

## Where things are

- Players arrive in the open-plan lab by the exit (x 1, y 8), with the handbook (x 3, y 4). The submitted version (x 7, y 4) and the analysis workstation (x 11, y 4) stand in the lab's top row, Lukas's desk (x 6, y 10) and the manuscript desk (x 11, y 10) below them, with the sticky note right beside the manuscript desk (x 12, y 10).
- The plotter (x 15, y 13) is in the printer corner at the bottom of the lab; the paper printout with figure 2 hangs on the lab's north wall (x 16, y 1), so whoever restores the figure has to walk up or ask. The group photo hangs there too (x 9, y 1).
- Maren's office, farthest from the exit, has her computer (x 23, y 14) and the editor's email on the pinboard (x 21, y 11). The wet lab in the north-east is decoration only.

## Findings

- **The numbers keep the final honest:** the paper's version prints 34.2 %, `main` 12.9 %, reverting the bug alone 34.2 %, adding only Lukas's fix 10.9 %, and only both together give the corrected 31.7 %. The check also requires that `v1.1` builds on `main` (so tagging `paper-v1` again fails).
- **Commit hashes are the same on every machine:** the setup fixes authors, dates and contents, and the guest's git is pinned with the image, so the bisect answer (`663d2a7`) is a hash. A rebuild of the guest with a newer git could change the default abbreviation length; the check would then need the answer reviewed.
- **The manuscript stations feed nothing into the final.** They practise restoring a file and resolving a conflict, which the editor's story motivates; a later version could make the corrected paper part of the reply.
- **Commits by players get real dates,** so no check compares their hashes: checks read branch targets of the setup's own commits, file contents, ancestry and the analysis output.
- **The pager:** `git log` opens `less -FRX`; the handbook explains `q`. Reference solutions use `git --no-pager`.
- **Untested:** whether `git bisect run` with a `grep -q` test is reachable for intermediate students without the third hint; manual `git bisect good/bad` takes 3–4 steps.
