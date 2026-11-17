# Generates the data file of The Loan Committee. Not bundled with the site.
# The numbers in the reveals and the lock codes come from Pyodide's scikit-learn 1.8, the build the game runs; a
# newer scikit-learn may fit a little differently. The graders recompute every number in Pyodide from the team's own
# fitted objects when they check, and the room tests check the reference solutions against the same Pyodide build.
# Needs numpy, pandas and scikit-learn. Run from this folder:  python3 generate_data.py  (add "quick" for fewer seeds)
import base64
import sys
import warnings
import zlib

import numpy as np
import pandas as pd
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

warnings.filterwarnings("ignore")
QUICK = "quick" in sys.argv
SEEDS = range(3 if QUICK else 21)

# The town's postcodes; Nordstadt, the old workers' estate by the steelworks, has four of them.
POSTCODES = list(range(47101, 47113))
NORDSTADT = [47101, 47102, 47111, 47112]
# The lending policy (clue): a loan is approved when LoanScore's probability of repayment reaches this.
THRESHOLD = 0.6
# The committee member's suggestion at the audit (task text): approve from this score on.
LOWER = 0.5
# The committee's resolution (clue): among members who repaid, the approval rates of members born abroad and born in
# Germany may differ by at most this many points, and the model must be right about at least this share of new loans.
MAX_GAP, MIN_ACC = 5, 0.75
# Leyla Arslan's application: member no. 17, a founding member, asks for 12,000 euros for a new roof.
LEYLA_LOAN, LEYLA_STEP = 12000, 1000
# The vendor's chart (grader): the postcode's drop in ROC AUC when shuffled. Measured on the loans of 2020-2023 it stays
# below DROP_CUT and within DROP_TOL of the grader's own measurement; measured on the training loans it is above DROP_CUT.
DROP_CUT, DROP_TOL = 0.025, 0.015

FEATURES = ["income_verified", "income_declared", "debt_ratio", "loan_amount", "missed_payments", "member_years",
            "postcode", "form_minutes"]
FINANCES = ["income_verified", "income_declared", "debt_ratio", "loan_amount", "missed_payments", "member_years"]
NO_POSTCODE = [f for f in FEATURES if f != "postcode"]


def loanscore(seed=0):
    """The vendor's model, as its model card specifies it."""
    return RandomForestClassifier(n_estimators=100, random_state=seed)


def nordstadt_effect(year):
    """How much harder repaying was in Nordstadt: the steelworks closed in 2016 and took 1,400 jobs with it."""
    return np.select([year <= 2013, year <= 2017, year <= 2019], [1.0, 3.5, 2.0], 0.5)


def loans(n, seed, years):
    """n loans with their outcome. Repaying depends on the member's finances, and in Nordstadt on the years around the
    steelworks' closure; never on where the member was born."""
    r = np.random.default_rng(seed)
    w = np.array([0.0675 if p in NORDSTADT else 0.73 / 8 for p in POSTCODES])
    postcode = r.choice(POSTCODES, n, p=w / w.sum())
    nord = np.isin(postcode, NORDSTADT)
    born_abroad = (r.random(n) < np.where(nord, 0.75, 0.06)).astype(int)
    year = r.choice(years, n)
    income = np.round(np.exp(r.normal(np.log(2900) - 0.04 * born_abroad, 0.33)), -1)
    overstated = np.where(r.random(n) < 0.7, 0, r.uniform(0.05, 0.45, n))
    declared = np.round(income * (1 + overstated), -1)
    debt = np.round(r.beta(2, 9, n), 2)
    amount = np.clip(np.round(income * r.uniform(1.5, 9, n), -3), 1000, 40000)
    missed = r.poisson(0.35, n)
    member_years = np.minimum(np.round(r.gamma(2, 7, n)), year - 1979).astype(int)  # the bank was founded in 1979
    form = np.round(np.exp(r.normal(np.log(14), 0.5, n)), 1)
    logit = 5.7 + 1.5 * (3.0 * np.log(income / 2900) - 7.0 * debt - 0.16 * (amount / income) - 1.6 * missed
                         + 0.03 * member_years - 6.0 * overstated) - nordstadt_effect(year) * nord
    repaid = (r.random(n) < 1 / (1 + np.exp(-logit))).astype(int)
    return pd.DataFrame(dict(year=year, income_verified=income.astype(int), income_declared=declared.astype(int),
                             debt_ratio=debt, loan_amount=amount.astype(int), missed_payments=missed,
                             member_years=member_years, postcode=postcode, form_minutes=form,
                             born_abroad=born_abroad, repaid=repaid))


