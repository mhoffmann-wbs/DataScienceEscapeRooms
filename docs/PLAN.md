# Build plan

A browser-based, gather.town-style escape room game for data science students. Players walk around a 2D lobby, chat and talk with people nearby, form teams at doors, and solve themed data science puzzles together. It runs as a static site on GitHub Pages with no backend and no third-party accounts.

Architecture details live in [CLAUDE.md](../CLAUDE.md). This file tracks *what* gets built and in which order. Finished steps are listed in one line each; each room's stations, values and solutions are in its walkthrough (`docs/walkthroughs/`) and flow page (`docs/flows/`), and the git history has the full step notes.

## Decisions

| Topic | Decision |
|---|---|
| Hosting | Static site on GitHub Pages (`/DataScienceEscapeRooms/`), deployed by GitHub Actions |
| Stack | Vite, TypeScript, React overlays, Phaser 4 world, Tiled maps |
| Networking | Peer-to-peer via Trystero over public, account-free relays, behind a swappable `Transport` interface |
| Communication | Text chat (lobby and per team room) and proximity voice/video |
| Identity | Nickname and avatar; no accounts |
| Scale | One shared lobby, designed for about 10–30 players at a time; teams of 2–5 |
| Teams | Walk to a door, create or join a team, public or password-protected; each team gets its own room instance |
| Puzzle state | Shared per team, so a puzzle solved by anyone is solved for everyone; each player has their own code sandbox |
| Code execution | Pyodide (Python) and sql.js (SQLite), in Web Workers, loaded lazily |
| Validation | Typed answers, Python check expressions and SQL results, all compared against salted hashes |
| Authoring | Each room is a folder with a Tiled map, a JSON manifest and datasets; adding one needs no engine changes |
| Language | German and English throughout |
| Play time | About 30 minutes per room: 5–6 puzzles plus a final lock |
| Prophet, TensorFlow | Neither runs in the browser, so rooms use small stand-ins with the real API names, labelled as such: [prophet-lite](prophet-lite.md), [tensorflow-lite](tensorflow-lite.md) |

## Steps

Each step ends with typecheck, lint, tests and build passing, and a git commit.

