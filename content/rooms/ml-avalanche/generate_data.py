# Generates the data file of The Pass Road. Not bundled with the site.
# Pyodide's scikit-learn (1.8) fits a little differently from newer versions, so the reveals quote Pyodide's numbers
# (308 disputed days, 95 apprentices), not the ones printed here by a newer scikit-learn.
# The graders recompute every score in Pyodide from the team's own fitted objects when they check; the values
# printed here (the reveals' numbers, the lock codes and the morning's bulletin) are checked against the reference
# solutions by the room tests, which run the same Pyodide build as the game.
# Needs numpy, pandas and scikit-learn. Run from this folder:  python3 generate_data.py
import base64
import warnings
import zlib

import numpy as np
import pandas as pd
from sklearn.ensemble import BaggingClassifier, GradientBoostingClassifier, RandomForestClassifier, VotingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, log_loss, recall_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier
from sklearn.utils import resample

warnings.filterwarnings("ignore")
rng = np.random.default_rng(0)

# The measurement board (clue) numbers the measurements in this order, from 1.
MEASUREMENTS = ["temp_change", "snowpack", "wind", "humidity", "slope_deg", "new_snow", "aspect", "sun_hours"]
# The office's test rule (clue): a quarter of the days held back, stratified, the bulletin's hour as the seed.
TEST_SIZE, SPLIT_SEED = 0.25, 6
# The forecasters' logbooks (clue): the first winter of each, their bootstrap seed.
WINTERS = [1987, 1994, 2003, 2011, 2019]
# The council's minutes (clue): the three members.
NEIGHBOURS, DEPTH = 25, 5
# The apprenticeship board (clue): every apprentice's rules go five questions deep, and the exam is set like any test.
APPRENTICE_DEPTH = 5
# The bulletin standard (clue): catch at least 85 of 100 avalanches, and be right on at least 80 of 100 slopes.
MIN_RECALL, MIN_ACCURACY = 0.85, 0.80
N_DAYS, N_SEALED = 3000, 1500


def observe(n):
    """n slope-days of measurements and whether the slope released that day."""
    d = pd.DataFrame({
        "new_snow": np.round(rng.gamma(1.3, 14, n)).astype(int),
        "wind": np.round(rng.gamma(3, 9, n)).astype(int),
        "temp_change": np.round(rng.normal(0, 3, n), 1),
        "snowpack": np.round(rng.normal(140, 45, n)).clip(20).astype(int),
        "slope_deg": rng.integers(22, 50, n),
        "aspect": rng.integers(0, 360, n),
        "sun_hours": np.round(rng.uniform(0, 9, n), 1),
        "humidity": rng.integers(40, 100, n),
    })[MEASUREMENTS]
    d["avalanche"] = (rng.random(n) < danger(d)).astype(int)
    return d


def danger(d):
    """The true release probability: new snow and wind (and the two together), warming, the 30-45 degree band, shady slopes."""
    steep = ((d.slope_deg >= 30) & (d.slope_deg <= 45)).astype(float)
    north = (np.cos(np.radians(d.aspect)) > 0.3).astype(float)
    z = 2.0 * (-6 + 0.055 * d.new_snow + 0.035 * d.wind + 0.0012 * d.new_snow * d.wind + 0.35 * d.temp_change.clip(0)
               + 2.2 * steep + 0.9 * north - 0.004 * (d.snowpack - 140))
    return 1 / (1 + np.exp(-z))


def winter_dates(n):
    """Random days of the 15 winters 2011/12 to 2025/26, December to April."""
    year = rng.integers(2011, 2026, n)
    start = pd.to_datetime([f"{y}-12-01" for y in year])
    return (start + pd.to_timedelta(rng.integers(0, 151, n), "D")).strftime("%Y-%m-%d")