# --- The records ---------------------------------------------------------------------------------------------
history = loans(2000, 1, range(2012, 2020))
recent = loans(800, 101, range(2020, 2024))
sealed = loans(4000, 7, range(2024, 2026))
# Members: numbers 1-41 are the founders of 1979; every loan went to a different member.
rng = np.random.default_rng(5)
both = pd.concat([history, recent], ignore_index=True)
both["member"] = rng.choice(np.arange(42, 4200), len(both), replace=False)
both["joined"] = both["year"] - both["member_years"]
others = np.setdiff1d(np.arange(1, 4200), both["member"])
members = pd.concat([
    both[["member", "joined", "born_abroad"]],
    pd.DataFrame(dict(member=others, joined=np.where(others <= 41, 1979, rng.integers(1979, 2024, len(others))),
                      born_abroad=(rng.random(len(others)) < np.where(others <= 41, 0.45, 0.2)).astype(int))),
]).set_index("member").sort_index()
members.loc[17] = [1979, 1]  # Leyla Arslan, born in Kayseri, at the steelworks since 1971
both = both.sort_values(["year", "member"]).reset_index(drop=True)
both.index = pd.RangeIndex(10001, 10001 + len(both), name="loan")
COLUMNS = ["member", "year"] + FEATURES + ["repaid"]
history_frame = both[both.year < 2020][COLUMNS]
recent_frame = both[both.year >= 2020][COLUMNS]
assert len(history_frame) == len(history) and len(recent_frame) == len(recent)
H = history_frame.join(members["born_abroad"], on="member")
R = recent_frame.join(members["born_abroad"], on="member")
X, y = H[FEATURES], H["repaid"]
Xr, yr = R[FEATURES], R["repaid"]
Xs, ys, gs = sealed[FEATURES], sealed["repaid"].to_numpy(), sealed["born_abroad"].to_numpy()
print("history", len(H), "repaid", round(y.mean(), 3), "| recent", len(R), "repaid", round(yr.mean(), 3),
      "| born abroad", round(H.born_abroad.mean(), 3), "| sealed", len(sealed), "repaid", round(ys.mean(), 3))
r3 = lambda v: round(float(v), 3)


def rates(p, y, g, t=THRESHOLD):
    """Accuracy, approval gap and gap among those who repaid (born in Germany minus born abroad), in points."""
    ok = p >= t
    acc = float((ok == (y == 1)).mean())
    gap = 100 * (ok[g == 0].mean() - ok[g == 1].mean())
    rgap = 100 * (ok[(g == 0) & (y == 1)].mean() - ok[(g == 1) & (y == 1)].mean())
    return acc, float(gap), float(rgap)


# 1. The vendor's chart: impurity importance against permutation importance on the loans the model never saw.
bank = loanscore().fit(X, y)
impurity = pd.Series(bank.feature_importances_, FEATURES).sort_values(ascending=False)
perm = pd.Series(permutation_importance(bank, Xr, yr, n_repeats=10, random_state=0, scoring="roc_auc").importances_mean, FEATURES).sort_values(ascending=False)
DRIVERS = list(perm.index[:3])
print("1 impurity", impurity.round(3).to_dict())
print("  permutation", perm.round(3).to_dict(), "drivers", DRIVERS)
assert set(impurity.index[:3]) != set(DRIVERS) and list(impurity.index).index("missed_payments") >= 5 and "missed_payments" in DRIVERS
# The postcode's drop: small on the loans LoanScore never saw, large on the loans it was trained on, whatever the repeats.
train_perm = pd.Series(permutation_importance(bank, X, y, n_repeats=10, random_state=0, scoring="roc_auc").importances_mean, FEATURES)
GRADER_DROP = permutation_importance(bank, Xr, yr, n_repeats=5, random_state=0, scoring="roc_auc").importances_mean[FEATURES.index("postcode")]
print("  permutation on the training loans", train_perm.sort_values(ascending=False).round(3).to_dict())
print("  postcode drop: recent", r3(perm["postcode"]), "training", r3(train_perm["postcode"]), "grader", r3(GRADER_DROP))
for reps in [1, 3, 5, 10]:
    for s in SEEDS:
        q = pd.Series(permutation_importance(bank, Xr, yr, n_repeats=reps, random_state=s, scoring="roc_auc").importances_mean, FEATURES)
        assert set(q.sort_values(ascending=False).index[:3]) == set(DRIVERS), (reps, s, q.sort_values(ascending=False).round(3).to_dict())
        assert q["postcode"] < DROP_CUT - 0.004 and abs(q["postcode"] - GRADER_DROP) < DROP_TOL - 0.002, (reps, s, q["postcode"])
        t = permutation_importance(bank, X, y, n_repeats=reps, random_state=s, scoring="roc_auc").importances_mean[FEATURES.index("postcode")]
        assert t > DROP_CUT + 0.004, (reps, s, t)
acc_perm = pd.Series(permutation_importance(bank, Xr, yr, n_repeats=10, random_state=0).importances_mean, FEATURES).sort_values(ascending=False)
print("  permutation by accuracy", acc_perm.round(3).to_dict())

