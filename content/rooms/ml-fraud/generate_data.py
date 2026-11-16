# Generates the data file of The Fraud Desk. Not bundled with the site.
# The numbers in the reveals and the lock codes come from Pyodide's scikit-learn 1.8, the build the game runs; a
# newer scikit-learn may fit a little differently. The graders recompute every score in Pyodide from the team's own
# fitted objects when they check, and the room tests check the reference solutions against the same Pyodide build.
# Needs numpy, pandas and scikit-learn. Run from this folder:  python3 generate_data.py
import base64
import warnings
import zlib

import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.calibration import CalibratedClassifierCV, calibration_curve
from sklearn.ensemble import GradientBoostingClassifier, HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, average_precision_score, roc_auc_score
from sklearn.model_selection import StratifiedGroupKFold, StratifiedKFold, cross_val_predict, cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

warnings.filterwarnings("ignore")

# The vendor's report (clue): how it tested FraudGuard.
VENDOR_TEST_SIZE, VENDOR_SEED = 0.2, 207
# The bank's audit rule (clue): five folds, stratified, shuffled, the year the bank was founded as the seed.
FOLDS, AUDIT_SEED = 5, 1857
# The call centre's script (clue): from this score on, the customer gets a call.
CALL_FROM = 0.3
# The price list (clue): what a missed fraud and a blocked honest payment cost on average, in euros.
COST_MISS, COST_BLOCK = 190, 10
THRESHOLD = COST_BLOCK / (COST_BLOCK + COST_MISS)
# The board's memo (clue): on customers it has never seen, the model must save at least this share of what fraud costs today.
MIN_SAVING = 0.35
# The calibration grader: on the sealed payments a model would block at the threshold, the average probability it
# gives, divided by the real share of fraud among them, must lie between these two.
CAL_LOW, CAL_HIGH = 0.4, 1.8

COLUMNS = ["customer", "age", "account_years", "credit_limit", "amount", "hour", "online", "foreign", "new_merchant",
           "distance_km", "tx_24h", "fraud"]
FEATURES = COLUMNS[1:-1]
SIGNAL = 0.6


def fraudguard(seed=0):
    """The vendor's model, as its report specifies it."""
    return RandomForestClassifier(n_estimators=50, min_samples_leaf=10, class_weight="balanced", random_state=seed)


def customers(n, seed, first_id, compromised=0.02):
    """n customers' card payments. A few cards are compromised: a fraudster empties them in a burst of payments in one style."""
    rng = np.random.default_rng(seed)
    rows = []
    for c in range(n):
        age = int(rng.integers(18, 86))
        years = round(float(min(age - 17, rng.gamma(2, 4))), 1)
        limit = int(rng.choice([500, 1000, 1500, 2000, 2500, 3000, 4000, 5000]))
        honest = int(rng.integers(2, 9))
        burst = int(rng.integers(3, 8)) if rng.random() < compromised else 0
        style_amount, style_hour = rng.normal(4.0, 0.9), int(rng.integers(0, 24))
        style_foreign, style_online = rng.random() < 0.35, rng.random() < 0.6
        usual_amount = rng.normal(3.3, 0.4)
        for i in range(honest + burst):
            if i >= honest:
                row = dict(amount=np.exp(rng.normal(style_amount, 0.25)), hour=int((style_hour + rng.integers(-1, 2)) % 24),
                           online=int(style_online if rng.random() < 0.9 else not style_online),
                           foreign=int(style_foreign if rng.random() < 0.9 else not style_foreign),
                           new_merchant=int(rng.random() < 0.2 + 0.35 * SIGNAL),
                           distance_km=np.exp(rng.normal(2.0 + 1.4 * SIGNAL, 1.2)), tx_24h=int(rng.poisson(0.7 + 2.5 * SIGNAL)), fraud=1)
            else:
                row = dict(amount=np.exp(rng.normal(usual_amount, 0.9)), hour=int(np.clip(rng.normal(14, 4), 0, 23)),
                           online=int(rng.random() < 0.3), foreign=int(rng.random() < 0.06),
                           new_merchant=int(rng.random() < 0.2), distance_km=np.exp(rng.normal(2.0, 1.1)),
                           tx_24h=int(rng.poisson(0.7)), fraud=0)
            row.update(customer=first_id + c, age=age, account_years=years, credit_limit=limit)
            row["amount"], row["distance_km"] = round(float(row["amount"]), 2), round(float(row["distance_km"]), 1)
            rows.append(row)
    d = pd.DataFrame(rows)[COLUMNS]
    return d.iloc[rng.permutation(len(d))].reset_index(drop=True)