# --- The records: 15 winters of slope-days ------------------------------------------------------------
days = observe(N_DAYS)
sealed = observe(N_SEALED)
days.insert(0, "date", winter_dates(N_DAYS))
days = days.sort_values("date", kind="stable").reset_index(drop=True)
days.index = pd.RangeIndex(1, N_DAYS + 1, name="record")
X, y = days[MEASUREMENTS], days["avalanche"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=TEST_SIZE, stratify=y, random_state=SPLIT_SEED)
X_fit, X_exam, y_fit, y_exam = train_test_split(X_train, y_train, test_size=TEST_SIZE, stratify=y_train, random_state=SPLIT_SEED)
pct = lambda v: int(round(100 * v))

# 1. One forecaster: five unpruned trees on five bootstrap samples.
trees = [DecisionTreeClassifier(random_state=0).fit(*resample(X_train, y_train, random_state=w)) for w in WINTERS]
P = np.array([t.predict(X_test) for t in trees])
disagree = int((P.min(0) != P.max(0)).sum())
alone = [accuracy_score(y_test, p) for p in P]

# 2. The committee: a majority vote of the five by hand, then 100 bagged trees.
vote_acc = accuracy_score(y_test, np.round(P.mean(0)))
bag_accs = [BaggingClassifier(n_estimators=100, random_state=s).fit(X_train, y_train).score(X_test, y_test) for s in range(21)]
bagged_acc = bag_accs[0]
assert max(alone) < vote_acc - 0.02 and vote_acc < bagged_acc - 0.005, (alone, vote_acc, bagged_acc)
BAG_CODE = pct(bagged_acc)

# 3. The forest: a forest of clones vs a real one, OOB and the two most important measurements.
clones = RandomForestClassifier(max_features=None, bootstrap=False, random_state=0).fit(X_train, y_train)
clones_acc = clones.score(X_test, y_test)
single = DecisionTreeClassifier(random_state=0).fit(X_train, y_train).score(X_test, y_test)
assert abs(clones_acc - single) < 0.01, (clones_acc, single)
tops = set()
for s in range(21):
    f = RandomForestClassifier(oob_score=True, random_state=s).fit(X_train, y_train)
    imp = pd.Series(f.feature_importances_, MEASUREMENTS).sort_values(ascending=False)
    assert imp.iloc[1] - imp.iloc[2] > 0.02, imp
    tops.add(tuple(sorted(imp.index[:2])))
    if s == 0:
        forest, oob = f, f.oob_score_
assert len(tops) == 1, tops
TOP_TWO = sorted(MEASUREMENTS.index(c) + 1 for c in next(iter(tops)))
assert forest.score(X_test, y_test) > single + 0.04 and oob > single + 0.03

# 4. The apprentices: boosting, the best number of trees on the exam by log loss, at 0.1 and at 1.0.
def staged_best(lr, n=400):
    g = GradientBoostingClassifier(learning_rate=lr, n_estimators=n, max_depth=APPRENTICE_DEPTH, random_state=0).fit(X_fit, y_fit)
    ll = np.array([log_loss(y_exam, p) for p in g.staged_predict_proba(X_exam)])
    return int(ll.argmin()) + 1, ll


best_n, ll_slow = staged_best(0.1)
fast_n, ll_fast = staged_best(1.0)
assert 60 < best_n < 200 and fast_n < 30, (best_n, fast_n)
assert ll_slow[-1] - ll_slow.min() > 0.05 and ll_fast[-1] - ll_fast.min() > 0.2, (ll_slow[-1], ll_fast[-1])

# 5. The council: logistic regression and KNN (both scaled) and a shallow tree, hard and soft.
members = [("logreg", make_pipeline(StandardScaler(), LogisticRegression())),
           ("knn", make_pipeline(StandardScaler(), KNeighborsClassifier(NEIGHBOURS))),
           ("tree", DecisionTreeClassifier(max_depth=DEPTH, random_state=0))]
member_accs = [m.fit(X_train, y_train).score(X_test, y_test) for _, m in members]
hard = VotingClassifier(members, voting="hard").fit(X_train, y_train)
soft = VotingClassifier(members, voting="soft").fit(X_train, y_train)
hard_acc, soft_acc = hard.score(X_test, y_test), soft.score(X_test, y_test)
soft_recall = recall_score(y_test, soft.predict(X_test))
assert soft_acc > max(member_accs + [hard_acc]) + 0.005, (member_accs, hard_acc, soft_acc)
assert soft_recall < MIN_RECALL - 0.2, soft_recall
RECALL_CODE = pct(soft_recall)