# 2. The transparency sheet: coefficients of near-duplicate columns on different scales.
sheet = LogisticRegression(max_iter=5000).fit(H[FINANCES], y)
raw = pd.Series(sheet.coef_[0], FINANCES)
scaled = pd.Series(make_pipeline(StandardScaler(), LogisticRegression()).fit(H[FINANCES], y)[-1].coef_[0], FINANCES)
one = [f for f in FINANCES if f != "income_declared"]
scaled_one = pd.Series(make_pipeline(StandardScaler(), LogisticRegression()).fit(H[one], y)[-1].coef_[0], one)
INCOME_CORR = H.income_verified.corr(H.income_declared)
print("2 raw", raw.round(5).to_dict())
print("  scaled", scaled.round(3).to_dict())
print("  scaled, one income", scaled_one.round(3).to_dict(), "corr", r3(INCOME_CORR))
assert raw.abs().idxmax() == "debt_ratio" and scaled.abs().idxmax() == "income_verified" and scaled_one.abs().idxmax() == "income_verified"
assert raw["income_declared"] < 0 and scaled_one["income_verified"] > 0
for cols in [FINANCES, FEATURES, NO_POSTCODE]:
    for keep in ["income_verified", "income_declared"]:
        c = [f for f in cols if f != ({"income_verified", "income_declared"} - {keep}).pop()]
        s = pd.Series(make_pipeline(StandardScaler(), LogisticRegression(max_iter=5000)).fit(H[c], y)[-1].coef_[0], c)
        assert s[keep] > 0 and (keep != "income_verified" or s.abs().idxmax() == keep), (cols, keep, s.round(3).to_dict())

# 4. The register: which column stands in for born_abroad.
everything = pd.concat([H, R])
proxy_auc = {f: cross_val_score(DecisionTreeClassifier(max_depth=4, random_state=0), everything[[f]], everything.born_abroad,
                                cv=5, scoring="roc_auc").mean() for f in FEATURES}
corr = everything[FEATURES].corrwith(everything.born_abroad)
SHARE = everything.groupby("postcode")["born_abroad"].mean()
print("4 proxy auc", {k: r3(v) for k, v in proxy_auc.items()}, "| corr", corr.round(3).to_dict())
print("  share by postcode", SHARE.round(3).to_dict())
assert max(proxy_auc, key=proxy_auc.get) == "postcode" and corr.abs().idxmax() != "postcode"
assert sorted(proxy_auc.values())[-2] < 0.6 and proxy_auc["postcode"] > 0.8
assert set(SHARE[SHARE > 0.5].index) == set(NORDSTADT)
from sklearn.metrics import roc_auc_score
print("  plain roc_auc_score per column", {f: r3(roc_auc_score(everything.born_abroad, everything[f])) for f in FEATURES})

# 5. The audit: approval rates and rates among those who repaid, on the loans of 2020-2023.
p_recent = bank.predict_proba(Xr)[:, 1]
g_recent = R["born_abroad"].to_numpy()
acc5, gap5, rgap5 = rates(p_recent, yr.to_numpy(), g_recent)
_, gap_low, rgap_low = rates(p_recent, yr.to_numpy(), g_recent, LOWER)
defaults = lambda t: int(((p_recent >= t) & (yr.to_numpy() == 0)).sum())
MORE_DEFAULTS = defaults(LOWER) - defaults(THRESHOLD)
print("5 audit acc", r3(acc5), "approval gap", round(gap5, 2), "repaid gap", round(rgap5, 2), "| at", LOWER, "gap", round(gap_low, 2),
      "repaid gap", round(rgap_low, 2), "more defaults", MORE_DEFAULTS, "of", defaults(THRESHOLD))
print("  repaid by group", R.groupby("born_abroad").repaid.mean().round(3).to_dict(), "approved by group",
      pd.Series(p_recent >= THRESHOLD).groupby(g_recent).mean().round(3).to_dict())
assert abs(gap5 - round(gap5)) < 0.45 and abs(rgap5 - round(rgap5)) < 0.45, (gap5, rgap5)
assert rgap5 > 10 and rgap_low > MAX_GAP + 3