# --- The records: a year of card payments, and the sealed payments of customers the bank has never shown a model ---
payments = customers(1200, 1, 1001)
payments.index = pd.RangeIndex(1, len(payments) + 1, name="payment")
sealed = customers(1000, 3, 5001)
X, y, groups = payments[FEATURES], payments["fraud"], payments["customer"]
Xs, ys = sealed[FEATURES], sealed["fraud"].to_numpy()
print("payments", len(payments), "frauds", int(y.sum()), "rate", round(y.mean(), 4), "compromised", int(payments.groupby("customer").fraud.max().sum()))
print("sealed", len(sealed), "frauds", int(ys.sum()), "rate", round(ys.mean(), 4))
SEEDS = range(2 if "quick" in __import__("sys").argv else 21)
r3 = lambda v: round(float(v), 3)


def vendor_split():
    return train_test_split(X, y, test_size=VENDOR_TEST_SIZE, random_state=VENDOR_SEED)


# 1. The slide: accuracy against doing nothing.  2. The brochure: ROC AUC against average precision.
X_tr, X_te, y_tr, y_te = vendor_split()
fg = fraudguard().fit(X_tr, y_tr)
p_te = fg.predict_proba(X_te)[:, 1]
pred_te = fg.predict(X_te) == 1
model_acc, baseline_acc = accuracy_score(y_te, pred_te), 1 - y_te.mean()
missed = int((~pred_te & (y_te == 1)).sum())
auc, ap, no_skill = roc_auc_score(y_te, p_te), average_precision_score(y_te, p_te), y_te.mean()
print("1 slide: acc", r3(model_acc), "baseline", r3(baseline_acc), "missed", missed, "of", int(y_te.sum()))
print("2 brochure: auc", r3(auc), "ap", r3(ap), "no skill", r3(no_skill))

# 3. The audit: five stratified folds, and how far apart they are.
audit = StratifiedKFold(FOLDS, shuffle=True, random_state=AUDIT_SEED)
fold_frauds = [int(y.iloc[te].sum()) for _, te in audit.split(X, y)]
scores = cross_val_score(fraudguard(), X, y, cv=audit, scoring="average_precision")
print("3 folds:", np.round(scores, 3), "mean", r3(scores.mean()), "frauds per fold", fold_frauds, "vendor ap above all", ap > scores.max())

# 4. The customers: the vendor's split shares customers; grouped folds give the honest score.
shared = len(set(payments.loc[X_tr.index, "customer"]) & set(payments.loc[X_te.index, "customer"]))
grouped = StratifiedGroupKFold(FOLDS, shuffle=True, random_state=AUDIT_SEED)
g_scores = cross_val_score(fraudguard(), X, y, cv=grouped, groups=groups, scoring="average_precision")
print("4 customers: shared", shared, "grouped", np.round(g_scores, 3), "mean", r3(g_scores.mean()))
for s in SEEDS:
    a = cross_val_score(fraudguard(s), X, y, cv=audit, scoring="average_precision").mean()
    b = cross_val_score(fraudguard(s), X, y, cv=grouped, groups=groups, scoring="average_precision").mean()
    assert a - b > 0.2, (s, a, b)

# 5. The calls: FraudGuard's probabilities on customers it hasn't seen, and a calibrated model.
p_oof = cross_val_predict(fraudguard(), X, y, cv=grouped, groups=groups, method="predict_proba")[:, 1]
called = p_oof >= CALL_FROM
said, share = p_oof[called].mean(), y[called].mean()
print("5 calls:", int(called.sum()), "calls, said", r3(said), "share", r3(share))
real, mean_said = calibration_curve(y, p_oof, n_bins=10)
print("   calibration curve: said", np.round(mean_said, 2), "real", np.round(real, 3))
for s in SEEDS:
    q = cross_val_predict(fraudguard(s), X, y, cv=grouped, groups=groups, method="predict_proba")[:, 1]
    assert q[q >= CALL_FROM].mean() - y[q >= CALL_FROM].mean() > 0.12, s
