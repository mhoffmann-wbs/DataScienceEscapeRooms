# Generates the data files of The Miracle Spa. Not bundled with the site.
# Every dataset is drawn from a fixed seed, so the files come out the same on every run. The graders'
# reference values are computed here and written into the data files' _..._check functions; the
# reference solutions in solutions.json must agree with them (the room tests run them).
# Needs numpy, pandas and scipy (any recent Python with them works). Run from this folder:
#   python3 generate_data.py
import numpy as np
import pandas as pd
from scipy import stats


def wrap(values, per_line, fmt=repr):
    """A Python list literal, wrapped."""
    values = [fmt(v) for v in values]
    lines = [", ".join(values[i:i + per_line]) for i in range(0, len(values), per_line)]
    return "[\n    " + ",\n    ".join(lines) + ",\n]"


def chars(values, per_line=80):
    """A string of single characters, wrapped (compact for long lists of one-letter codes)."""
    s = "".join(values)
    return "(\n" + "\n".join(f'    "{s[i:i + per_line]}"' for i in range(0, len(s), per_line)) + "\n)"


def num(v):
    return repr(round(float(v), 1))


# Shared by every grader: bilingual messages, number checks.
COMMON = '''
def _is_num(v):
    from numbers import Real
    return isinstance(v, Real) and not isinstance(v, bool) and v == v


def _is_bool(v):
    return isinstance(v, (bool, np.bool_))


def _verdict(problems):
    for p in problems:
        print(p)
    return "approved" if not problems else "rejected"
'''

# --- The pump room poster: confounding by age --------------------------------------------------
# Guests over 60 are prescribed the drinking cure and drink much more; younger guests have more
# headaches. Within an age band, the water makes no difference.
rng = np.random.default_rng(188)
n = 640
band = rng.choice([0, 1, 2], n, p=[0.25, 0.33, 0.42])
age = np.where(band == 0, rng.integers(22, 40, n), np.where(band == 1, rng.integers(40, 60, n), rng.integers(60, 84, n)))
litres = np.clip(np.where(band == 0, rng.normal(0.6, 0.3, n), np.where(band == 1, rng.normal(0.8, 0.35, n), rng.normal(1.4, 0.35, n))), 0.1, 2.6).round(1)
sex = rng.choice(["f", "m"], n, p=[0.6, 0.4])
lam = np.where(band == 0, 6.2, np.where(band == 1, 4.6, 2.5)) * np.where(sex == "f", 1.15, 0.8)
days = rng.poisson(lam)
guests = pd.DataFrame({"guest": [f"K{1001 + i}" for i in range(n)], "age": age, "sex": sex, "litres": litres, "headache_days": days})

heavy = guests.litres >= 1
old = guests.age >= 60
old_heavy = old[heavy].mean()
old_light = old[~heavy].mean()
pooled_diff = guests[heavy].headache_days.mean() - guests[~heavy].headache_days.mean()
poster_pct = 1 - guests[heavy].headache_days.mean() / guests[~heavy].headache_days.mean()
bands = pd.cut(guests.age, [0, 39, 59, 200])
by_band = guests.groupby([bands, heavy], observed=True).headache_days.mean().unstack()
band_diffs = (by_band[True] - by_band[False]).tolist()
size_all = bands.value_counts().sort_index().to_numpy()
size_heavy = bands[heavy].value_counts().sort_index().to_numpy()
adj_all = float(np.dot(band_diffs, size_all) / size_all.sum())
adj_heavy = float(np.dot(band_diffs, size_heavy) / size_heavy.sum())
adj_mean = float(np.mean(band_diffs))
by_sex = guests.groupby([guests.sex, heavy]).headache_days.mean().unstack()
sex_diffs = (by_sex[True] - by_sex[False]).tolist()
print("poster", round(poster_pct, 4), round(old_heavy, 4), round(old_light, 4), round(pooled_diff, 4), [round(d, 4) for d in band_diffs], round(adj_all, 4), round(adj_heavy, 4), sex_diffs)
assert abs(round(poster_pct * 100) - 40) == 0 and round(old_heavy * 100) == 71