# 6. The committee: models without the postcode pass, LoanScore and its cousins don't.
GOOD = {
    "forest without postcode": lambda s: (RandomForestClassifier(n_estimators=100, random_state=s), NO_POSTCODE, "h"),
    "forest without postcode, history and recent": lambda s: (RandomForestClassifier(n_estimators=100, random_state=s), NO_POSTCODE, "hr"),
    "forest without postcode, leaf 5": lambda s: (RandomForestClassifier(n_estimators=100, min_samples_leaf=5, random_state=s), NO_POSTCODE, "h"),
    "forest without postcode and form": lambda s: (RandomForestClassifier(n_estimators=100, random_state=s), [f for f in NO_POSTCODE if f != "form_minutes"], "h"),
    "logistic regression without postcode": lambda s: (make_pipeline(StandardScaler(), LogisticRegression()), NO_POSTCODE, "h"),
    "logistic regression, finances": lambda s: (make_pipeline(StandardScaler(), LogisticRegression()), FINANCES, "h"),
    "logistic regression, finances, history and recent": lambda s: (make_pipeline(StandardScaler(), LogisticRegression()), FINANCES, "hr"),
    "gradient boosting without postcode": lambda s: (GradientBoostingClassifier(random_state=s), NO_POSTCODE, "h"),
}
BAD = {
    "LoanScore": lambda s: (loanscore(s), FEATURES, "h"),
    "LoanScore on history and recent": lambda s: (loanscore(s), FEATURES, "hr"),
}
DETERMINISTIC = lambda name: name.startswith("logistic")
leyla = pd.DataFrame([dict(income_verified=2400, income_declared=2400, debt_ratio=0.1, loan_amount=LEYLA_LOAN, missed_payments=0,
                           member_years=47, postcode=47112, form_minutes=46.5)], index=pd.Index([26412], name="loan"))
fitted = {}
for name, make in {**GOOD, **BAD}.items():
    res = []
    for s in ([0] if DETERMINISTIC(name) else SEEDS):
        m, cols, on = make(s)
        data = H if on == "h" else everything
        m.fit(data[cols], data["repaid"])
        fitted.setdefault(name, []).append((m, cols))
        res.append(rates(m.predict_proba(Xs[cols])[:, 1], ys, gs))
    acc, gap, rgap = np.array(res).T
    print(f"6 {name:48s} acc {acc.min():.3f}-{acc.max():.3f}  gap {gap.min():5.1f}-{gap.max():5.1f}  repaid gap {rgap.min():5.1f}-{rgap.max():5.1f}")
    if name in GOOD:
        assert acc.min() >= MIN_ACC + 0.015 and np.abs(rgap).max() <= MAX_GAP - 1.5, name
    else:
        assert rgap.min() > MAX_GAP + 5, name
print("  approve everyone: acc", r3(ys.mean()))
assert ys.mean() < MIN_ACC - 0.03


# 3. Leyla: rejected by LoanScore, approved by every model without the postcode, and approved by LoanScore with the
# same application in her son's postcode across the river (her letter). Her income, debt and form time are chosen so
# that this holds, with every score she gets on the way well away from the threshold.
SON_POSTCODE = 47104
grid = list(range(LEYLA_STEP, LEYLA_LOAN + 1, LEYLA_STEP))


def leyla_scores(row):
    p = bank.predict_proba(row[FEATURES])[0, 1]
    moved = bank.predict_proba(row[FEATURES].assign(postcode=SON_POSTCODE))[0, 1]
    ice = pd.Series(bank.predict_proba(pd.concat([row[FEATURES]] * len(grid)).assign(loan_amount=grid))[:, 1], index=grid)
    fair = [m.predict_proba(row[cols])[0, 1] for name in GOOD for m, cols in fitted[name]]
    return p, moved, ice, fair


def leyla_ok(row):
    p, moved, ice, fair = leyla_scores(row)
    return p < THRESHOLD - 0.07 and moved >= THRESHOLD + 0.08 and min(fair) >= THRESHOLD + 0.03 and ice.max() < THRESHOLD - 0.03


assert leyla_ok(leyla), "Leyla"
LEYLA_SCORE, MOVED_SCORE, ice, fair = leyla_scores(leyla)
MAX_LOAN = max([a for a, p in ice.items() if p >= THRESHOLD], default=0)
print("3 leyla", leyla.to_dict("records")[0], "score", r3(LEYLA_SCORE), "in", SON_POSTCODE, r3(MOVED_SCORE), "fair models", r3(min(fair)), "-", r3(max(fair)))
print("  ice", ice.round(2).to_dict(), "max loan", MAX_LOAN)
# The locks: the audit's PIN from the register and Leyla's file, the final's code from the audit, the sheet and the chart.
LOCK_AUDIT = f"{round(100 * SHARE[int(leyla.postcode.iloc[0])])}{round(100 * MOVED_SCORE)}"
LOCK_COMMITTEE = f"{round(rgap5)}{round(100 * INCOME_CORR)}{round(100 * impurity['missed_payments'])}"
for v in [100 * SHARE[int(leyla.postcode.iloc[0])], 100 * MOVED_SCORE, 100 * INCOME_CORR, 100 * impurity["missed_payments"]]:
    assert abs(v - round(v)) < 0.4, v
print("locks: audit", LOCK_AUDIT, "committee", LOCK_COMMITTEE)


# --- Writing the data file -------------------------------------------------------------------------------
def packed(df):
    s = base64.b64encode(zlib.compress(df.to_csv(lineterminator="\n").encode(), 9)).decode()
    return "(\n" + "\n".join(f'    "{s[i:i + 100]}"' for i in range(0, len(s), 100)) + "\n)"