assert ap > scores.max() + 0.05 and round(model_acc, 2) == 0.99, (ap, scores.max(), model_acc)


def judge(model):
    """On the sealed payments at the break-even threshold: the share of today's fraud cost saved, and the model's
    average probability for the payments it blocks divided by the real share of fraud among them."""
    p = model.predict_proba(Xs)[:, 1]
    block = p >= THRESHOLD
    cost = COST_MISS * (~block & (ys == 1)).sum() + COST_BLOCK * (block & (ys == 0)).sum()
    return 1 - cost / (COST_MISS * ys.sum()), p[block].mean() / max(ys[block].mean(), 1e-9)


# The final: models a team could send live. Every good one passes at the break-even threshold, every bad one fails.
grp_cv = list(grouped.split(X, y, groups))
GOOD = {
    "calibrated isotonic, grouped": lambda s: CalibratedClassifierCV(fraudguard(s), method="isotonic", cv=grp_cv),
    "calibrated sigmoid, grouped": lambda s: CalibratedClassifierCV(fraudguard(s), method="sigmoid", cv=grp_cv),
    "calibrated isotonic, 5": lambda s: CalibratedClassifierCV(fraudguard(s), method="isotonic", cv=5),
    "calibrated sigmoid, 5": lambda s: CalibratedClassifierCV(fraudguard(s), method="sigmoid", cv=5),
    "calibrated, default": lambda s: CalibratedClassifierCV(fraudguard(s)),
    "no class weights": lambda s: RandomForestClassifier(n_estimators=50, min_samples_leaf=10, random_state=s),
    "default forest": lambda s: RandomForestClassifier(random_state=s),
    "logistic regression": lambda s: make_pipeline(StandardScaler(), LogisticRegression()),
    "gradient boosting": lambda s: GradientBoostingClassifier(random_state=s),
}
BAD = {
    "FraudGuard as delivered": lambda s: fraudguard(s),
    "balanced logistic regression": lambda s: make_pipeline(StandardScaler(), LogisticRegression(class_weight="balanced")),
    "balanced forest": lambda s: RandomForestClassifier(class_weight="balanced", min_samples_leaf=5, random_state=s),
}
DETERMINISTIC = {"logistic regression", "balanced logistic regression"}
candidates = customers(3000, 4, 9001)
cand = candidates[FEATURES]
probs = {}
for name, make in {**GOOD, **BAD}.items():
    res = []
    for s in ([0] if name in DETERMINISTIC else SEEDS):
        m = make(s).fit(X, y)
        res.append(judge(m))
        probs.setdefault(name, []).append(m.predict_proba(cand)[:, 1])
    if name in GOOD and "grouped" not in name:
        # also fitted on the vendor's training part only
        m = make(0).fit(X_tr, y_tr)
        res.append(judge(m))
        probs[name].append(m.predict_proba(cand)[:, 1])
    saving, factor = np.array(res).T
    print(f"   {name:30s} saving {saving.min():.2f}..{saving.max():.2f}  factor {factor.min():.2f}..{factor.max():.2f}")
    if name in GOOD:
        assert saving.min() >= MIN_SAVING + 0.03 and CAL_LOW + 0.05 < factor.min() and factor.max() < CAL_HIGH - 0.2, name
    elif name != "balanced forest":
        assert saving.max() <= MIN_SAVING - 0.05 and (factor.max() > CAL_HIGH + 0.3 or factor.min() < CAL_LOW - 0.1), name