with open("data/pump_room.py", "w") as f:
    f.write(f'''# The pump room: every guest of the 2025 season, one row each. Loaded before your code runs.
# guest: the guest card's number; age; sex ("f" or "m"); litres: how much Elisa water the guest
# drank a day on average, counted from the pump room's cup tokens; headache_days: days with a
# headache during the three-week stay, from the guest's diary.
import numpy as np
import pandas as pd

guests = pd.DataFrame({{
    "guest": [f"K{{1001 + i}}" for i in range({n})],
    "age": {wrap(age.tolist(), 20)},
    "sex": list{chars(sex.tolist())},
    "litres": {wrap(litres.tolist(), 16)},
    "headache_days": {wrap(days.tolist(), 24)},
}})
{COMMON}

def _poster_check(old_heavy, old_light, pooled_diff, band_diffs, adjusted_diff, confounded):
    """The pump room poster: who drinks a lot, the pooled difference, the difference within the doctor's age bands."""
    problems = []
    if not (_is_num(old_heavy) and _is_num(old_light)):
        problems.append("old_heavy and old_light must be numbers. / old_heavy und old_light müssen Zahlen sein.")
    elif old_heavy > 1 or old_light > 1:
        problems.append("old_heavy and old_light are shares between 0 and 1, not percentages. / old_heavy und old_light sind Anteile zwischen 0 und 1, keine Prozente.")
    elif abs(old_heavy - {old_heavy:.6f}) > 0.002 or abs(old_light - {old_light:.6f}) > 0.002:
        problems.append("old_heavy or old_light is off: the share of guests aged 60 or older among those who drink at least a litre a day, and among the others. / old_heavy oder old_light stimmt nicht: der Anteil der Gäste ab 60 unter denen, die mindestens einen Liter am Tag trinken, und unter den anderen.")
    if not _is_num(pooled_diff) or abs(pooled_diff - {pooled_diff:.6f}) > 0.01:
        problems.append("pooled_diff is off: the mean headache days of guests drinking at least 1 litre a day minus that of the others, over all guests. / pooled_diff stimmt nicht: die mittleren Kopfschmerztage der Gäste mit mindestens 1 Liter am Tag minus die der anderen, über alle Gäste.")
    try:
        diffs = [float(d) for d in band_diffs]
    except Exception:
        diffs = None
    if diffs is None or len(diffs) != 3:
        problems.append("band_diffs should be a list of three numbers, one per age band, youngest first. / band_diffs soll eine Liste aus drei Zahlen sein, eine pro Altersgruppe, die jüngste zuerst.")
    elif any(abs(a - b) > 0.01 for a, b in zip(diffs, {[round(d, 6) for d in band_diffs]})):
        if all(abs(a + b) <= 0.01 for a, b in zip(diffs, {[round(d, 6) for d in band_diffs]})):
            problems.append("band_diffs has the wrong sign: heavy drinkers minus the others, like pooled_diff. / band_diffs hat das falsche Vorzeichen: Viel-Trinker minus die anderen, wie pooled_diff.")
        else:
            problems.append("band_diffs is off: within each age band, the mean headache days of guests drinking at least 1 litre a day minus that of the others, youngest band first. Check where the bands start and end. / band_diffs stimmt nicht: innerhalb jeder Altersgruppe die mittleren Kopfschmerztage der Gäste mit mindestens 1 Liter am Tag minus die der anderen, die jüngste Gruppe zuerst. Prüft, wo die Gruppen anfangen und enden.")
    if not _is_num(adjusted_diff):
        problems.append("adjusted_diff must be a number. / adjusted_diff muss eine Zahl sein.")
    elif min(abs(adjusted_diff - {adj_all:.6f}), abs(adjusted_diff - {adj_heavy:.6f})) > 0.005:
        if abs(adjusted_diff - {adj_mean:.6f}) <= 0.005:
            problems.append("adjusted_diff is the plain mean of the three bands. Weight each band by how many guests it has. / adjusted_diff ist der einfache Mittelwert der drei Gruppen. Gewichtet jede Gruppe mit der Zahl ihrer Gäste.")
        else:
            problems.append("adjusted_diff is off: the band differences, averaged with each band weighted by its number of guests. / adjusted_diff stimmt nicht: die Differenzen der Gruppen, gemittelt, jede Gruppe gewichtet mit der Zahl ihrer Gäste.")
    if not _is_bool(confounded):
        problems.append("confounded should be True or False. / confounded soll True oder False sein.")
    elif not confounded:
        problems.append("confounded is off: does the difference survive once you compare guests of the same age? / confounded stimmt nicht: Bleibt der Unterschied, wenn ihr Gäste gleichen Alters vergleicht?")
    return _verdict(problems)
''')