# --- The final: the morning's bulletin ----------------------------------------------------------------------
X_sealed, y_sealed = sealed[MEASUREMENTS], sealed["avalanche"]


def passes(p, t):
    return recall_score(y_sealed, p >= t) >= MIN_RECALL and accuracy_score(y_sealed, p >= t) >= MIN_ACCURACY


def window(model):
    """The thresholds at which a model meets the standard on the sealed days."""
    p = model.predict_proba(X_sealed)[:, 1]
    return [t for t in np.round(np.arange(0.05, 0.6, 0.01), 2) if passes(p, t)]


good = {
    "soft council": soft,
    "forest": forest,
    "bagged trees": BaggingClassifier(n_estimators=100, random_state=0).fit(X_train, y_train),
    f"boosting, {best_n} trees": GradientBoostingClassifier(n_estimators=best_n, random_state=0).fit(X_train, y_train),
    "boosting, all days": GradientBoostingClassifier(n_estimators=best_n, random_state=0).fit(X, y),
    "apprentices": GradientBoostingClassifier(n_estimators=best_n, max_depth=APPRENTICE_DEPTH, random_state=0).fit(X_train, y_train),
    "apprentices, all days": GradientBoostingClassifier(n_estimators=best_n, max_depth=APPRENTICE_DEPTH, random_state=0).fit(X, y),
    "forest, all days": RandomForestClassifier(random_state=0).fit(X, y),
}
windows = {name: window(m) for name, m in good.items()}
for name, w in windows.items():
    assert len(w) >= 4 and 0.5 not in w, (name, w)
# A single tree, however it's cut, doesn't meet the standard; neither does any model at 0.5.
for depth in [3, 4, 5, 6, 8, None]:
    assert not window(DecisionTreeClassifier(max_depth=depth, random_state=0).fit(X_train, y_train)), depth

# Today: the five slopes above the pass road. Two clearly dangerous, two clearly safe, one that only a
# threshold below 0.5 closes; every passing model at every passing threshold gives the same bulletin.
SLOPES = [2, 5, 7, 9, 12]
candidates = observe(4000)
cand = candidates[MEASUREMENTS]
probs = {name: m.predict_proba(cand)[:, 1] for name, m in good.items()}
lo = np.min([probs[n] - max(windows[n]) for n in good], axis=0)    # > 0: closed by every passing threshold
hi = np.max([probs[n] - min(windows[n]) for n in good], axis=0)    # < 0: open at every passing threshold
mid = np.max([probs[n] for n in good], axis=0)
picks = {
    "danger": np.flatnonzero(lo > 0.35)[:2],
    "borderline": np.flatnonzero((lo > 0.04) & (mid < 0.42))[:1],
    "safe": np.flatnonzero((hi < -0.02) & (mid < 0.06))[:2],
}
assert all(len(v) for v in picks.values()), {k: len(v) for k, v in picks.items()}
order = [picks["safe"][0], picks["danger"][0], picks["borderline"][0], picks["safe"][1], picks["danger"][1]]
today = candidates.iloc[order][MEASUREMENTS].copy()
today.insert(0, "date", "2027-01-17")
today.index = pd.Index(SLOPES, name="slope")
CLOSED = [s for s, i in zip(SLOPES, order) if lo[i] > 0]
assert len(CLOSED) == 3
borderline = SLOPES[order.index(picks["borderline"][0])]
for name, m in good.items():
    assert m.predict_proba(today[MEASUREMENTS])[:, 1][SLOPES.index(borderline)] < 0.5, name


# --- Writing the data file -------------------------------------------------------------------------------
def packed(df):
    s = base64.b64encode(zlib.compress(df.to_csv(lineterminator="\n").encode(), 9)).decode()
    return "(\n" + "\n".join(f'    "{s[i:i + 100]}"' for i in range(0, len(s), 100)) + "\n)"