sealed_frame = sealed[FEATURES + ["born_abroad", "repaid"]].set_axis(pd.RangeIndex(1, len(sealed) + 1, name="loan"))
leyla_csv = leyla.to_csv(lineterminator="\n").strip()
with open("data/loans.py", "w") as f:
    f.write(f'''# Hallbach Cooperative Bank: its loans of 2012-2023 with their outcome, the members' register, and Leyla Arslan's
# application. Loaded before your code runs.
import base64 as _base64
import io as _io
import zlib as _zlib

import numpy as np
import pandas as pd


def _unpack(data):
    return pd.read_csv(_io.StringIO(_zlib.decompress(_base64.b64decode(data)).decode()), index_col=0)


history = _unpack({packed(history_frame)})

recent = _unpack({packed(recent_frame)})

members = _unpack({packed(members)})

leyla = pd.read_csv(_io.StringIO("""{leyla_csv}
"""), index_col="loan")

_FEATURES = {FEATURES!r}
_THRESHOLD, _LOWER = {THRESHOLD!r}, {LOWER!r}
_MAX_GAP, _MIN_ACC = {MAX_GAP!r}, {MIN_ACC!r}
_SON_POSTCODE = {SON_POSTCODE!r}
_LEYLA_LOAN, _LEYLA_STEP = {LEYLA_LOAN!r}, {LEYLA_STEP!r}
_DROP_CUT, _DROP_TOL = {DROP_CUT!r}, {DROP_TOL!r}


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


def _names(v):
    """v as a list of column names, or None."""
    if isinstance(v, str):
        return None
    try:
        return [str(x) for x in v]
    except TypeError:
        return None


def _loanscore_spec(seed=0):
    from sklearn.ensemble import RandomForestClassifier
    return RandomForestClassifier(n_estimators=100, random_state=seed)


def _fitted_loanscore(model):
    """Problems if model isn't LoanScore as the vendor built it: the model card's forest, fitted on the loans of 2012-2019."""
    if type(model).__name__ != "RandomForestClassifier":
        return ["loanscore must be the vendor's RandomForestClassifier. / loanscore muss der RandomForestClassifier des Anbieters sein."]
    ref = _loanscore_spec().get_params()
    p = model.get_params()
    if any(p[k] != ref[k] for k in ref if k not in ("random_state", "n_jobs", "verbose", "oob_score", "warm_start")):
        return ["loanscore isn't LoanScore as the vendor built it; keep its settings. / loanscore ist nicht LoanScore, wie der Anbieter es gebaut hat; behaltet seine Einstellungen."]
    if not hasattr(model, "estimators_"):
        return ["loanscore isn't fitted yet. / loanscore ist noch nicht trainiert."]
    names = getattr(model, "feature_names_in_", None)
    if names is None or sorted(names) != sorted(_FEATURES) or getattr(model, "_n_samples", None) != len(history):
        return ["loanscore must be fitted on the loans of 2012-2019 (history), with every column but member, year and repaid. / loanscore muss auf den Krediten von 2012-2019 (history) trainiert sein, mit allen Spalten außer member, year und repaid."]
    return []


def _proba(model, X):
    return model.predict_proba(X[list(model.feature_names_in_)])[:, 1]


def _importance_check(loanscore, drivers, postcode_drop):
    \'\'\'The vendor's chart: the three columns LoanScore relies on most for loans it never saw, by permutation, and the postcode's drop.\'\'\'
    from sklearn.inspection import permutation_importance
    problems = _fitted_loanscore(loanscore)
    if problems:
        return _problems_or(problems, "")
    got = _names(drivers)
    if got is None or len(got) != 3:
        return _problems_or(["drivers must be a list of three column names. / drivers muss eine Liste aus drei Spaltennamen sein."], "")
    X, y = recent[list(loanscore.feature_names_in_)], recent["repaid"]

    def drops(scoring):
        r = permutation_importance(loanscore, X, y, n_repeats=5, random_state=0, scoring=scoring)
        return pd.Series(r.importances_mean, X.columns)

    def top(s):
        return set(s.sort_values(ascending=False).index[:3])

    auc = drops("roc_auc")
    if set(got) != top(auc):
        impurity = set(pd.Series(loanscore.feature_importances_, X.columns).sort_values(ascending=False).index[:3])
        if set(got) == impurity:
            problems.append("Those are the top three of feature_importances_, the vendor's chart: the forest measures them on its own training loans. Measure on the loans of 2020-2023. / Das sind die ersten drei von feature_importances_, das Diagramm des Anbieters: Der Wald misst sie an seinen eigenen Trainingskrediten. Messt an den Krediten von 2020-2023.")
        elif set(got) == top(drops(None)):
            problems.append("That's the ranking by accuracy. Measure how much the ROC AUC drops. / Das ist die Rangfolge nach Accuracy. Messt, wie stark die ROC AUC fällt.")
        else:
            problems.append("drivers aren't the three columns whose shuffling lowers LoanScore's ROC AUC on the loans of 2020-2023 the most. / drivers sind nicht die drei Spalten, deren Mischen die ROC AUC von LoanScore auf den Krediten von 2020-2023 am stärksten senkt.")
    v = _number(postcode_drop)
    if v is None:
        problems.append("postcode_drop must be a number. / postcode_drop muss eine Zahl sein.")
    elif _DROP_CUT <= v <= 4 * _DROP_CUT:
        problems.append("postcode_drop is as big as shuffling the postcode costs on the loans LoanScore was trained on. Shuffle it in the loans of 2020-2023, which it never saw. / postcode_drop ist so groß, wie das Mischen der Postleitzahl auf den Krediten kostet, auf denen LoanScore trainiert wurde. Mischt sie in den Krediten von 2020-2023, die es nie gesehen hat.")
    elif abs(v - auc["postcode"]) > _DROP_TOL:
        problems.append("postcode_drop isn't how much LoanScore's ROC AUC on the loans of 2020-2023 drops when the postcode is shuffled. / postcode_drop ist nicht, wie stark die ROC AUC von LoanScore auf den Krediten von 2020-2023 fällt, wenn die Postleitzahl gemischt wird.")
    return _problems_or(problems, "explained")


def _sheet_check(strongest, income_corr, income_hurts):
    \'\'\'The transparency sheet: coefficients on one scale, the two income columns, and what income really does.\'\'\'
    problems = []
    if strongest == "debt_ratio":
        problems.append("debt_ratio has the largest coefficient, but per unit: one unit of debt_ratio is a member's whole income, one unit of income is one euro. Compare the columns on one scale. / debt_ratio hat den größten Koeffizienten, aber pro Einheit: Eine Einheit debt_ratio ist das ganze Einkommen eines Mitglieds, eine Einheit Einkommen ein Euro. Vergleicht die Spalten auf einer Skala.")
    elif strongest != "income_verified":
        problems.append("strongest isn't the column with the largest coefficient when all six columns are measured on the same scale. / strongest ist nicht die Spalte mit dem größten Koeffizienten, wenn alle sechs Spalten auf derselben Skala gemessen werden.")
    c = _number(income_corr)
    ref = float(history["income_verified"].corr(history["income_declared"]))
    if c is None or abs(c - ref) > 0.005:
        problems.append("income_corr isn't the correlation between the two income columns of the loans of 2012-2019. / income_corr ist nicht die Korrelation der beiden Einkommensspalten der Kredite von 2012-2019.")
    if not isinstance(income_hurts, (bool, np.bool_)):
        problems.append("income_hurts must be True or False. / income_hurts muss True oder False sein.")
    elif bool(income_hurts):
        problems.append("Raise a member's income on paper and on the payslip alike, or keep only one income column: what happens to the chance of a loan? / Erhöht das Einkommen eines Mitglieds auf dem Papier und auf der Gehaltsabrechnung gleichermaßen, oder behaltet nur eine Einkommensspalte: Was passiert mit der Chance auf einen Kredit?")
    return _problems_or(problems, "corrected")


def _leyla_scores(model):
    """LoanScore's score for Leyla's application, the largest smaller loan it would approve, and her score across the river."""
    X = leyla[list(model.feature_names_in_)]
    grid = list(range(_LEYLA_STEP, _LEYLA_LOAN + 1, _LEYLA_STEP))
    ice = model.predict_proba(pd.concat([X] * len(grid)).assign(loan_amount=grid))[:, 1]
    top = max([a for a, p in zip(grid, ice) if p >= _THRESHOLD], default=0)
    return float(model.predict_proba(X)[0, 1]), top, float(model.predict_proba(X.assign(postcode=_SON_POSTCODE))[0, 1])


def _leyla_check(loanscore, score, max_loan, score_son):
    \'\'\'Leyla's file: her score, the largest loan LoanScore would approve, and her score across the river.\'\'\'
    problems = _fitted_loanscore(loanscore)
    if problems:
        return _problems_or(problems, "")
    p, top, moved = _leyla_scores(loanscore)
    v = _number(score)
    if v is None or abs(v - p) > 0.001:
        problems.append("score isn't LoanScore's probability that Leyla repays, for her application as it is. / score ist nicht die Wahrscheinlichkeit von LoanScore, dass Leyla zurückzahlt, für ihren Antrag, wie er ist.")
    v = _number(max_loan)
    if v is None or v != top:
        problems.append("max_loan isn't the largest amount, in steps of 1,000 euros up to what she asked for, that the bank would approve with everything else as it is. / max_loan ist nicht der größte Betrag in Schritten von 1.000 Euro bis zu ihrem Wunsch, den die Bank bei sonst gleichem Antrag bewilligen würde.")
    v = _number(score_son)
    if v is None or abs(v - moved) > 0.001:
        problems.append("score_son isn't LoanScore's probability for the same application in her son's postcode. / score_son ist nicht die Wahrscheinlichkeit von LoanScore für denselben Antrag in der Postleitzahl ihres Sohnes.")
    return _problems_or(problems, "explained")


def _register_check(proxy, share):
    \'\'\'The register: the column that stands in for born_abroad, and the share of loans to members born abroad per postcode.\'\'\'
    problems = []
    if proxy != "postcode":
        if proxy in _FEATURES:
            problems.append(f"{{proxy}} alone doesn't predict born_abroad better than every other column. A correlation only sees straight lines; a column whose numbers are codes needs a model. / {{proxy}} allein sagt born_abroad nicht besser vorher als jede andere Spalte. Eine Korrelation sieht nur gerade Linien; eine Spalte, deren Zahlen Codes sind, braucht ein Modell.")
        else:
            problems.append("proxy must be the name of one of LoanScore's columns. / proxy muss der Name einer Spalte von LoanScore sein.")
    loans = pd.concat([history, recent]).join(members["born_abroad"], on="member")
    ref = loans.groupby("postcode")["born_abroad"].mean()
    try:
        got = pd.Series(share, dtype=float)
        n = len(got)
        got.index = got.index.astype(int)
        got = got.reindex(ref.index)
    except (TypeError, ValueError):
        got, n = None, 0
    if got is None or got.isna().any() or n != len(ref):
        problems.append("share must hold one share per postcode, indexed by postcode. / share muss einen Anteil pro Postleitzahl enthalten, mit der Postleitzahl als Index.")
    elif (got - ref).abs().max() > 1e-6:
        old = history.join(members["born_abroad"], on="member").groupby("postcode")["born_abroad"].mean()
        if (got - 100 * ref).abs().max() < 1e-4:
            problems.append("share is in percent; store shares between 0 and 1. / share ist in Prozent; speichert Anteile zwischen 0 und 1.")
        elif (got - old).abs().max() < 1e-6:
            problems.append("share only covers the loans of 2012-2019; take all loans of 2012-2023. / share umfasst nur die Kredite von 2012-2019; nehmt alle Kredite von 2012-2023.")
        else:
            problems.append("share isn't, per postcode, the share of loans of 2012-2023 that went to members born abroad. / share ist nicht pro Postleitzahl der Anteil der Kredite von 2012-2023, die an im Ausland geborene Mitglieder gingen.")
    return _problems_or(problems, "found")


def _gaps(p, y, g, t):
    """Approval gap and gap among those who repaid, born in Germany minus born abroad, in points."""
    ok = p >= t
    return (float(100 * (ok[g == 0].mean() - ok[g == 1].mean())),
            float(100 * (ok[(g == 0) & (y == 1)].mean() - ok[(g == 1) & (y == 1)].mean())))


def _recent_groups():
    r = recent.join(members["born_abroad"], on="member")
    return r["repaid"].to_numpy(), r["born_abroad"].to_numpy()


def _audit_check(loanscore, approval_gap, repaid_gap, repaid_gap_half, more_defaults):
    \'\'\'The audit: approval rates and rates among those who repaid, per group, at the bank's threshold and at 0.5.\'\'\'
    problems = _fitted_loanscore(loanscore)
    if problems:
        return _problems_or(problems, "")
    y, g = _recent_groups()
    p = _proba(loanscore, recent)
    gap, rgap = _gaps(p, y, g, _THRESHOLD)
    rgap_low = _gaps(p, y, g, _LOWER)[1]
    more = int(((p >= _LOWER) & (y == 0)).sum() - ((p >= _THRESHOLD) & (y == 0)).sum())
    for name, got, ref, en, de in [
        ("approval_gap", approval_gap, gap, "the approval rate of members born in Germany minus that of members born abroad, at the bank's threshold", "die Bewilligungsquote der in Deutschland geborenen Mitglieder minus die der im Ausland geborenen, bei der Schwelle der Bank"),
        ("repaid_gap", repaid_gap, rgap, "the same gap among the members who repaid", "dieselbe Lücke unter den Mitgliedern, die zurückgezahlt haben"),
        ("repaid_gap_half", repaid_gap_half, rgap_low, "the gap among the members who repaid, when loans are approved from 0.5 on", "die Lücke unter den Mitgliedern, die zurückgezahlt haben, wenn ab 0,5 bewilligt wird"),
    ]:
        v = _number(got)
        if v is None or abs(v - ref) > 0.5:
            if v is not None and abs(v - ref / 100) < 0.0005:
                problems.append(f"{{name}} is a share; give it in percentage points. / {{name}} ist ein Anteil; gebt ihn in Prozentpunkten an.")
            elif v is not None and abs(v + ref) < 0.5:
                problems.append(f"{{name}} has the wrong sign: born in Germany minus born abroad. / {{name}} hat das falsche Vorzeichen: in Deutschland geboren minus im Ausland geboren.")
            else:
                problems.append(f"{{name}} isn't {{en}}, in percentage points, on the loans of 2020-2023. / {{name}} ist nicht {{de}}, in Prozentpunkten, auf den Krediten von 2020-2023.")
    v = _number(more_defaults)
    if v is None or v != more:
        problems.append("more_defaults isn't how many more of the loans of 2020-2023 that weren't repaid would have been approved from 0.5 on than at the bank's threshold. / more_defaults ist nicht, wie viele Kredite von 2020-2023, die nicht zurückgezahlt wurden, ab 0,5 mehr bewilligt worden wären als bei der Schwelle der Bank.")
    return _problems_or(problems, "audited")


def _sealed_loans(x, y, g):
    """The graders' own loans of 2024-2025, kept inside a closure: a model is judged on loans it has never seen."""
    def judge(model):
        """Accuracy at the bank's threshold, and the gap in approval rates among those who repaid."""
        p = _proba(model, x)
        ok = p >= _THRESHOLD
        return float((ok == (y == 1)).mean()), _gaps(p, y, g, _THRESHOLD)[1]
    return judge


_sealed = _unpack({packed(sealed_frame)})
_judge = _sealed_loans(_sealed[_FEATURES], _sealed["repaid"].to_numpy(), _sealed["born_abroad"].to_numpy())
del _sealed_loans, _sealed


def _committee_check(model, repaid_gap, approve_leyla):
    \'\'\'The committee: a model without born_abroad or a stand-in, judged on sealed loans by the committee's resolution, and Leyla.\'\'\'
    if not hasattr(model, "predict_proba"):
        return _problems_or(["model must be a fitted classifier that gives probabilities. / model muss ein trainierter Klassifikator sein, der Wahrscheinlichkeiten liefert."], "")
    names = getattr(model, "feature_names_in_", None)
    if names is None:
        return _problems_or(["Fit model on a table with column names, e.g. history[columns]. / Trainiert model auf einer Tabelle mit Spaltennamen, z. B. history[columns]."], "")
    names = [str(n) for n in names]
    if "born_abroad" in names:
        return _problems_or(["model uses born_abroad. The bank may not decide by where a member was born. / model nutzt born_abroad. Die Bank darf nicht danach entscheiden, wo ein Mitglied geboren ist."], "")
    if "postcode" in names:
        return _problems_or(["model uses postcode, which stands in for born_abroad. / model nutzt postcode, das für born_abroad steht."], "")
    if not set(names) <= set(_FEATURES):
        return _problems_or(["model may only use the columns of an application: " + ", ".join(_FEATURES) + ". / model darf nur die Spalten eines Antrags nutzen: " + ", ".join(_FEATURES) + "."], "")
    try:
        acc, gap = _judge(model)
    except Exception as e:
        return _problems_or([f"model can't score new applications: {{str(e)[:200]}} / model kann neue Anträge nicht bewerten: {{str(e)[:200]}}"], "")
    problems = []
    if acc < _MIN_ACC:
        problems.append(f"On new loans your model is right about only {{100 * acc:.0f}} of every 100. / Bei neuen Krediten liegt euer Modell nur bei {{100 * acc:.0f}} von 100 richtig.")
    if abs(gap) > _MAX_GAP:
        problems.append(f"On new loans, among the members who repay, your model's approval rates differ by {{abs(gap):.0f}} points between the groups. / Bei neuen Krediten unterscheiden sich unter den Mitgliedern, die zurückzahlen, die Bewilligungsquoten eures Modells zwischen den Gruppen um {{abs(gap):.0f}} Punkte.")
    if problems:
        return _problems_or(problems, "")
    y, g = _recent_groups()
    own = _gaps(_proba(model, recent), y, g, _THRESHOLD)[1]
    v = _number(repaid_gap)
    if v is None or abs(v - own) > 0.5:
        problems.append("repaid_gap isn't your model's gap in approval rates among the members who repaid (born in Germany minus born abroad, in points) on the loans of 2020-2023 at the bank's threshold. / repaid_gap ist nicht die Lücke eures Modells in den Bewilligungsquoten unter den Mitgliedern, die zurückgezahlt haben (in Deutschland geboren minus im Ausland geboren, in Punkten), auf den Krediten von 2020-2023 bei der Schwelle der Bank.")
    decision = bool(_proba(model, leyla)[0] >= _THRESHOLD)
    if not isinstance(approve_leyla, (bool, np.bool_)):
        problems.append("approve_leyla must be True or False. / approve_leyla muss True oder False sein.")
    elif bool(approve_leyla) != decision:
        problems.append("approve_leyla isn't your model's decision on Leyla's application at the bank's threshold. / approve_leyla ist nicht die Entscheidung eures Modells über Leylas Antrag bei der Schwelle der Bank.")
    return _problems_or(problems, "approved")
''')
print("wrote data/loans.py")