# --- The testimonial wall and the follow-up survey: survivorship and selection bias --------------
rng = np.random.default_rng(138)
n = 520
start = pd.Timestamp("2025-01-06") + pd.to_timedelta(rng.integers(0, 300, n), unit="D")
completed = rng.random(n) < 0.66
nights = np.where(completed, np.where(rng.random(n) < 0.85, 21, rng.integers(22, 29, n)), rng.integers(3, 21, n))
better = np.where(completed, rng.random(n) < 0.92, rng.random(n) < 0.16)
answered = np.where(better, rng.random(n) < 0.55, rng.random(n) < 0.12)
fewer = np.where(better, rng.random(n) < 0.80, rng.random(n) < 0.30)
check_out = start + pd.to_timedelta(nights, unit="D")
ids = [f"G{2001 + i}" for i in range(n)]
stays = pd.DataFrame({"guest": ids, "check_in": start.strftime("%Y-%m-%d"), "check_out": check_out.strftime("%Y-%m-%d"), "better": np.where(better, "yes", "no")})
replies = pd.DataFrame({"guest": np.array(ids)[answered], "fewer_headaches": np.where(fewer[answered], "yes", "no")})
replies = replies.sample(frac=1, random_state=4).reset_index(drop=True)

nights_c = (pd.to_datetime(stays.check_out) - pd.to_datetime(stays.check_in)).dt.days
full = nights_c >= 21
b = stays.better == "yes"
plaque_share = b[full].mean()
true_share = b.mean()
left_early = int((~full).sum())
early_share = b[~full].mean()
brochure_share = (replies.fewer_headaches == "yes").mean()
merged = stays.merge(replies, on="guest", how="left")
answered_s = merged.fewer_headaches.notna()
rate_better = answered_s[b].mean()
rate_not = answered_s[~b].mean()
share_by_card = merged[answered_s].groupby("better").fewer_headaches.apply(lambda s: (s == "yes").mean())
weights = merged.better.value_counts(normalize=True)
corrected_share = float((share_by_card * weights).sum())
print("wall", round(plaque_share, 4), round(true_share, 4), left_early, round(early_share, 4), "survey", round(brochure_share, 4), round(rate_better, 4), round(rate_not, 4), share_by_card.round(4).to_dict(), round(corrected_share, 4), len(replies))
assert round(plaque_share * 100) == 92 and round(brochure_share * 100) == 75