# Tonight's queue: eight payments of customers the bank has never seen. Every good model blocks the same three at the
# break-even threshold: two plain frauds, and one that only a threshold below 0.5 blocks. FraudGuard as delivered
# would also block an honest one.
P = np.array([p for name in GOOD for p in probs[name]])
lo, hi = P.min(0), P.max(0)
fg_p = np.array(probs["FraudGuard as delivered"]).min(0)
picks = {
    "fraud": np.flatnonzero((lo > 4 * THRESHOLD) & (candidates.fraud == 1))[:2],
    "cost": np.flatnonzero((lo > THRESHOLD * 1.6) & (hi < 0.4) & (lo < 4 * THRESHOLD))[:1],
    "decoy": np.flatnonzero((hi < 0.8 * THRESHOLD) & (fg_p > 1.6 * THRESHOLD) & (np.array(probs["FraudGuard as delivered"]).max(0) < 0.5) & (candidates.fraud == 0))[:1],
    "honest": np.flatnonzero((hi < THRESHOLD / 3) & (fg_p < THRESHOLD / 2) & (candidates.fraud == 0))[:4],
}
print('   pick pool', {k: len(v) for k, v in picks.items()}, 'lo>0.1', int((lo > 0.1).sum()), 'fg>0.15&hi<.025', int(((fg_p > 0.15) & (hi < 0.025)).sum()))
if not len(picks["decoy"]):
    sel = np.flatnonzero((fg_p > 1.6 * THRESHOLD) & (candidates.fraud == 0))
    best = sel[np.argsort(hi[sel])[:5]]
    for k in best:
        print("   decoy candidate", k, "fg", round(fg_p[k], 3), {name: round(float(np.max(np.array(probs[name])[:, k])), 3) for name in GOOD})
assert all(len(v) for v in picks.values()), {k: len(v) for k, v in picks.items()}
order = [picks["honest"][0], picks["fraud"][0], picks["decoy"][0], picks["honest"][1], picks["cost"][0], picks["honest"][2],
         picks["fraud"][1], picks["honest"][3]]
IDS = [90412, 90417, 90423, 90431, 90438, 90446, 90452, 90459]
tonight = candidates.iloc[order].drop(columns="fraud").copy()
tonight.index = pd.Index(IDS, name="payment")
BLOCKED = sorted(i for i, k in zip(IDS, order) if lo[k] >= THRESHOLD)
assert len(BLOCKED) == 3 and all(hi[k] < THRESHOLD for i, k in zip(IDS, order) if i not in BLOCKED)
COST_ONLY = IDS[order.index(picks["cost"][0])]
DECOY = IDS[order.index(picks["decoy"][0])]


# --- Writing the data file -------------------------------------------------------------------------------
def packed(df):
    s = base64.b64encode(zlib.compress(df.to_csv(lineterminator="\n").encode(), 9)).decode()
    return "(\n" + "\n".join(f'    "{s[i:i + 100]}"' for i in range(0, len(s), 100)) + "\n)"


def csv(df):
    return df.to_csv(lineterminator="\n").strip()