def csv(df):
    return df.to_csv(lineterminator="\n").strip()


sealed_frame = sealed.set_axis(pd.RangeIndex(1, N_SEALED + 1, name="record"))
with open("data/records.py", "w") as f:
    f.write(f'''# The avalanche office's records: 15 winters of slope-days, and the five slopes above the pass road this morning.
# Loaded before your code runs.
import base64 as _base64
import io as _io
import zlib as _zlib

import numpy as np
import pandas as pd


def _unpack(data):
    return pd.read_csv(_io.StringIO(_zlib.decompress(_base64.b64decode(data)).decode()), index_col=0)


days = _unpack({packed(days)})

today = pd.read_csv(_io.StringIO("""{csv(today)}
"""), index_col="slope")

_MEASUREMENTS = {MEASUREMENTS!r}
_TEST_SIZE, _SPLIT_SEED = {TEST_SIZE!r}, {SPLIT_SEED!r}
_NEIGHBOURS, _DEPTH = {NEIGHBOURS!r}, {DEPTH!r}
_APPRENTICE_DEPTH = {APPRENTICE_DEPTH!r}
_MIN_RECALL, _MIN_ACCURACY = {MIN_RECALL!r}, {MIN_ACCURACY!r}
_CLOSED = {CLOSED!r}


def _problems_or(problems, ok):
    for p in problems:
        print(p)
    return ok if not problems else "rejected"


def _number(v):
    try:
        v = float(v)
    except (TypeError, ValueError):
        return None
    return None if v != v else v


def _office_split():
    from sklearn.model_selection import train_test_split
    return train_test_split(days[_MEASUREMENTS], days["avalanche"], test_size=_TEST_SIZE, stratify=days["avalanche"], random_state=_SPLIT_SEED)


def _exam_split():
    from sklearn.model_selection import train_test_split
    X_train, _, y_train, _ = _office_split()
    return train_test_split(X_train, y_train, test_size=_TEST_SIZE, stratify=y_train, random_state=_SPLIT_SEED)


def _fitted(model, cls):
    return type(model).__name__ == cls and hasattr(model, "n_features_in_")


def _last(model):
    """The final step of a pipeline, or the model itself."""
    return model.steps[-1][1] if hasattr(model, "steps") else model


def _predict(model, X):
    """A fitted model's predictions on the measurements, whether it was fitted on a table or an array."""
    names = getattr(model, "feature_names_in_", None)
    return np.ravel(model.predict(X if names is not None else X.to_numpy()))


def _proba(model, X):
    names = getattr(model, "feature_names_in_", None)
    return model.predict_proba(X if names is not None else X.to_numpy())[:, 1]


def _five_trees(trees):
    """Problems with the five forecasters' trees, and their predictions on the office's test days."""
    X_train, X_test, _, _ = _office_split()
    try:
        trees = list(trees)
    except TypeError:
        return ["trees must be a list of five fitted trees. / trees muss eine Liste aus fünf trainierten Bäumen sein."], None
    if len(trees) != 5 or not all(_fitted(t, "DecisionTreeClassifier") for t in trees):
        return ["trees must be a list of five fitted DecisionTreeClassifiers, one per forecaster. / trees muss eine Liste aus fünf trainierten DecisionTreeClassifiern sein, einer pro Prognostiker."], None
    if any(t.get_params()["max_depth"] is not None or t.get_params()["min_samples_leaf"] != 1 for t in trees):
        return ["The forecasters' trees are pruned. Each forecaster remembers every winter they saw, down to the last day. / Die Bäume der Prognostiker sind beschnitten. Jeder Prognostiker erinnert sich an jeden Winter, den er erlebt hat, bis zum letzten Tag."], None
    if any(t.tree_.n_node_samples[0] != len(X_train) for t in trees):
        return ["Each forecaster's tree must be fitted on as many days as the office's training part, drawn from it. / Der Baum jedes Prognostikers muss auf so vielen Tagen trainiert sein wie der Trainingsteil der Stelle, daraus gezogen."], None
    P = np.array([_predict(t, X_test) for t in trees])
    if any((P[i] == P[j]).all() for i in range(5) for j in range(i)):
        return ["Two of your forecasters are the same tree. Each one learned from the winters they happened to see. / Zwei eurer Prognostiker sind derselbe Baum. Jeder hat aus den Wintern gelernt, die er zufällig erlebt hat."], None
    return [], P


def _forecasters_check(trees, disagree):
    \'\'\'One forecaster: five unpruned trees on five bootstrap samples, and the test days on which they don't all agree.\'\'\'
    problems, P = _five_trees(trees)
    if problems:
        return _problems_or(problems, "")
    n = _number(disagree)
    own = int((P.min(0) != P.max(0)).sum())
    if n is None:
        problems.append("disagree must be a number of days. / disagree muss eine Anzahl Tage sein.")
    elif n != own:
        problems.append("disagree isn't the number of the office's test days on which your five trees don't all say the same. / disagree ist nicht die Zahl der Testtage der Stelle, an denen eure fünf Bäume nicht alle dasselbe sagen.")
    return _problems_or(problems, "five")


def _committee_check(trees, vote_acc, bagged, bagged_acc):
    \'\'\'The committee: the five forecasters' majority vote by hand, and a hundred bagged trees.\'\'\'
    problems, P = _five_trees(trees)
    if problems:
        return _problems_or(problems, "")
    _, X_test, _, y_test = _office_split()
    y = y_test.to_numpy()
    got = _number(vote_acc)
    ref = float((np.round(P.mean(0)) == y).mean())
    if got is None:
        problems.append("vote_acc must be a number. / vote_acc muss eine Zahl sein.")
    elif abs(got - ref) > 0.001:
        if abs(got - 100 * ref) < 0.1:
            problems.append("vote_acc is in percent; store it as a share between 0 and 1. / vote_acc ist in Prozent; speichert es als Anteil zwischen 0 und 1.")
        else:
            problems.append("vote_acc isn't the test accuracy of your five trees' majority vote. / vote_acc ist nicht die Test-Accuracy der Mehrheitsentscheidung eurer fünf Bäume.")
    if not _fitted(bagged, "BaggingClassifier"):
        problems.append("bagged must be a fitted BaggingClassifier. / bagged muss ein trainierter BaggingClassifier sein.")
    elif len(bagged.estimators_) < 100:
        problems.append("bagged has fewer than a hundred trees. / bagged hat weniger als hundert Bäume.")
    elif bagged.max_samples not in (None, 1.0) or not bagged.bootstrap:
        problems.append("Each of bagged's trees should see as many days as a forecaster, drawn with replacement. / Jeder Baum von bagged soll so viele Tage sehen wie ein Prognostiker, mit Zurücklegen gezogen.")
    else:
        own = float((_predict(bagged, X_test) == y).mean())
        b = _number(bagged_acc)
        if b is None or abs(b - own) > 0.001:
            problems.append("bagged_acc isn't bagged's accuracy on the office's test days. / bagged_acc ist nicht die Accuracy von bagged auf den Testtagen der Stelle.")
    return _problems_or(problems, "convened")


def _forest_check(clones, clones_acc, forest, oob, top_two):
    \'\'\'The forest: the office's forest of clones and its accuracy; a real forest, its out-of-bag score and its two most important measurements.\'\'\'
    _, X_test, _, y_test = _office_split()
    problems = []
    if not _fitted(clones, "RandomForestClassifier") or clones.get_params()["max_features"] is not None or clones.get_params()["bootstrap"]:
        problems.append("clones must be the office's forest as the starter fits it. / clones muss der Wald der Stelle sein, so wie der Startcode ihn trainiert.")
    else:
        v = _number(clones_acc)
        if v is None or abs(v - float((_predict(clones, X_test) == y_test.to_numpy()).mean())) > 0.001:
            problems.append("clones_acc isn't the accuracy of the office's forest on its test days. / clones_acc ist nicht die Accuracy des Walds der Stelle auf ihren Testtagen.")
    if not _fitted(forest, "RandomForestClassifier"):
        return _problems_or(problems + ["forest must be a fitted RandomForestClassifier. / forest muss ein trainierter RandomForestClassifier sein."], "")
    p = forest.get_params()
    if not p["bootstrap"] or p["max_features"] is None or p["max_features"] == forest.n_features_in_ or p["max_features"] == 1.0:
        problems.append("forest is still a jury of clones: its trees see the same days and the same measurements at every split. / forest ist immer noch eine Jury aus Klonen: Seine Bäume sehen dieselben Tage und an jeder Verzweigung dieselben Messungen.")
        return _problems_or(problems, "")
    if not hasattr(forest, "oob_score_"):
        problems.append("forest hasn't kept an out-of-bag score. / forest hat keinen Out-of-Bag-Score behalten.")
    elif _number(oob) is None or abs(_number(oob) - forest.oob_score_) > 1e-6:
        problems.append("oob isn't forest's out-of-bag score. / oob ist nicht der Out-of-Bag-Score von forest.")
    names = list(getattr(forest, "feature_names_in_", _MEASUREMENTS))
    order = np.argsort(forest.feature_importances_)[::-1]
    own = sorted(_MEASUREMENTS.index(str(names[i])) + 1 for i in order[:2])
    try:
        got = sorted(int(v) for v in top_two)
    except (TypeError, ValueError):
        got = None
    if got != own:
        if got is not None and got == sorted(v - 1 for v in own):
            problems.append("top_two counts from 0; the office numbers its measurements from 1. / top_two zählt ab 0; die Stelle nummeriert ihre Messungen ab 1.")
        else:
            problems.append("top_two isn't the numbers of the two measurements your forest relies on most. / top_two sind nicht die Nummern der zwei Messungen, auf die sich euer Wald am meisten verlässt.")
    return _problems_or(problems, "rooted")


def _apprentices_check(booster, best_n, fast, fast_n):
    \'\'\'The apprentices: boosting at learning rates 0.1 and 1.0, and the number of trees with the lowest log loss on the exam.\'\'\'
    from sklearn.metrics import log_loss
    X_fit, X_exam, y_fit, y_exam = _exam_split()
    problems = []
    for name, model, rate, n in [("booster", booster, 0.1, best_n), ("fast", fast, 1.0, fast_n)]:
        if not _fitted(model, "GradientBoostingClassifier"):
            problems.append(f"{{name}} must be a fitted GradientBoostingClassifier. / {{name}} muss ein trainierter GradientBoostingClassifier sein.")
            continue
        if abs(model.learning_rate - rate) > 1e-9:
            problems.append(f"{{name}} should learn at a rate of {{rate}}. / {{name}} soll mit einer Rate von {{rate}} lernen.")
            continue
        if model.get_params()["max_depth"] != _APPRENTICE_DEPTH:
            problems.append(f"{{name}}'s trees aren't as deep as an apprentice's rules go. / Die Bäume von {{name}} sind nicht so tief, wie die Regeln eines Lehrlings gehen.")
            continue
        if model.estimators_[0, 0].tree_.n_node_samples[0] != len(X_fit):
            problems.append(f"{{name}} must be fitted on the training part of the apprentices' exam split. / {{name}} muss auf dem Trainingsteil der Prüfungsaufteilung der Lehrlinge trainiert sein.")
            continue
        names = getattr(model, "feature_names_in_", None)
        ll = np.array([log_loss(y_exam, p) for p in model.staged_predict_proba(X_exam if names is not None else X_exam.to_numpy())])
        own = int(ll.argmin()) + 1
        got = _number(n)
        if own > model.n_estimators_ - 20:
            problems.append(f"{{name}} is still getting better at its last trees; train more apprentices to see where it turns. / {{name}} wird bei seinen letzten Bäumen noch besser; bildet mehr Lehrlinge aus, um zu sehen, wo es kippt.")
        elif got is None or got != own:
            problems.append(f"The number for {{name}} isn't the number of trees with the lowest log loss on the exam. / Die Zahl zu {{name}} ist nicht die Zahl der Bäume mit dem niedrigsten Log-Loss in der Prüfung.")
    return _problems_or(problems, "trained")


def _council_member(model, cls, scaled):
    last = _last(model)
    if type(last).__name__ != cls:
        return False
    has_scaler = hasattr(model, "steps") and any(type(s).__name__ == "StandardScaler" for _, s in model.steps[:-1])
    return has_scaler == scaled


def _council_check(council, hard_acc, soft_acc, soft_recall):
    \'\'\'The council: the minutes' three members, voting hard and soft.\'\'\'
    from sklearn.base import clone
    from sklearn.ensemble import VotingClassifier
    from sklearn.metrics import recall_score
    X_train, X_test, y_train, y_test = _office_split()
    if not _fitted(council, "VotingClassifier"):
        return _problems_or(["council must be a fitted VotingClassifier. / council muss ein trainierter VotingClassifier sein."], "")
    problems = []
    members = [m for _, m in council.estimators]
    kinds = sorted(type(_last(m)).__name__ for m in members)
    if kinds != ["DecisionTreeClassifier", "KNeighborsClassifier", "LogisticRegression"]:
        problems.append("council doesn't have the commission's three members. / council hat nicht die drei Mitglieder der Kommission.")
    else:
        for m in members:
            last = _last(m)
            kind = type(last).__name__
            if kind == "DecisionTreeClassifier" and (last.get_params()["max_depth"] != _DEPTH or not _council_member(m, kind, False)):
                problems.append("council's tree isn't the commission's tree. / Der Baum von council ist nicht der Baum der Kommission.")
            if kind == "KNeighborsClassifier" and (last.get_params()["n_neighbors"] != _NEIGHBOURS or not _council_member(m, kind, True)):
                problems.append("council's nearest-neighbours member isn't the commission's. / Das Nächste-Nachbarn-Mitglied von council ist nicht das der Kommission.")
            if kind == "LogisticRegression" and not _council_member(m, kind, True):
                problems.append("council's logistic regression isn't the commission's. / Die logistische Regression von council ist nicht die der Kommission.")
    if problems:
        return _problems_or(problems, "")
    if council.voting != "soft":
        return _problems_or(["council votes hard. Let it vote soft. / council stimmt hart ab. Lasst es weich abstimmen."], "")
    hard = VotingClassifier([(n, clone(m)) for n, m in council.estimators], voting="hard").fit(X_train, y_train)
    pred = _predict(council, X_test)
    for name, got, ref in [("hard_acc", hard_acc, float((_predict(hard, X_test) == y_test.to_numpy()).mean())),
                           ("soft_acc", soft_acc, float((pred == y_test.to_numpy()).mean())),
                           ("soft_recall", soft_recall, float(recall_score(y_test, pred)))]:
        v = _number(got)
        if v is None or abs(v - ref) > 0.001:
            problems.append(f"{{name}} doesn't match the council fitted on the office's training part and scored on its test days. / {{name}} passt nicht zum Rat, trainiert auf dem Trainingsteil der Stelle und bewertet auf ihren Testtagen.")
    return _problems_or(problems, "agreed")


def _sealed_days(x, y):
    """The graders' own slope-days, kept inside a closure: a model is scored on days it has never seen."""
    def score(model, threshold):
        """Recall and accuracy on the sealed days, closing every slope whose probability reaches the threshold."""
        closed = _proba(model, x) >= threshold
        return float(closed[y == 1].mean()), float((closed == (y == 1)).mean())
    return score


_sealed = _unpack({packed(sealed_frame)})
_score = _sealed_days(_sealed[_MEASUREMENTS], _sealed["avalanche"].to_numpy())
del _sealed_days, _sealed

_ENSEMBLES = {{"RandomForestClassifier", "ExtraTreesClassifier", "BaggingClassifier", "GradientBoostingClassifier",
               "HistGradientBoostingClassifier", "AdaBoostClassifier", "VotingClassifier", "StackingClassifier"}}


def _bulletin_check(model, threshold, closed):
    \'\'\'The bulletin: an ensemble that meets the standard on sealed days at the team's threshold, and the slopes it closes this morning.\'\'\'
    if not hasattr(model, "predict_proba") or not hasattr(_last(model), "n_features_in_"):
        return _problems_or(["model must be a fitted classifier that gives probabilities. / model muss ein trainierter Klassifikator sein, der Wahrscheinlichkeiten liefert."], "")
    if type(_last(model)).__name__ not in _ENSEMBLES:
        return _problems_or(["model is a single forecaster. The office sends a jury's bulletin. / model ist ein einzelner Prognostiker. Die Stelle verschickt das Bulletin einer Jury."], "")
    t = _number(threshold)
    if t is None or not 0 < t < 1:
        return _problems_or(["threshold must be a probability between 0 and 1. / threshold muss eine Wahrscheinlichkeit zwischen 0 und 1 sein."], "")
    try:
        recall, accuracy = _score(model, t)
        own = [int(s) for s, p in zip(today.index, _proba(model, today[_MEASUREMENTS])) if p >= t]
    except Exception as e:
        return _problems_or([f"model must take the eight measurements: {{str(e)[:200]}} / model muss die acht Messungen nehmen: {{str(e)[:200]}}"], "")
    problems = []
    if recall < _MIN_RECALL:
        problems.append(f"On slope-days it has never seen, your bulletin would have missed {{100 * (1 - recall):.0f}} of every 100 avalanches. / An Hangtagen, die es nie gesehen hat, hätte euer Bulletin {{100 * (1 - recall):.0f}} von 100 Lawinen verpasst.")
    if accuracy < _MIN_ACCURACY:
        problems.append(f"On slope-days it has never seen, your bulletin is right on only {{100 * accuracy:.0f}} of every 100 slopes. / An Hangtagen, die es nie gesehen hat, liegt euer Bulletin nur bei {{100 * accuracy:.0f}} von 100 Hängen richtig.")
    if problems:
        return _problems_or(problems, "")
    try:
        got = sorted(int(s) for s in closed)
    except (TypeError, ValueError):
        got = None
    if got != own:
        problems.append("closed isn't the list of today's slopes your model closes at your threshold. / closed ist nicht die Liste der Hänge von heute, die euer Modell bei eurer Schwelle sperrt.")
    elif own != _CLOSED:
        problems.append("Your model meets the standard, but its bulletin for today disagrees with every forecaster the office trusts. Check your model on the office's test days. / Euer Modell erfüllt den Standard, aber sein Bulletin für heute widerspricht jedem Prognostiker, dem die Stelle vertraut. Prüft euer Modell auf den Testtagen der Stelle.")
    return _problems_or(problems, "issued")
''')