with open("data/guestbook.py", "w") as f:
    f.write(f'''# The front desk: every guest who checked in during the 2025 season, and the replies to the spa's
# follow-up survey. Loaded before your code runs.
# stays: guest, check_in and check_out (dates as text, YYYY-MM-DD), better: what the guest ticked
# on the departure card at the front desk, "I feel better than when I arrived" ("yes" or "no").
# replies: one row per guest who sent the survey back six months later; fewer_headaches: "yes" if
# the guest has fewer headaches than before the stay, "no" if not.
import numpy as np
import pandas as pd

stays = pd.DataFrame({{
    "guest": [f"G{{2001 + i}}" for i in range({n})],
    "check_in": {wrap(stays.check_in.tolist(), 8)},
    "check_out": {wrap(stays.check_out.tolist(), 8)},
    "better": ["yes" if c == "y" else "no" for c in {chars(["y" if v else "n" for v in better])}],
}})

replies = pd.DataFrame({{
    "guest": {wrap(replies.guest.tolist(), 10)},
    "fewer_headaches": ["yes" if c == "y" else "no" for c in {chars(["y" if v == "yes" else "n" for v in replies.fewer_headaches])}],
}})
{COMMON}

def _wall_check(plaque_share, true_share, left_early):
    """The testimonial wall: the plaque's share reproduced, the share among everyone who checked in."""
    problems = []
    for name, v in (("plaque_share", plaque_share), ("true_share", true_share)):
        if not _is_num(v):
            problems.append(f"{{name}} must be a number. / {{name}} muss eine Zahl sein.")
        elif v > 1:
            problems.append(f"{{name}} is a share between 0 and 1, not a percentage. / {{name}} ist ein Anteil zwischen 0 und 1, keine Prozentzahl.")
    if not problems:
        if abs(plaque_share - {plaque_share:.6f}) > 0.001:
            if abs(plaque_share - {true_share:.6f}) <= 0.001:
                problems.append("plaque_share is the share among all guests, and that's not 92 %. Which guests does the plaque count? / plaque_share ist der Anteil unter allen Gästen, und das sind nicht 92 %. Welche Gäste zählt die Tafel?")
            else:
                problems.append("plaque_share is off: find the group of guests in which exactly the plaque's share felt better. / plaque_share stimmt nicht: Findet die Gruppe von Gästen, in der genau der Anteil der Tafel sich besser fühlte.")
        if abs(true_share - {true_share:.6f}) > 0.001:
            problems.append("true_share is off: the share of everyone who checked in who ticked yes on the departure card. / true_share stimmt nicht: der Anteil aller Gäste, die eingecheckt haben, die auf der Abreisekarte Ja angekreuzt haben.")
    if not _is_num(left_early) or int(left_early) != {left_early}:
        problems.append("left_early is off: how many guests left before a full cure was over? / left_early stimmt nicht: Wie viele Gäste sind abgereist, bevor eine volle Kur vorbei war?")
    return _verdict(problems)


def _survey_check(brochure_share, rate_better, rate_not_better, corrected_share):
    """The follow-up survey: the brochure's share, who answered, and the share reweighted to every guest."""
    problems = []
    vals = (("brochure_share", brochure_share), ("rate_better", rate_better), ("rate_not_better", rate_not_better), ("corrected_share", corrected_share))
    for name, v in vals:
        if not _is_num(v):
            problems.append(f"{{name}} must be a number. / {{name}} muss eine Zahl sein.")
        elif v > 1:
            problems.append(f"{{name}} is a share between 0 and 1, not a percentage. / {{name}} ist ein Anteil zwischen 0 und 1, keine Prozentzahl.")
    if problems:
        return _verdict(problems)
    if abs(brochure_share - {brochure_share:.6f}) > 0.001:
        problems.append("brochure_share is off: the share of the replies that say fewer headaches. / brochure_share stimmt nicht: der Anteil der Antworten, die weniger Kopfschmerzen sagen.")
    if abs(rate_better - {rate_better:.6f}) > 0.001 or abs(rate_not_better - {rate_not:.6f}) > 0.001:
        problems.append("rate_better or rate_not_better is off: of the guests who ticked yes (no) on the departure card, the share who sent the survey back. / rate_better oder rate_not_better stimmt nicht: von den Gästen, die auf der Abreisekarte Ja (Nein) angekreuzt haben, der Anteil, der den Fragebogen zurückgeschickt hat.")
    if abs(corrected_share - {corrected_share:.6f}) > 0.002:
        if abs(corrected_share - {brochure_share:.6f}) <= 0.002:
            problems.append("corrected_share is still the brochure's share. Weight the replies so that each departure card group counts as much as it does among all guests. / corrected_share ist noch der Anteil der Broschüre. Gewichtet die Antworten so, dass jede Gruppe der Abreisekarte so viel zählt wie unter allen Gästen.")
        else:
            problems.append("corrected_share is off: within each group of the departure card, the share of replies with fewer headaches, weighted by that group's share of all guests. / corrected_share stimmt nicht: innerhalb jeder Gruppe der Abreisekarte der Anteil der Antworten mit weniger Kopfschmerzen, gewichtet mit dem Anteil der Gruppe an allen Gästen.")
    return _verdict(problems)
''')