sealed_frame = sealed.set_axis(pd.RangeIndex(1, len(sealed) + 1, name="payment"))
with open("data/payments.py", "w") as f:
    f.write(f'''# Kleeberg Savings Bank's card payments of the past year, and tonight's queue of payments waiting for a decision.
# Loaded before your code runs.
import base64 as _base64
import io as _io
import zlib as _zlib

import numpy as np
import pandas as pd


def _unpack(data):
    return pd.read_csv(_io.StringIO(_zlib.decompress(_base64.b64decode(data)).decode()), index_col=0)


payments = _unpack({packed(payments)})

tonight = pd.read_csv(_io.StringIO("""{csv(tonight)}
"""), index_col="payment")

_FEATURES = {FEATURES!r}
_VENDOR_TEST_SIZE, _VENDOR_SEED = {VENDOR_TEST_SIZE!r}, {VENDOR_SEED!r}
_FOLDS, _AUDIT_SEED = {FOLDS!r}, {AUDIT_SEED!r}
_VENDOR_AP = {round(float(ap), 6)!r}
_CALL_FROM = {CALL_FROM!r}
_THRESHOLD = {THRESHOLD!r}
_COST_MISS, _COST_BLOCK = {COST_MISS!r}, {COST_BLOCK!r}
_MIN_SAVING = {MIN_SAVING!r}
_CAL_LOW, _CAL_HIGH = {CAL_LOW!r}, {CAL_HIGH!r}
_BLOCKED = {BLOCKED!r}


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


def _numbers(v, n):
    """v as a list of n floats, or None."""
    try:
        out = [float(x) for x in v]
    except (TypeError, ValueError):
        return None
    return out if len(out) == n and all(x == x for x in out) else None


def _xy():
    return payments[_FEATURES], payments["fraud"]


def _vendor_split():
    from sklearn.model_selection import train_test_split
    X, y = _xy()
    return train_test_split(X, y, test_size=_VENDOR_TEST_SIZE, random_state=_VENDOR_SEED)


def _audit():
    from sklearn.model_selection import StratifiedKFold
    return StratifiedKFold(_FOLDS, shuffle=True, random_state=_AUDIT_SEED)


def _grouped():
    from sklearn.model_selection import StratifiedGroupKFold
    return StratifiedGroupKFold(_FOLDS, shuffle=True, random_state=_AUDIT_SEED)


def _fraudguard_spec(seed=0):
    from sklearn.ensemble import RandomForestClassifier
    return RandomForestClassifier(n_estimators=50, min_samples_leaf=10, class_weight="balanced", random_state=seed)


def _proba(model, X):
    """A fitted model's fraud probabilities, whether it was fitted on a table or an array."""
    names = getattr(model, "feature_names_in_", None)
    return model.predict_proba(X if names is not None else X.to_numpy())[:, 1]


def _is_fraudguard(model):
    """Problems if model isn't FraudGuard as the vendor specified it."""
    if type(model).__name__ != "RandomForestClassifier":
        return ["fraudguard must be the vendor's RandomForestClassifier. / fraudguard muss der RandomForestClassifier des Anbieters sein."]
    ref = _fraudguard_spec().get_params()
    p = model.get_params()
    if any(p[k] != ref[k] for k in ref if k not in ("random_state", "n_jobs", "verbose", "oob_score", "warm_start")):
        return ["fraudguard isn't FraudGuard as the vendor delivered it; keep its settings. / fraudguard ist nicht FraudGuard, wie der Anbieter es geliefert hat; behaltet seine Einstellungen."]
    return []


def _fitted_on_vendor_part(model):
    """Problems if model isn't FraudGuard fitted on the vendor's training part."""
    problems = _is_fraudguard(model)
    if problems:
        return problems
    if not hasattr(model, "estimators_"):
        return ["fraudguard isn't fitted yet. / fraudguard ist noch nicht trainiert."]
    X_train, _, _, _ = _vendor_split()
    if getattr(model, "_n_samples", None) != len(X_train) or model.n_features_in_ != len(_FEATURES):
        return ["fraudguard must be fitted on the vendor's training part, with every column but customer and fraud. / fraudguard muss auf dem Trainingsteil des Anbieters trainiert sein, mit allen Spalten außer customer und fraud."]
    return []


def _slide_check(fraudguard, model_acc, baseline_acc, missed):
    \'\'\'The slide: FraudGuard's accuracy on the vendor's test part, against a model that never says fraud.\'\'\'
    problems = _fitted_on_vendor_part(fraudguard)
    if problems:
        return _problems_or(problems, "")
    _, X_test, _, y_test = _vendor_split()
    y = y_test.to_numpy()
    pred = np.ravel(fraudguard.predict(X_test)) == 1
    for name, got, ref in [("model_acc", model_acc, float((pred == y).mean())), ("baseline_acc", baseline_acc, float((y == 0).mean()))]:
        v = _number(got)
        if v is None:
            problems.append(f"{{name}} must be a number. / {{name}} muss eine Zahl sein.")
        elif abs(v - ref) > 0.0005:
            if abs(v - 100 * ref) < 0.05:
                problems.append(f"{{name}} is in percent; store it as a share between 0 and 1. / {{name}} ist in Prozent; speichert es als Anteil zwischen 0 und 1.")
            elif name == "model_acc":
                problems.append("model_acc isn't FraudGuard's accuracy on the vendor's test part. / model_acc ist nicht die Accuracy von FraudGuard auf dem Testteil des Anbieters.")
            else:
                problems.append("baseline_acc isn't the accuracy of a model that never says fraud, on the same test part. / baseline_acc ist nicht die Accuracy eines Modells, das nie Betrug sagt, auf demselben Testteil.")
    n = _number(missed)
    if n is None or n != int(((~pred) & (y == 1)).sum()):
        problems.append("missed isn't the number of frauds in the test part that FraudGuard let through. / missed ist nicht die Zahl der Betrugsfälle im Testteil, die FraudGuard durchgelassen hat.")
    return _problems_or(problems, "projected")


def _brochure_check(fraudguard, auc, ap, no_skill):
    \'\'\'The brochure: ROC AUC and average precision on the vendor's test part, and the average precision of no skill.\'\'\'
    from sklearn.metrics import average_precision_score, roc_auc_score
    problems = _fitted_on_vendor_part(fraudguard)
    if problems:
        return _problems_or(problems, "")
    _, X_test, _, y_test = _vendor_split()
    p = _proba(fraudguard, X_test)
    for name, got, ref, en, de in [
        ("auc", auc, roc_auc_score(y_test, p), "FraudGuard's ROC AUC on the vendor's test part", "die ROC AUC von FraudGuard auf dem Testteil des Anbieters"),
        ("ap", ap, average_precision_score(y_test, p), "FraudGuard's average precision on the vendor's test part", "die Average Precision von FraudGuard auf dem Testteil des Anbieters"),
        ("no_skill", no_skill, float(y_test.mean()), "the average precision of a model that knows nothing, on the same test part", "die Average Precision eines Modells, das nichts weiß, auf demselben Testteil"),
    ]:
        v = _number(got)
        if v is None or abs(v - ref) > 0.0005:
            problems.append(f"{{name}} isn't {{en}}. / {{name}} ist nicht {{de}}.")
    return _problems_or(problems, "read")


def _folds_check(fraudguard, scores, fold_frauds, lucky):
    \'\'\'The audit: FraudGuard's average precision in the audit rule's five folds, their frauds, and the vendor's luck.\'\'\'
    from sklearn.base import clone
    from sklearn.model_selection import cross_val_score
    problems = _is_fraudguard(fraudguard)
    if problems:
        return _problems_or(problems, "")
    X, y = _xy()
    counts = [int(y.iloc[test].sum()) for _, test in _audit().split(X, y)]
    try:
        got = [int(v) for v in fold_frauds]
    except (TypeError, ValueError):
        got = None
    if got != counts:
        problems.append("fold_frauds isn't the number of frauds in the test part of each of the audit rule's folds. / fold_frauds ist nicht die Zahl der Betrugsfälle im Testteil jedes Folds der Prüfregel.")
    got = _numbers(scores, _FOLDS)
    if got is None:
        return _problems_or(problems + [f"scores must be a list of {{_FOLDS}} scores, one per fold. / scores muss eine Liste aus {{_FOLDS}} Werten sein, einer pro Fold."], "")
    own = cross_val_score(clone(fraudguard), X, y, cv=_audit(), scoring="average_precision")
    if np.abs(np.array(got) - own).max() > 1e-6:
        problems.append("scores aren't FraudGuard's average precision in the audit rule's folds. / scores sind nicht die Average Precision von FraudGuard in den Folds der Prüfregel.")
        return _problems_or(problems, "")
    if not isinstance(lucky, (bool, np.bool_)):
        problems.append("lucky must be True or False. / lucky muss True oder False sein.")
    elif bool(lucky) != bool(_VENDOR_AP > own.max()):
        problems.append("lucky doesn't match how the vendor's one split compares with your folds. / lucky passt nicht dazu, wie die eine Aufteilung des Anbieters im Vergleich zu euren Folds abschneidet.")
    return _problems_or(problems, "audited")


def _customers_check(fraudguard, shared, grouped_scores):
    \'\'\'The customers: customers on both sides of the vendor's split, and FraudGuard's score in folds that keep customers apart.\'\'\'
    from sklearn.base import clone
    from sklearn.model_selection import cross_val_score
    problems = _is_fraudguard(fraudguard)
    if problems:
        return _problems_or(problems, "")
    X_train, X_test, _, _ = _vendor_split()
    both = len(set(payments.loc[X_train.index, "customer"]) & set(payments.loc[X_test.index, "customer"]))
    n = _number(shared)
    if n is None or n != both:
        problems.append("shared isn't the number of customers with payments in both the vendor's training and test part. / shared ist nicht die Zahl der Kunden mit Zahlungen im Trainings- und im Testteil des Anbieters.")
    got = _numbers(grouped_scores, _FOLDS)
    if got is None:
        return _problems_or(problems + [f"grouped_scores must be a list of {{_FOLDS}} scores, one per fold. / grouped_scores muss eine Liste aus {{_FOLDS}} Werten sein, einer pro Fold."], "")
    X, y = _xy()
    own = cross_val_score(clone(fraudguard), X, y, cv=_grouped(), groups=payments["customer"], scoring="average_precision")
    if np.abs(np.array(got) - own).max() > 1e-6:
        from sklearn.model_selection import GroupKFold
        plain = cross_val_score(clone(fraudguard), X, y, cv=GroupKFold(_FOLDS), groups=payments["customer"], scoring="average_precision")
        if np.abs(np.array(got) - plain).max() < 1e-6:
            problems.append("grouped_scores keep customers apart, but the folds aren't stratified and shuffled as the bank scores every model. / grouped_scores halten Kunden getrennt, aber die Folds sind nicht geschichtet und gemischt, wie die Bank jedes Modell bewertet.")
            return _problems_or(problems, "")
        problems.append("grouped_scores aren't FraudGuard's average precision in five folds that keep each customer's payments together and are otherwise set as the audit rule says. / grouped_scores sind nicht die Average Precision von FraudGuard in fünf Folds, die die Zahlungen jedes Kunden zusammenhalten und sonst so eingestellt sind, wie die Prüfregel sagt.")
    return _problems_or(problems, "grouped")


def _sealed_payments(x, y):
    """The graders' own payments of customers the bank has never shown a model, kept inside a closure."""
    def judge(model, threshold):
        """The share of today's fraud cost saved by blocking from the threshold on; the model's average probability
        for the payments it blocks, and the real share of fraud among them."""
        p = _proba(model, x)
        block = p >= threshold
        cost = _COST_MISS * (~block & (y == 1)).sum() + _COST_BLOCK * (block & (y == 0)).sum()
        said = float(p[block].mean()) if block.any() else 0.0
        real = float(y[block].mean()) if block.any() else 0.0
        return float(1 - cost / (_COST_MISS * y.sum())), said, real
    return judge


_sealed = _unpack({packed(sealed_frame)})
_judge = _sealed_payments(_sealed[_FEATURES], _sealed["fraud"].to_numpy())
del _sealed_payments, _sealed


def _usable(model, name):
    if not hasattr(model, "predict_proba"):
        return [f"{{name}} must be a fitted classifier that gives probabilities. / {{name}} muss ein trainierter Klassifikator sein, der Wahrscheinlichkeiten liefert."]
    try:
        _judge(model, 0.5)
    except Exception as e:
        return [f"{{name}} must be fitted on the payments' columns except customer and fraud: {{str(e)[:200]}} / {{name}} muss auf den Spalten der Zahlungen außer customer und fraud trainiert sein: {{str(e)[:200]}}"]
    return []


def _calibration_problem(en, de, said, real):
    if real == 0 or not _CAL_LOW <= said / real <= _CAL_HIGH:
        return [f"On customers it has never seen, {{en}} gives the payments it would block {{100 * said:.0f}} % on average, but {{100 * real:.0f}} % of them are fraud. / Bei Kunden, die es nie gesehen hat, gibt {{de}} den Zahlungen, die es sperren würde, im Schnitt {{100 * said:.0f}} %, aber {{100 * real:.0f}} % davon sind Betrug."]
    return []


def _calls_check(p, said, share, calibrated):
    \'\'\'The calls: FraudGuard's out-of-fold probabilities for customers it never saw, what it says against what is true, and a calibrated model.\'\'\'
    from sklearn.model_selection import cross_val_predict
    X, y = _xy()
    try:
        got = np.asarray(p, dtype=float).ravel()
    except (TypeError, ValueError):
        got = None
    if got is None or len(got) != len(payments):
        return _problems_or(["p must hold one probability per payment. / p muss eine Wahrscheinlichkeit pro Zahlung enthalten."], "")
    own = cross_val_predict(_fraudguard_spec(), X, y, cv=_grouped(), groups=payments["customer"], method="predict_proba")[:, 1]
    if np.abs(got - own).max() > 1e-6:
        return _problems_or(["p isn't FraudGuard's probability for each payment from the grouped folds, each from a FraudGuard that never saw that customer. / p ist nicht die Wahrscheinlichkeit von FraudGuard für jede Zahlung aus den gruppierten Folds, jede von einem FraudGuard, der diesen Kunden nie gesehen hat."], "")
    problems = []
    called = own >= _CALL_FROM
    for name, v, ref in [("said", said, float(own[called].mean())), ("share", share, float(y[called].mean()))]:
        n = _number(v)
        if n is None or abs(n - ref) > 0.0005:
            problems.append(f"{{name}} doesn't match the payments that p puts at the call centre's level or above. / {{name}} passt nicht zu den Zahlungen, die p auf die Stufe des Callcenters oder darüber setzt.")
    use = _usable(calibrated, "calibrated")
    if use:
        return _problems_or(problems + use, "")
    _, s, r = _judge(calibrated, _THRESHOLD)
    problems += _calibration_problem("calibrated", "calibrated", s, r)
    return _problems_or(problems, "calibrated")


def _golive_check(model, threshold, blocked):
    \'\'\'Go live: a model at the price list's threshold, judged on the sealed payments, and tonight's queue.\'\'\'
    t = _number(threshold)
    if t is None or abs(t - _THRESHOLD) > 1e-6:
        return _problems_or(["threshold isn't the probability from which blocking a payment costs less than letting it through. / threshold ist nicht die Wahrscheinlichkeit, ab der eine Sperre weniger kostet als das Durchlassen."], "")
    use = _usable(model, "model")
    if use:
        return _problems_or(use, "")
    saving, said, real = _judge(model, t)
    problems = []
    if saving < _MIN_SAVING:
        problems.append(f"On customers it has never seen, your model saves only {{100 * saving:.0f}} of every 100 euros that fraud costs today. / Bei Kunden, die es nie gesehen hat, spart euer Modell nur {{100 * saving:.0f}} von 100 Euro, die Betrug heute kostet.")
        problems += _calibration_problem("your model", "euer Modell", said, real)
    if problems:
        return _problems_or(problems, "")
    own = sorted(int(i) for i, q in zip(tonight.index, _proba(model, tonight[_FEATURES])) if q >= t)
    try:
        got = sorted(int(i) for i in blocked)
    except (TypeError, ValueError):
        got = None
    if got != own:
        problems.append("blocked isn't the list of tonight's payments your model blocks at your threshold. / blocked ist nicht die Liste der Zahlungen von heute Nacht, die euer Modell bei eurer Schwelle sperrt.")
    elif own != _BLOCKED:
        problems.append("Your model meets the board's standard, but its decisions for tonight disagree with every model the desk trusts. Check it in folds that keep customers apart. / Euer Modell erfüllt den Standard des Vorstands, aber seine Entscheidungen für heute Nacht widersprechen jedem Modell, dem die Abteilung traut. Prüft es in Folds, die Kunden trennen.")
    return _problems_or(problems, "live")
''')

print("locks: calls", shared, "golive", f"{round(100 * g_scores.mean())}{round(100 * share)}")
print("tonight\n", tonight)
print("blocked", BLOCKED, "cost only", COST_ONLY, "decoy", DECOY)
for name in list(GOOD) + list(BAD):
    print("  ", f"{name:30s}", np.round(np.array(probs[name])[:, order].min(0), 3), np.round(np.array(probs[name])[:, order].max(0), 3))