### Done ✅
1–5. **Engine:** scaffold, lobby, P2P presence and chat, teams with leaderless shared state, room engine (manifests, puzzle dialogs, Pyodide/sql.js workers, checks, hints, author shortcut).
6. **Starter rooms:** `python-lab`, `sql-hotel`; clues, reveals, debrief.
7. **Collaboration:** proximity voice/video, areas, team notebook, shared code view.
8. **Progress:** saved runs, scoreboard, signed instructor mode, help page, solo mode. 8b: doors as room types with scenario lists and difficulty badges (`content/lobby/doors.json`).
9. **Polish:** generated art, avatar customization, accessibility pass.
10. **Time series rooms:** `ts-nordlys`, `ts-festival`; per-room packages, charts, tolerance graders.
11. **Playtest fixes** (November 2026).
12–13. **Market Day and statistics rooms:** `pandas-market`, `stats-fair`, `stats-ab`; code locks, `show_hist`/`show_bars`.
14–15. **Room flows and handbooks** for every room.
16–17. **Python rooms:** `python-docs` (facts pinned to `docs.python.org/3.14/`), `python-debug`.
18–19. **SQL rooms:** `sql-train`, `sql-cinema`.
20. **Neural network rooms:** `nn-post`, `nn-tablets` on the TensorFlow-style model.
21. **Machine learning rooms** on real scikit-learn 1.8: `ml-seeds`, `ml-customs`, `ml-auction`, `ml-courier`, `ml-avalanche`. Rules for trained answers are in [architecture/rooms.md](architecture/rooms.md).
22. **Room restyle:** own layout and art per room, maps from ASCII scripts in `scripts/maps/`.
23. **Shortcut review** of every room, with redesigns in `sql-cinema`, `pandas-market`, `nn-tablets`, `ts-nordlys`, `stats-fair`, `python-docs` and sealed holdout sets in `nn-post`/`nn-tablets` (details in each room's flow page).
24. **Job-skill rooms** from the room ideas below, tiles 784–879: `pandas-ledger` ("The Inherited Ledger", 🐍, intermediate: data quality, final anti-join finds the uninsured painting), `sql-metrics` ("Last Orders", 🗄️, advanced: KPIs from written definitions, funnel, cohorts, median, CAC, churn; final checks six pitch-slide claims), `ml-fraud` ("The Fraud Desk", 🤖, advanced: baselines, ROC AUC vs. average precision, CV spread, grouped folds, calibration, a cost threshold; final scored on sealed unseen customers).
25. **More job-skill rooms and guessing guards:** `stats-spa` ("The Miracle Spa", 📊, advanced: confounding, survivorship and selection bias, regression to the mean, Bonferroni, difference-in-differences; final is the four-number fact box), `ml-letters` ("The Anonymous Letters", 🤖, intermediate: regex postmarks, tokenising and stop words, n-grams, TF-IDF and cosine similarity, `MultinomialNB` in a pipeline; final scored on sealed texts), tiles 880–943; tick-box answers (`choices`, used in `sql-metrics`' final) and a cooldown after wrong guesses.
26. **Interpretability and fairness room:** `ml-loans` ("The Loan Committee", 🤖, advanced: impurity vs. permutation importance, misleading coefficients of correlated and unscaled columns, a what-if for one rejected applicant, a postcode as proxy for being born abroad, approval rates vs. rates among those who repaid, the threshold trade-off; final is a model without the proxy, scored on sealed loans against the committee's rules), tiles 944–975.

27. **Charts that lie and messy sources:** `stats-press` ("The Midnight Edition", 📊, intermediate: a bar axis from 400 and the lie factor, a running total of sign-ups against members, two y axes against an index of 100, a log axis and doubling times, counts against rates; graders also check the run's charts for the honest one), with `ylim=`, `logy=` and `secondary_y=` for `show_plot`/`show_bars`, tiles 976–1007; `pandas-weather` ("The Weather Station Archive", 🐍, intermediate: a nested JSON register with `json_normalize`, logger hours in UTC to local days, a logbook in local time across the autumn clock change with `tz_localize(ambiguous="infer")`, a paged API with repeated records, saved web pages with BeautifulSoup and `read_html` in German number format; packages beautifulsoup4, lxml, tzdata), tiles 1008–1039.

### In progress
28. **Cloud door and a real Linux in the browser.** A ☁️ Cloud door in the lobby's right wall, below the time series door, for Linux and git rooms aimed at beginner cloud computing and cloud engineering students (and data science students, who need the same command line).
   - **Runtime** ✅ (engine commit): a real Debian 12 i386 guest in [v86](https://github.com/copy/v86), ported from `../LE-010_prep` (`scripts/vm/`, `src/vm/`) and slimmed: no kernel modules after the initramfs is built, no docs or translations, so its files are 99 MB instead of 198; it keeps bash, coreutils, grep, sed, gawk, find, less, man pages, nano, tar/gzip/zip, procps, sudo, tree and git. RAM is 96 MB (v86 loads the initrd at 64 MB, so 64 doesn't boot); the saved state is 12 MB either way, since freed pages are zeroed and what remains is mostly the kernel. Built with Docker into the gitignored `vendor/vm/` (`npm run vm:build`, `npm run vm:state`, `npm run vm:smoke`), served and copied to `dist/vm/` like Pyodide, cached in CI by its recipe. Loaded lazily when a shell station first opens: about 14 MB (state, wasm, v86). Players who never open one download nothing.
   - **One machine per player per room:** the first shell station that opens restores the state and runs the room's `machine.setup` script as root (users, files, processes, the login user and hostname from the manifest). Every shell station of that room then works on the same live machine, so moving between stations keeps what you did; **Reset machine** restores and re-runs the setup. The terminal survives closing the dialog (its output is replayed when it reopens); the machine is destroyed when the player leaves the room.
   - **Checks:** `workspace: "shell"` shows the terminal instead of an editor. A `shell` check runs a script from the room's `data/` as root on the player's live machine; its output is the canonical result that gets hashed (a check prints the state that matters, e.g. a folder's listing or a file's mode, or a grader's fixed word). `answer` checks work as before, with the terminal as scratch space. Reference solutions are bash typed as the login user after the setup (`{ answer, code }` for answers). `hash-answer`, `walkthrough` and the room tests run them in v86 under Node; without a built guest those tests are skipped locally and fail in CI.
   - **Room 1, `linux-basement` "Lights Out"** (beginner): a storm cuts the power at a small hosting company; the night interns are locked in the server basement, and only the door controller (`door-ctl`) still runs. Navigating (`pwd`, `cd`, relative and absolute paths, `ls -a`, hidden files), reading files (`cat`, `less`, `head`, `tail`), finding files (`find -name`, wildcards), searching (`grep`, `-i`, `-c`, `-r`), counting and ranking with pipes (`cut`, `sort`, `uniq -c`, `wc -l`), managing files (`mkdir`, `cp`, `mv`, `rm`, a shell check on the restored badge folder), and reading `--help` and a man page. Final: the door keypad, from digits the stations hand out.
   - **Room 2, `linux-lighthouse` "The Last Keeper"** (intermediate): an automated lighthouse whose lamp controller stopped after its keeper retired; a relief keeper arrives by boat before a storm. Users and groups (`id`, `/etc/passwd`, `/etc/group`), permissions (`ls -l`, `chmod` octal and symbolic, `chgrp`, `sudo`), a script with a shebang, `chmod +x`, variables, `if` and exit status, `PATH`, processes (`ps`, `pgrep`, `kill` and signals, a runaway foghorn process), redirection (`>`, `>>`, `2>`, `2>&1`) and logs in `/var/log`, symbolic links and a `tar` backup. Several shell checks on the machine's state; final: the lamp lights.
   - **Room 3, `git-retraction` "The Retraction"** (intermediate): a research group's published result can't be reproduced, and the journal wants an answer by morning. `git log`/`show`/`diff` between a tag and `main`, `git blame` for a changed threshold, `git bisect run` with the group's own analysis script (awk, as the guest has no Python) to find the commit that changed the result, a deleted branch recovered with `git reflog`, a data file restored from history, a merge conflict resolved, and a fix committed and tagged (the final's shell check reads the repository).
   - Engine, door and the three rooms land as separate commits; each room gets its tile block, map script, handbook, walkthrough and flow page.

### Open
- **Playtests:** every room from step 6 on still needs one, especially those changed in steps 22–23. Watch for: 30-minute fit (`python-docs` without docs knowledge, `ml-courier`'s big final, `ml-avalanche`'s four python stations); run speed on slow laptops (`sql-cinema`'s 380 KB database, `nn-tablets`' final at ~4 s of 10 s, `ml-avalanche`'s boosting ~1.5 s); early first hints for window functions (`sql-train`) and the fees station (`python-docs`); difficulty (`ml-seeds`' elbow maybe too easy, `ml-customs`' threshold of 40 maybe too tight, `ml-auction`'s final starter maybe too generous, `sql-train`'s clues next to stations, `nn-tablets`' seal kernel layout); clarity (`ml-courier`'s `'storm'` crash, `ml-avalanche`'s measurement board); walking distances (`stats-ab`'s agenda); step 24: 30-minute fit of `pandas-ledger`'s final (repeats the depot cleaning) and of `sql-metrics` for small teams, `sql-metrics`' built-in `median()` skipping the by-hand median and its six true/false claims being guessable, `ml-fraud`'s thin openers and heavy calls station (~2 s), its weak clues (complaints, board memo); step 25: `stats-spa`'s length (6 stations + final) and its guessable α clue, `ml-letters`' tally and typewriter feeding nothing into other stations and the postmark grader quoting a sealed envelope; `python-debug`'s "nectar → 6" isn't derived from output. Step 26: `ml-loans`' importance station (~1.5 s with its check), the final code's single digit from the vendor's chart, the sheet's `income_hurts` boolean being guessable, the founders' photograph and newspaper being context only, the 30-minute fit of the audit's four numbers, and whether teams find that dropping `income_declared` costs the final its accuracy. Step 27: `stats-press`' algae kink is visible on the log chart, so the logbook's dosing date is only loosely needed; its final only copies three reveal numbers; gym and flu feed only the laptop's PIN, so after the first wave only the laptop is open; whether graders that demand the honest chart (`__plots__`) feel fair or fussy. `pandas-weather`: 30-minute fit (the mast computer is heaviest and waits for the logbook), whether the A/B convention for the doubled hour is understood, `ambiguous="infer"` breaking if the logbook ever gets duplicate timestamps, the final's guessable last digit, German number formats for English speakers, load time of four extra wheels (lxml ~2 MB), frost days near trivial, the logbook starter's ready-made `format=`.
- **Networking:** optional TURN server setting. If the instructor panel again shows no running rooms, relay summaries through lobby peers as the scoreboard does. If mic noise persists: push-to-talk or a WASM noise filter.
- **Accessibility:** an audio cue or text description of the map for blind players.
- **Maintenance:** when Pyodide moves to a new Python, re-check `python-docs`' facts and move the pin (an optional `npm run check-doc-facts` could help).

## Room ideas

Rooms for job skills the current rooms don't cover yet, ordered roughly by how often a junior data scientist needs them. When one is scheduled, it moves into a step above (and is marked here).

1. **Data quality audit, "The Inherited Ledger"** (pandas, intermediate; 🐍 door) — *built in step 24 as `pandas-ledger`.* A museum merged three inventory systems and the insurance count is off by one painting. `info()` and dtypes, missing values and when to drop or fill them, duplicates that aren't exact (spaces, case), mixed date formats, numbers stored as text, impossible values, `merge(validate=…)` catching a join that multiplies rows.
2. **Product analytics, "Last Orders"** (SQL, intermediate/advanced; 🗄️ door) — *built in step 24 as `sql-metrics`.* A meal-kit startup has a week to convince investors it isn't dying. Defining a KPI exactly (what is an "active" user?), funnels, monthly cohort retention with CTEs, churn, mean vs. median order value, a metric that looks great until split by acquisition channel.
3. **Charts that lie, "Deadline at the Courier"** (Python, beginner/intermediate) — *built in step 27 as `stats-press` ("The Midnight Edition", 📊 door).* A newspaper goes to print at midnight with three misleading charts. Picking the right chart, truncated and dual axes, cumulative vs. per-period, log scales, Simpson's paradox in grouped bars, building the honest chart. Needs more chart helpers (or matplotlib PNGs from Pyodide).
4. **Causal pitfalls, "The Miracle Spa"** (pandas, scipy/statsmodels, advanced; 📊 door). — *built in step 25 as `stats-spa`.* A spa claims its water cures headaches. Confounding, selection and survivorship bias, regression to the mean, multiple testing and Bonferroni, a simple difference-in-differences.
5. **Text data, "The Anonymous Letters"** (regex, scikit-learn, intermediate; 🤖 door). — *built in step 25 as `ml-letters`.* Poison-pen letters in a village, five suspects. Regex extraction, cleaning and tokenizing, stop words, `CountVectorizer`/`TfidfVectorizer`, cosine similarity for authorship, a Naive Bayes text classifier.
6. **Messy sources, "The Weather Station Archive"** (json, pandas, BeautifulSoup, intermediate) — *built in step 27 as `pandas-weather` (🐍 door).* An expedition's API dumps, saved web pages and UTC logs. `json_normalize`, stitching paginated responses, HTML tables from local files, time zones and daylight saving, `resample`.
7. **Model evaluation, "The Fraud Desk"** (scikit-learn, advanced; 🤖 door) — *built in step 24 as `ml-fraud`.* A bank's fraud model scores 99 % accuracy and is useless. Class imbalance and a majority baseline, stratified k-fold, ROC vs. precision-recall, a threshold chosen by cost, calibration, `GroupKFold` against leakage across folds.
8. **Interpretability and fairness, "The Loan Committee"** (scikit-learn, advanced; 🤖 door) — *built in step 26 as `ml-loans`.* A credit model rejected a founding member who wants an explanation. Permutation importance, partial dependence, misleading coefficients under correlated features, a proxy feature for a protected attribute, error rates per group, the threshold trade-off. (No SHAP in Pyodide; uses `sklearn.inspection`.)
9. **Reproducible code, "The Clockmaker's Workshop"** (Python, intermediate). A notebook gives a different answer every run. Hidden state from out-of-order cells, seeds, cells turned into functions, small `assert` tests, mutable defaults, `Pipeline` so preprocessing can't be forgotten.
10. **Second unsupervised room** (scikit-learn, advanced; 🤖 door). PCA (explained variance, a 2D view of many columns), DBSCAN (clusters of any shape, noise points) and hierarchical clustering, next to the KMeans-only `ml-seeds`. Also a natural place for "when KMeans fails" (moons, unequal densities).

## Known limits

- **One shared lobby:** everyone using the site meets in the same lobby, a full P2P mesh. It is meant for about 10–30 people at once; several classes playing at the same time would make it heavy. If that happens, split the lobby again (e.g. a lobby name in the URL) rather than adding a server.

- **Strict networks:** without a TURN relay, voice and video may fail on some school or company networks. Text chat is unaffected.
- **No authority:** with no central server, the scoreboard and the progress the instructor sees can be faked. Instructor messages themselves are signed and can't be.
- **Download size:** Pyodide is about 12 MB, so it is loaded only when a Python puzzle opens. The time series rooms add about 29 MB of packages, loaded only in rooms that declare them and cached by the browser afterwards.

## Ideas not yet scheduled

Add new ideas here before they move into a step.

- **Visual state changes:** a solved object swaps its tile (the freezer opens, the vent fan spins), set via a Tiled property such as `solvedTile`. Best done with the art pass in step 9.
- **Split clues:** some clues show different halves to different players, so the team has to talk. Fits proximity voice.
- **Overlays hide the map:** on smaller windows the chat panel covers the map's lower-left corner, and the camera can't scroll there because the map fits the screen. Either let the camera scroll past the left edge (like `UI_INSET_*`), or make the chat collapsible. Until then, keep important objects out of the lower-left of room maps.
- **Speaking indicator:** highlight the tile (and the avatar on the map) of whoever is talking, using an AudioContext analyser on each remote stream.
- **Italic text in manifests:** RichText only knows `**bold**` and `` `code` ``; a single `*star*` shows literally. Either support it or add a manifest test that rejects it.
- **Clue shortcut for authors:** `#/room/<id>?clue=<id>` to check clue texts without walking.
- **Scoreboard export:** let the instructor export and import the scoreboard as JSON from the panel, as a backup that doesn't depend on returning browsers.
- **Ambient animation in rooms:** a few tiles that animate (flickering alarm beacons, swaying lanterns and string lights, rippling water in the fountain, the lily pond and the harbour, the turning carousel), e.g. tile animations listed next to the tiles in `generate-art.mjs` and played by `WorldScene` on the `decor`, `walls` and `above` layers.
- **Darkness in the night rooms:** a dark overlay for rooms set at night (Pier 9, the Night Train, the Rigged Fair, the Night Post) that lifts in a soft circle around each player and around light sources such as lamps and beacons, e.g. a render texture over the map with erased light circles; switched on by a map or manifest property.
- **Paired t-test station:** a follow-up tasting where the same tasters rate both recipes (`ttest_rel`), next to the independent design of `stats-ab`.
- **Handbook from the HUD:** once a team has found the handbook, a 📖 button in the room HUD could reopen it from anywhere, so nobody has to walk back to the lectern mid-puzzle.
- **Go to from the map:** the instructor's "Go to" menu also on avatar name labels and in the instructor panel's member list.
- **Run limit per room:** a manifest `runTimeout` (e.g. 20 s) for rooms that train networks, so slow laptops don't hit the 10 s limit in `nn-tablets`; the worker already restarts after a timeout, so only the limit would change.
- **Feature maps station:** `model.layers[0](x)` on a sign and on the same sign shifted shows that a convolution's maps move with the sign (equivariance) while global pooling's numbers stay put (invariance). Would fit a third neural network room, or a harder variant of `nn-tablets`' laptop.
- **Data augmentation:** `RandomTranslation` / `RandomFlip` layers in the TensorFlow-style model, for a room where a dense net learns to cope with shifted images only from augmented training data.
- **XGBoost:** Pyodide ships `xgboost` 2.1.4, but a first fit crashed in Node; if it works in the browser worker, the ensembles room (`ml-avalanche`) could add it next to scikit-learn's boosting, since many courses teach it.