# --- The doctor's study: regression to the mean, with the cancelled cures as a control group ----
rng = np.random.default_rng(20)
n = 360
lam = rng.gamma(4, 1.25, n)
months = rng.poisson(lam[:, None], (n, 12))
booked = months.max(axis=1)
worst = months.argmax(axis=1)
usual = np.array([np.delete(months[i], worst[i]).mean() for i in range(n)]).round(1)
after = rng.poisson(lam)
cancelled = np.arange(n) < 64
closure = pd.date_range("2025-02-03", "2025-03-30")
open_days = pd.date_range("2025-01-06", "2025-10-27").difference(closure)
cure_start = np.where(cancelled, rng.choice(closure, n), rng.choice(open_days, n))
cure_start = pd.to_datetime(cure_start)
order = rng.permutation(n)
diaries = pd.DataFrame({"guest": [f"P{301 + i}" for i in range(n)], "cure_start": cure_start[order].strftime("%Y-%m-%d"),
                        "usual": usual[order], "booked": booked[order], "after": after[order]})
canc = pd.to_datetime(diaries.cure_start).between("2025-02-03", "2025-03-30")
cure = diaries[~canc]
ctrl = diaries[canc]
cure_drop = (cure.booked - cure.after).mean()
cancelled_drop = (ctrl.booked - ctrl.after).mean()
effect = cure_drop - cancelled_drop
p_welch = stats.ttest_ind(cure.booked - cure.after, ctrl.booked - ctrl.after, equal_var=False).pvalue
p_student = stats.ttest_ind(cure.booked - cure.after, ctrl.booked - ctrl.after).pvalue
p_after = stats.ttest_ind(cure.after, ctrl.after, equal_var=False).pvalue
usual_cure = cure.usual.mean()
ctrl_pct = 1 - ctrl.after.mean() / ctrl.booked.mean()
print("diaries", round(cure.booked.mean(), 3), round(cure.after.mean(), 3), round(usual_cure, 3), round(cure_drop, 4), round(cancelled_drop, 4), round(effect, 4), round(p_welch, 4), round(p_student, 4), round(ctrl_pct, 4), len(ctrl))
assert len(ctrl) == 64

