# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project status

Early build. The step-by-step plan, with what is done, is in [docs/PLAN.md](docs/PLAN.md). Mark steps done there as they land, and add new ideas to its "Ideas not yet scheduled" section. Keep this file and the docs below in sync with the code.

## What this is

A browser-based, gather.town-style virtual escape room for data science students: a 2D top-down lobby with presence, chat and proximity voice/video, and doors to themed rooms where teams of 2–5 solve data science puzzles. It ships as a static site on GitHub Pages, with **no backend and no third-party accounts**.

Rooms: `python-lab` ("Quarantine"), `sql-hotel` ("The Blue Index"), `sql-cinema` ("The Last Show", HAVING, subqueries and a first running total), `sql-train` ("Night Train", window functions and CTEs), `sql-metrics` ("Last Orders", product analytics: KPIs from written definitions, a funnel, cohort retention, mean vs. median, CAC per channel, churn), `pandas-market` ("Market Day"), `ts-nordlys` ("Station Nordlys"), `ts-festival` ("Festival Season", with a Prophet-style model, see [docs/prophet-lite.md](docs/prophet-lite.md)), `python-docs` ("The Silent Archive", finding answers in the Python docs), `python-debug` ("The Butterfly House", debugging prewritten scripts), `pandas-ledger` ("The Inherited Ledger", data quality: dtypes, missing values, fuzzy duplicates, mixed date formats, numbers as text, merges that multiply rows), `pandas-weather` ("The Weather Station Archive", messy sources: nested JSON with `json_normalize`, an API paged by a `next` cursor, HTML lists and tables with BeautifulSoup and `read_html`, UTC against local time with the missing and the doubled hour, `resample` by local days), `stats-fair` ("The Rigged Fair"), `stats-ab` ("The Chocolate Experiment", A/B testing with scipy), `stats-press` ("The Midnight Edition", charts that lie: truncated bar axes and the lie factor, running totals, two y axes against an index of 100, log axes and doubling times, counts against rates), `stats-spa` ("The Miracle Spa", knowing when not to believe a correlation: confounding, survivorship and selection bias, regression to the mean, multiple testing, difference-in-differences), `nn-post` ("The Night Post", a dense neural network with a TensorFlow-style model, see [docs/tensorflow-lite.md](docs/tensorflow-lite.md)), `nn-tablets` ("The Varda Tablets", a convolutional network with the same model), `ml-seeds` ("The Seed Bank", clustering with KMeans in scikit-learn), `ml-customs` ("Pier 9", classification with decision trees, KNN and logistic regression), `ml-auction` ("Going Once", regression with linear models), `ml-letters` ("The Anonymous Letters", text data basics: regular expressions, tokenising and stop words, CountVectorizer n-grams, TF-IDF and cosine similarity, a MultinomialNB text classifier in a Pipeline), `ml-courier` ("Rush Hour", feature engineering and selection: date features, distances, encoders and pipelines, data leakage), `ml-avalanche` ("The Pass Road", ensembles: bagging, random forests, boosting, voting and decision thresholds) `ml-fraud` ("The Fraud Desk", judging a model like a reviewer: baselines on rare classes, ROC AUC against average precision, cross-validation spread, leakage across customers with grouped folds, calibration and a cost-based threshold) `linux-basement` ("Lights Out", behind the ☁️ Cloud door, a beginner Linux room on a real Debian in the browser: paths, hidden files, `grep` and pipes, `find`, `man`, copying files), `linux-lighthouse` ("The Last Keeper", Cloud door, intermediate: users and groups, `chown`/`chmod` and a script with Windows line endings, processes and signals, a first script with redirection, `tar` and symbolic links, a root-owned config edited with `sudo`), `git-retraction` ("The Retraction", Cloud door, intermediate: a paper that can't be reproduced; tags, `git bisect run`, `git reflog`, restoring a deleted file, a merge conflict, `git revert` and a release tag), and `ml-loans` ("The Loan Committee", explaining a credit model and checking it for bias: permutation against impurity importance, misleading coefficients, a what-if for one applicant, a proxy for a protected attribute, approval rates against rates among those who repaid). A room should take a beginner team about 30 minutes; puzzle design rules are in [docs/architecture/rooms.md](docs/architecture/rooms.md).

## Stack

Vite + TypeScript + React (UI overlays) around a **Phaser 4** canvas (`import Phaser from 'phaser'`; most Phaser 3 examples still apply); maps from the **Tiled** editor; all art drawn by `scripts/generate-art.mjs`; **Trystero** for P2P (WebRTC); **Pyodide** and **sql.js** in Web Workers; a real Debian Linux in **v86** with **xterm.js** for the Cloud door's shell puzzles (ported from `../LE-010_prep`); CodeMirror 6, i18next (DE/EN), Vitest, zod. Deployed by GitHub Actions to GitHub Pages.

## Commands

```bash
npm install
npm run dev          # Vite dev server
npm run build        # typecheck + production build into dist/
npm run preview      # serve the built dist/ locally
npm run lint
npm run typecheck
npm test             # Vitest, all tests
npx vitest run path/to/file.test.ts   # single test file
npx vitest run -t "test name"         # single test by name
node scripts/generate-art.mjs               # regenerate the tileset and the avatar parts sheet
node scripts/generate-brand.mjs             # redraw the logo, icon and banner in docs/brand/ from the game art
npm run validate-rooms                # room tests: manifests, map placement, data files, reference solutions
node scripts/maps/<roomId>.mjs        # rebuild a room's map.json from its ASCII layout script
node scripts/maps/render.mjs content/rooms/<roomId>/map.json out.png --objects   # preview a map as a PNG
npm run hash-answer -- <roomId>       # re-derive answer hashes from solutions.json (add --write to update the manifest)
npm run walkthrough [-- <roomId>]     # regenerate the instructor walkthroughs in docs/walkthroughs/
npm run instructor-keys               # create the instructor key pair: writes content/instructor.json (commit it); asks for a passphrase
npm run fetch-packages                # download the Pyodide package wheels rooms declare into vendor/pyodide/ (needed for the time series rooms, their tests and builds)
npm run vm:build                      # build the Linux guest for shell puzzles with Docker into vendor/vm/ (about 10 min the first time)
npm run vm:state                      # boot it once in v86 and save the state the browser restores (needed for shell rooms, their tests and builds)
npm run vm:smoke                      # restore that state and check what shell puzzles rely on
npm run vm:run -- <roomId> 'command'   # run a command as a room's user on a fresh copy of its machine (for writing shell rooms)
VITE_AUTHOR=1 npm run build           # production build with the author shortcut enabled
```

Author shortcut (dev server, or a `VITE_AUTHOR=1` build): open `#/room/<roomId>` or `#/room/<roomId>?puzzle=<id or 1-based index>` to jump into an offline copy of a room with a puzzle open and locks ignored. Use it to playtest puzzles without forming a team.

## Rules that apply everywhere

- **Subagents run on Sonnet** (`model: "sonnet"`) whenever that is reasonable: searches, reviews, data prototyping, map and art scripts, doc updates. Use a stronger model only for work that needs it, such as puzzle design or tricky graders.

- **Networking only through `Transport` (`src/net/`).** Importing `trystero` outside `src/net/` is a lint error. Game, UI and room code never import it.
- **Peers are untrusted.** Received data is `unknown`. Parse it with the zod schemas (`protocol.ts`, `teams.ts`, `run.ts`).
- **Create every channel synchronously right after `join`**, because Trystero does not buffer early messages.
- **Shared state must converge without a leader.** Use earliest-timestamp-per-key maps, highest-counter maps, or last-write-wins registers, as in `run.ts` and `notebook.ts`. Any other shape stops `mergeRun` converging.
- **React and Phaser talk only through the typed event bus** (`src/game/events.ts`). To add a message, add it to `GameEvents`.
- **Maps drive the engine.** Doors, puzzles, clues, spawns and areas are Tiled objects with custom properties; never hard-code coordinates. Tileset tiles are referenced by index: append new tiles, never reorder. Room maps are generated by `scripts/maps/<roomId>.mjs`: change a layout there and rerun it, not by editing `map.json` by hand (the script would overwrite it).
- **Rooms are data.** Adding a room is a folder in `content/rooms/<roomId>/`, with no engine changes. All in-room text comes from manifests. Every room has a handbook (manifest `reference`, map object `reference`) listing the functions and concepts its puzzles need, with links to the official docs; keep it in step with the puzzles. Answers are only ever stored as salted hashes. After any content change, run `hash-answer --write`, `walkthrough` and `validate-rooms`, and update the room's flow in `docs/flows/` if it has one (`room-flow` skill).
- **i18n:** every UI string exists in `src/i18n/locales/{en,de}.json` (a test checks that both have the same keys). Never hard-code user-facing strings.
- **Node-run modules** (`pythonCore.ts`, `sqlCore.ts`, `rooms/answers.ts`, `rooms/manifest.ts`, `rooms/solutions.ts`, `instructorCrypto.ts`, `vm/config.ts`, `vm/job.ts`, `vm/runner.ts`, `vm/nodeGuest.ts`) stay free of browser APIs and Vite-only imports, and import each other with explicit `.ts` extensions.
- **GitHub Pages:** `base` is `/DataScienceEscapeRooms/`. Load assets through Vite imports or `import.meta.env.BASE_URL`, never absolute `/` paths. Use hash routing only. `.github/workflows/deploy.yml` runs lint, tests and the build, then deploys on every push to `main` (Pages source must be "GitHub Actions").
- **Keyboard:** scenes register keys with `enableCapture = false` and ignore movement while an HTML field has focus (`isTypingInUi`). Keep it this way, or text inputs break.
- **Storage:** every `localStorage` key starts with `dser.`, and stored data is zod-validated on load.

## Where the details are

Read the relevant file before working in that area:

- [docs/architecture/networking.md](docs/architecture/networking.md): sessions, presence, teams, notebook, code share, run sync and merge rules, proximity, voice/video, multi-peer testing
- [docs/architecture/world.md](docs/architecture/world.md): scenes, the place flow (join → lobby → room, solo, rejoin), map conventions, avatars and looks, doors and team flow, chat and keyboard UI
- [docs/architecture/rooms.md](docs/architecture/rooms.md): the rooms' stories and topics, room folder and manifest format, check types, authoring loop, walkthroughs, Pyodide/sql.js runners, packages, room modules, charts, hints, debrief, puzzle design rules
- [docs/flows/](docs/flows/): per room, a flowchart of what knowledge moves between stations, clues and the final lock, with findings (written by the `room-flow` skill)
- [docs/architecture/persistence.md](docs/architecture/persistence.md): saved runs, scoreboard, instructor mode (keys, signing, announcements, resets, visits, go-to)
