# Data Science Escape Rooms

![Data Science Escape Rooms](docs/brand/banner.png)

A multiplayer escape room game for data science, in English and German. You walk around a 2D lobby with your class,
chat and talk to the people near you, form a team of 2–5 at a door, and solve data science puzzles together with real
Python, pandas, SQL, scikit-learn and a real Linux shell, all in the browser. A room takes a beginner team about 30
minutes.

Live: https://mhoffmann-wbs.github.io/DataScienceEscapeRooms/

There is no backend and no account. Players connect to each other directly (WebRTC), and the site is a static page on
GitHub Pages.

## The rooms

29 rooms behind seven doors:

| Door | Rooms |
|---|---|
| 🐍 Python | Quarantine (`python-lab`), Market Day (`pandas-market`), The Butterfly House (debugging), The Silent Archive (reading the Python docs), The Inherited Ledger (data quality), The Weather Station Archive (JSON, APIs, HTML, time zones) |
| 🗄️ SQL | The Blue Index (`sql-hotel`), The Last Show (`HAVING`, subqueries), Night Train (window functions, CTEs), Last Orders (product analytics: KPIs, funnels, cohorts, churn) |
| 📈 Time series | Station Nordlys, Festival Season (with a Prophet-style model) |
| 📊 Statistics | The Rigged Fair, The Midnight Edition (charts that lie), The Chocolate Experiment (A/B testing), The Miracle Spa (confounding, biases, multiple testing, difference-in-differences) |
| 🧠 Neural networks | The Night Post (dense network), The Varda Tablets (convolutional network) |
| 🤖 Machine learning | The Seed Bank (clustering), Pier 9 (classification), Going Once (regression), The Anonymous Letters (text data), Rush Hour (feature engineering, leakage), The Pass Road (ensembles), The Fraud Desk (model evaluation), The Loan Committee (interpretability and fairness) |
| ☁️ Cloud | Lights Out (Linux basics), The Last Keeper (users, permissions, processes, scripts), The Retraction (git: bisect, reflog, conflicts, revert) |

Each room has 5–6 puzzle stations, clues hidden around the map and a final lock. Every room has a handbook that lists
the functions and concepts its puzzles need, with links to the official documentation. Hints are given in steps, and a
debrief at the end explains what each puzzle was about.

## Features

- **Lobby**: avatars you can customise, text chat, proximity voice and video, a scoreboard.
- **Teams**: walk to a door, create or join a team (public or with a password). Each team gets its own copy of the
  room. A puzzle solved by anyone is solved for the whole team; each player has their own code sandbox.
- **Team tools**: a shared notebook and a shared code view.
- **Code in the browser**: Python with [Pyodide](https://pyodide.org/) (pandas, scikit-learn, scipy …), SQL with
  [sql.js](https://sql.js.org/), and a real Debian Linux in [v86](https://github.com/copy/v86) for the Cloud rooms.
  Each runtime loads only when a station needs it. Prophet and TensorFlow don't run in the browser, so the time
  series and neural network rooms use small stand-ins with the same API names, labelled as such.
- **Solo mode**, for playing a room alone.
- **Instructor mode**: signed announcements, run resets, live progress per team, calls for help, visiting a team's
  room as an observer.

Progress, nickname and look are stored in your browser, so a page refresh keeps your run. Answers are stored only as
salted hashes.

## Development

Node 24 (as in CI) is recommended.

```sh
npm install
npm run dev               # Vite dev server
npm run typecheck
npm run lint
npm test                  # Vitest
npm run validate-rooms    # room manifests, maps, data files and reference solutions
npm run build             # typecheck + production build into dist/
npm run preview           # serve dist/ locally
```

Some rooms need extra files that are not in git:

```sh
npm run fetch-packages    # Pyodide package wheels the rooms declare → vendor/pyodide/ (time series rooms and others)
npm run vm:build          # build the Linux guest with Docker → vendor/vm/ (about 10 min the first time)
npm run vm:state          # boot it once and save the state the browser restores
npm run vm:smoke          # check what the shell puzzles rely on
```

To playtest a puzzle without forming a team, open `#/room/<roomId>?puzzle=<id>` on the dev server.

Adding a room needs no engine changes: it is a folder in `content/rooms/<roomId>/` with a map, a manifest and its
data. `CLAUDE.md` describes the architecture and the rules; `docs/architecture/rooms.md` has the room format and the
puzzle design rules; `docs/PLAN.md` tracks what is built and what is next.

Built with Vite, TypeScript, React, Phaser 4, Tiled maps, Trystero (WebRTC), Pyodide, sql.js, v86, xterm.js,
CodeMirror and i18next.

## Deployment

Every push to `main` runs lint, tests and the build, then deploys to GitHub Pages (`.github/workflows/deploy.yml`).