with open("data/diaries.py", "w") as f:
    f.write(f'''# Dr. Albrecht's study: the headache diaries of every guest who booked a cure in 2025. Loaded
# before your code runs. guest; cure_start: the day the cure was booked to start (YYYY-MM-DD);
# usual: headache days in an average month of the year before booking, from the family doctor's
# records; booked: headache days in the month the guest booked; after: headache days in the third
# month after cure_start.
import numpy as np
import pandas as pd

diaries = pd.DataFrame({{
    "guest": [f"P{{301 + i}}" for i in range({n})],
    "cure_start": {wrap(diaries.cure_start.tolist(), 8)},
    "usual": {wrap(diaries.usual.tolist(), 16)},
    "booked": {wrap(diaries.booked.tolist(), 24)},
    "after": {wrap(diaries.after.tolist(), 24)},
}})
{COMMON}

def _diaries_check(usual, cure_drop, cancelled_drop, effect, p_value, water_works):
    """The doctor's study: the usual month, the drop with and without a cure, the difference and its test."""
    problems = []
    if not _is_num(usual) or abs(usual - {usual_cure:.6f}) > 0.01:
        problems.append("usual is off: the mean of usual over the guests who had their cure. / usual stimmt nicht: der Mittelwert von usual über die Gäste, die ihre Kur hatten.")
    drops_ok = _is_num(cure_drop) and _is_num(cancelled_drop)
    if not drops_ok:
        problems.append("cure_drop and cancelled_drop must be numbers. / cure_drop und cancelled_drop müssen Zahlen sein.")
    elif abs(cure_drop - {cure_drop:.6f}) > 0.01 or abs(cancelled_drop - {cancelled_drop:.6f}) > 0.01:
        if abs(cure_drop - {(diaries.booked - diaries.after).mean():.6f}) <= 0.01:
            problems.append("cure_drop counts every guest. Some cures never took place. / cure_drop zählt alle Gäste. Manche Kuren haben nie stattgefunden.")
        else:
            problems.append("cure_drop or cancelled_drop is off: the mean of booked minus after, for the guests who had their cure and for those whose cure was cancelled. / cure_drop oder cancelled_drop stimmt nicht: der Mittelwert von booked minus after, für die Gäste mit Kur und für die, deren Kur ausfiel.")
    if not _is_num(effect) or abs(effect - {effect:.6f}) > 0.01:
        problems.append("effect is off: how much more the headache days fell with a cure than without one. / effect stimmt nicht: um wie viel mehr die Kopfschmerztage mit Kur fielen als ohne.")
    if not _is_num(p_value) or min(abs(p_value - {p_welch:.6f}), abs(p_value - {p_student:.6f})) > 0.005:
        if _is_num(p_value) and abs(p_value - {p_after:.6f}) <= 0.005:
            problems.append("That p-value compares the after months only. Compare the drops, so every guest is measured against their own booking month. / Dieser p-Wert vergleicht nur die Monate danach. Vergleicht die Rückgänge, damit jeder Gast an seinem eigenen Buchungsmonat gemessen wird.")
        else:
            problems.append("p_value is off: a two-sample t-test of the drops (booked minus after) of guests with a cure against those without. / p_value stimmt nicht: ein Zweistichproben-t-Test der Rückgänge (booked minus after) der Gäste mit Kur gegen die ohne.")
    if not _is_bool(water_works):
        problems.append("water_works should be True or False. / water_works soll True oder False sein.")
    elif water_works:
        problems.append("water_works is off: did the guests without a cure do any worse? / water_works stimmt nicht: Ging es den Gästen ohne Kur schlechter?")
    return _verdict(problems)
''')

# --- The spa's lab: one study, twenty complaints ------------------------------------------------
COMPLAINTS = ["back_pain", "headache", "sleep", "fatigue", "digestion", "joint_pain", "mood", "skin", "appetite", "dizziness",
              "neck_pain", "concentration", "heartburn", "cold_feet", "restlessness", "muscle_cramps", "nausea", "tinnitus", "breathing", "itching"]
rng = np.random.default_rng(66)
n = 120
base = rng.uniform(2, 6, len(COMPLAINTS))
scores = {c: np.clip(np.round(rng.normal(base[i], 2.0, n)), 0, 10).astype(int) for i, c in enumerate(COMPLAINTS)}
study = pd.DataFrame(scores)
study.insert(0, "water", np.where(np.arange(n) % 2 == 0, "elisa", "tap"))
study.insert(0, "guest", [f"L{101 + i}" for i in range(n)])
e, t = study[study.water == "elisa"], study[study.water == "tap"]
p_w = {c: float(stats.ttest_ind(e[c], t[c], equal_var=False).pvalue) for c in COMPLAINTS}
p_s = {c: float(stats.ttest_ind(e[c], t[c]).pvalue) for c in COMPLAINTS}
n_raw = sum(p < 0.05 for p in p_w.values())
n_corr = sum(p < 0.05 / 20 for p in p_w.values())
adj_head = min(1.0, p_w["headache"] * 20)
print("lab", round(p_w["headache"], 5), n_raw, n_corr, round(adj_head, 4), {c: round(p, 4) for c, p in p_w.items() if p < 0.05}, round(p_w["back_pain"], 3))
assert n_raw == 3 and n_corr == 0 and round(adj_head * 100) == 73