print("avalanche rate", round(y.mean(), 3), "train", len(X_train), "test", len(X_test))
print("1 forecasters: disagree", disagree, "of", len(y_test), "alone", np.round(alone, 3))
print("2 committee: vote", round(vote_acc, 4), "bagged", round(bagged_acc, 4), "seeds", sorted({round(a, 3) for a in bag_accs}))
print("3 forest: clones", round(clones_acc, 4), "single", round(single, 4), "forest", round(forest.score(X_test, y_test), 4), "oob", round(oob, 4), "top two", TOP_TWO)
print("4 apprentices: best_n", best_n, "fast_n", fast_n, "ll", round(ll_slow.min(), 4), round(ll_fast.min(), 4))
print("5 council: members", np.round(member_accs, 3), "hard", round(hard_acc, 4), "soft", round(soft_acc, 4), "soft recall", round(soft_recall, 4))
print("6 windows", {k: (v[0], v[-1]) for k, v in windows.items()})
print("   today\n", today, "\n   closed", CLOSED, "borderline", borderline)
print("   probs", {n: np.round(m.predict_proba(today[MEASUREMENTS])[:, 1], 2).tolist() for n, m in good.items()})
print("locks: council", f"{''.join(map(str, TOP_TWO))}{BAG_CODE}", "bulletin", f"{best_n}{RECALL_CODE}")