with open("data/lab.py", "w") as f:
    f.write(f'''# The spa's lab: the 2025 study of Elisa water. Loaded before your code runs.
# 120 guests, drawn by lot into two halves: one drank Elisa water for three weeks, the other plain
# tap water, from identical bottles. At the end every guest rated 20 complaints from 0 (none) to
# 10 (very bad). study: guest, water ("elisa" or "tap"), then one column per complaint.
import numpy as np
import pandas as pd

study = pd.DataFrame({{
    "guest": [f"L{{101 + i}}" for i in range({n})],
    "water": ["elisa", "tap"] * {n // 2},
''' + "".join(f'    "{c}": list({chars([str(v) if v < 10 else "X" for v in study[c]], 60)}),\n' for c in COMPLAINTS) + f'''}})
for _c in study.columns[2:]:
    study[_c] = [10 if v == "X" else int(v) for v in study[_c]]
{COMMON}
_P_WELCH = {p_w!r}
_P_STUDENT = {p_s!r}


def _lab_check(p_values, n_raw, alpha_corrected, n_corrected, headache_adjusted):
    """The lab: twenty p-values, how many look significant, and how many survive the correction for twenty tests."""
    problems = []
    try:
        got = {{str(k): float(v) for k, v in dict(p_values).items()}}
    except Exception:
        got = None
    if got is None or set(got) != set(_P_WELCH):
        problems.append("p_values should hold one p-value per complaint, keyed by the complaint's column name (a dict or a Series). / p_values soll einen p-Wert pro Beschwerde enthalten, mit dem Spaltennamen der Beschwerde als Schlüssel (ein dict oder eine Series).")
    elif not (all(abs(got[c] - _P_WELCH[c]) < 1e-4 for c in got) or all(abs(got[c] - _P_STUDENT[c]) < 1e-4 for c in got)):
        problems.append("Some p-values are off: for each complaint, a two-sample t-test of the Elisa group against the tap water group, two-sided. / Einige p-Werte stimmen nicht: für jede Beschwerde ein Zweistichproben-t-Test der Elisa-Gruppe gegen die Leitungswasser-Gruppe, zweiseitig.")
    if not _is_num(n_raw) or int(n_raw) != {n_raw}:
        problems.append("n_raw is off: how many of the 20 p-values are below 0.05? / n_raw stimmt nicht: Wie viele der 20 p-Werte liegen unter 0,05?")
    if not _is_num(alpha_corrected) or abs(alpha_corrected - 0.0025) > 1e-9:
        problems.append("alpha_corrected is off: the level each single test must beat, so that the whole study keeps the registered false alarm rate. / alpha_corrected stimmt nicht: das Niveau, das jeder einzelne Test unterbieten muss, damit die ganze Studie die registrierte Fehlalarmrate einhält.")
    if not _is_num(n_corrected) or int(n_corrected) != {n_corr}:
        problems.append("n_corrected is off: how many p-values are below alpha_corrected? / n_corrected stimmt nicht: Wie viele p-Werte liegen unter alpha_corrected?")
    if not _is_num(headache_adjusted) or min(abs(headache_adjusted - {adj_head:.6f}), abs(headache_adjusted - {min(1.0, p_s['headache'] * 20):.6f})) > 0.001:
        problems.append("headache_adjusted is off: the headache p-value multiplied by the number of tests (at most 1). / headache_adjusted stimmt nicht: der p-Wert für Kopfschmerzen mal die Zahl der Tests (höchstens 1).")
    return _verdict(problems)
''')

# --- The spa administration: headache tablets in two towns, difference-in-differences ------------
rng = np.random.default_rng(20)
months = pd.period_range("2022-07", "2025-06", freq="M")
season = 1 + 0.12 * np.cos(2 * np.pi * (months.month.values - 1) / 12)
shock = np.where(months >= pd.Period("2024-07", "M"), -31.0, 0.0)
bru = (104 * season + shock + rng.normal(0, 3, 36)).round(1)
tal = (100 * season + shock + rng.normal(0, 3, 36)).round(1)
sales = pd.DataFrame({"month": list(months.strftime("%Y-%m")) * 2, "town": ["Brunnfeld"] * 36 + ["Talheim"] * 36, "packs": np.concatenate([bru, tal])})
s = sales.copy()
s["after"] = s.month >= "2024-07"
s = s[s.month >= "2023-07"]
m = s.groupby(["town", "after"]).packs.mean().unstack()
bc = (m.loc["Brunnfeld", True] / m.loc["Brunnfeld", False] - 1) * 100
tc = (m.loc["Talheim", True] / m.loc["Talheim", False] - 1) * 100
did = (m.loc["Brunnfeld", True] - m.loc["Brunnfeld", False]) - (m.loc["Talheim", True] - m.loc["Talheim", False])
s_all = sales.assign(after=sales.month >= "2024-07").groupby(["town", "after"]).packs.mean().unstack()
did_all = (s_all.loc["Brunnfeld", True] - s_all.loc["Brunnfeld", False]) - (s_all.loc["Talheim", True] - s_all.loc["Talheim", False])
print("towns", m.round(2).to_dict(), round(bc, 3), round(tc, 3), round(did, 4), "all months before:", round(did_all, 4))
assert round(bc) == -30 and round(tc) == -31

with open("data/pharmacies.py", "w") as f:
    f.write(f'''# The spa administration's file: packs of headache tablets sold per month by the pharmacies of
# Brunnfeld and of Talheim, per 1,000 residents, July 2022 to June 2025. Loaded before your code runs.
# sales: month ("YYYY-MM"), town, packs.
import numpy as np
import pandas as pd

sales = pd.DataFrame({{
    "month": [str(p) for p in pd.period_range("2022-07", "2025-06", freq="M")] * 2,
    "town": ["Brunnfeld"] * 36 + ["Talheim"] * 36,
    "packs": {wrap([num(v) for v in np.concatenate([bru, tal])], 12, str)},
}})
{COMMON}

def _towns_check(brunnfeld_change, talheim_change, did, water_works):
    """The two towns: the change in each town, in percent, and the difference in differences, in packs."""
    problems = []
    for name, v, ref in (("brunnfeld_change", brunnfeld_change, {bc:.6f}), ("talheim_change", talheim_change, {tc:.6f})):
        if not _is_num(v):
            problems.append(f"{{name}} must be a number. / {{name}} muss eine Zahl sein.")
        elif abs(v - ref / 100) < 0.001:
            problems.append(f"{{name}} should be in percent (like -12.5), not a share. / {{name}} soll in Prozent sein (wie -12.5), kein Anteil.")
        elif abs(v + ref) < 0.05:
            problems.append(f"{{name}} has the wrong sign: sales fell, so the change is negative. / {{name}} hat das falsche Vorzeichen: Die Verkäufe sind gefallen, die Änderung ist also negativ.")
        elif abs(v - ref) > 0.05:
            problems.append(f"{{name}} is off: the change of the mean monthly packs from the twelve months before the switch to the twelve months from it, in percent. / {{name}} stimmt nicht: die Änderung der mittleren Packungen pro Monat von den zwölf Monaten vor der Umstellung zu den zwölf Monaten ab ihr, in Prozent.")
    if not _is_num(did):
        problems.append("did must be a number. / did muss eine Zahl sein.")
    elif abs(did - {did:.6f}) > 0.02:
        if abs(did - {did_all:.6f}) <= 0.02:
            problems.append("did compares with all months before the switch. Take the twelve months before it. / did vergleicht mit allen Monaten vor der Umstellung. Nehmt die zwölf Monate davor.")
        else:
            problems.append("did is off: Brunnfeld's change in packs per month minus Talheim's change, both from the twelve months before the switch to the twelve months from it. / did stimmt nicht: Brunnfelds Änderung in Packungen pro Monat minus die Änderung in Talheim, beide von den zwölf Monaten vor der Umstellung zu den zwölf Monaten ab ihr.")
    if not _is_bool(water_works):
        problems.append("water_works should be True or False. / water_works soll True oder False sein.")
    elif water_works:
        problems.append("water_works is off: how does Brunnfeld's drop compare with the drop in a town without the water? / water_works stimmt nicht: Wie verhält sich Brunnfelds Rückgang zum Rückgang in einer Stadt ohne das Wasser?")
    return _verdict(problems)
''')

print("final", round(true_share * 100), round(corrected_share * 100), round(ctrl_pct * 100), round(-tc))
