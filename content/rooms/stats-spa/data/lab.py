# The spa's lab: the 2025 study of Elisa water. Loaded before your code runs.
# 120 guests, drawn by lot into two halves: one drank Elisa water for three weeks, the other plain
# tap water, from identical bottles. At the end every guest rated 20 complaints from 0 (none) to
# 10 (very bad). study: guest, water ("elisa" or "tap"), then one column per complaint.
import numpy as np
import pandas as pd

study = pd.DataFrame({
    "guest": [f"L{101 + i}" for i in range(120)],
    "water": ["elisa", "tap"] * 60,
    "back_pain": list((
    "X656884346294594647464853619766865569476797453649608448XX438"
    "639563555346566676974565826733X66475578635385445787347563256"
)),
    "headache": list((
    "7458753648668564555746340544233361X6493517456255870513490424"
    "531536774234555657772523663884425877653453335464355625546736"
)),
    "sleep": list((
    "510432952444403343294523033136123142041414143342112322542304"
    "606213233232011423255134454242125015500333420224100006300170"
)),
    "fatigue": list((
    "72383924467655X635172444576234654445454724317846334836564358"
    "19365X103138533245245551336515766975351764453225563250547025"
)),
    "digestion": list((
    "342342538455457554634253546363634556355315332657752753524343"
    "341433534747406446533332414122553384734252644413443736315345"
)),
    "joint_pain": list((
    "548335261986545335575X6350275645884495788667X54433374X764850"
    "934764547933488755348555245766635475527655635645453433173857"
)),
    "mood": list((
    "541142233030303535303023232531644324512134243033151223253434"
    "313113113003813025121242023420103244032300442404223115250334"
)),
    "skin": list((
    "341323665142431346152672136342923445575462344415114591322012"
    "705425352434042254563231535347544385802236454216854438044251"
)),
    "appetite": list((
    "346423241221104231660325526224438533245610431348345214662525"
    "732337265487403634426460393423651045326853775543043245565293"
)),
    "dizziness": list((
    "567497453464496666246571271656866567484575757754976406766247"
    "465X76286475857884369473667648380463034364756437587666637953"
)),
    "neck_pain": list((
    "767764252855477670754313446X38377286641537275743635377776648"
    "583622545585265464886654643545836594765635657571694666344535"
)),
    "concentration": list((
    "634572556772564623265233725453033325157543437403481751575644"
    "145663504143471047545641654973644212574367453552785444663044"
)),
    "heartburn": list((
    "335241382011013511301003230424722205243313310531764141421238"
    "234132335250401413360236320210210550744434115371411051204111"
)),
    "cold_feet": list((
    "591778535763368574646477647776836575545763462682363568685775"
    "657453861956534638174255549327522756265564661659646626575444"
)),
    "restlessness": list((
    "433365024110464861404863433267268243334523033004450421142443"
    "432112423543472266544124336250121646556371543541535445223053"
)),
    "muscle_cramps": list((
    "242435252656624241024582433541121342042422532823224535205514"
    "156422081351172503073305655317343262640402333331052363060071"
)),
    "nausea": list((
    "025005514334331125402104565032312341333011431005304222062664"
    "000171511175332624515123435214415544313134132224330462345222"
)),
    "tinnitus": list((
    "450305803316435404321663423610322248333262536254444623140413"
    "651303202140530347127500666456341035444353332353234112572424"
)),
    "breathing": list((
    "643443544055153472442333542221445352431256542036573364446722"
    "486456233434534521253341041206300131744533655436354583431774"
)),
    "itching": list((
    "644323238311350333193237033444524130311624235233724434314336"
    "253404446452143130546282374332653440306421545026543333321131"
)),
})
for _c in study.columns[2:]:
    study[_c] = [10 if v == "X" else int(v) for v in study[_c]]

def _is_num(v):
    from numbers import Real
    return isinstance(v, Real) and not isinstance(v, bool) and v == v


def _is_bool(v):
    return isinstance(v, (bool, np.bool_))


def _verdict(problems):
    for p in problems:
        print(p)
    return "approved" if not problems else "rejected"

_P_WELCH = {'back_pain': 0.3989094937509181, 'headache': 0.03651657384178654, 'sleep': 0.7368149620823545, 'fatigue': 0.04715140739815032, 'digestion': 0.08095925375505693, 'joint_pain': 0.5120043834217333, 'mood': 0.8209396356199725, 'skin': 0.4434786905158096, 'appetite': 0.9302001791278599, 'dizziness': 0.68522370144462, 'neck_pain': 0.6054899528304973, 'concentration': 0.6797772106467365, 'heartburn': 0.4022127551457672, 'cold_feet': 0.2894752409323614, 'restlessness': 0.44941077707532934, 'muscle_cramps': 0.018773505636250094, 'nausea': 0.2501769609310736, 'tinnitus': 0.5140312008163942, 'breathing': 0.9600535820751026, 'itching': 0.322907973114596}
_P_STUDENT = {'back_pain': 0.3988539076227171, 'headache': 0.03645081119505398, 'sleep': 0.7368106132489732, 'fatigue': 0.04701905989562274, 'digestion': 0.08095673035015802, 'joint_pain': 0.5120000558503427, 'mood': 0.8209328344704998, 'skin': 0.4434417185385945, 'appetite': 0.9302001511782406, 'dizziness': 0.6852032996807236, 'neck_pain': 0.6054897687046943, 'concentration': 0.6797567830496758, 'heartburn': 0.40220992729372596, 'cold_feet': 0.2894630404736769, 'restlessness': 0.4493959244548579, 'muscle_cramps': 0.018756945630027572, 'nausea': 0.25017103323563733, 'tinnitus': 0.51402186820678, 'breathing': 0.9600535746620026, 'itching': 0.3229038514942899}


def _lab_check(p_values, n_raw, alpha_corrected, n_corrected, headache_adjusted):
    """The lab: twenty p-values, how many look significant, and how many survive the correction for twenty tests."""
    problems = []
    try:
        got = {str(k): float(v) for k, v in dict(p_values).items()}
    except Exception:
        got = None
    if got is None or set(got) != set(_P_WELCH):
        problems.append("p_values should hold one p-value per complaint, keyed by the complaint's column name (a dict or a Series). / p_values soll einen p-Wert pro Beschwerde enthalten, mit dem Spaltennamen der Beschwerde als Schlüssel (ein dict oder eine Series).")
    elif not (all(abs(got[c] - _P_WELCH[c]) < 1e-4 for c in got) or all(abs(got[c] - _P_STUDENT[c]) < 1e-4 for c in got)):
        problems.append("Some p-values are off: for each complaint, a two-sample t-test of the Elisa group against the tap water group, two-sided. / Einige p-Werte stimmen nicht: für jede Beschwerde ein Zweistichproben-t-Test der Elisa-Gruppe gegen die Leitungswasser-Gruppe, zweiseitig.")
    if not _is_num(n_raw) or int(n_raw) != 3:
        problems.append("n_raw is off: how many of the 20 p-values are below 0.05? / n_raw stimmt nicht: Wie viele der 20 p-Werte liegen unter 0,05?")
    if not _is_num(alpha_corrected) or abs(alpha_corrected - 0.0025) > 1e-9:
        problems.append("alpha_corrected is off: the level each single test must beat, so that the whole study keeps the registered false alarm rate. / alpha_corrected stimmt nicht: das Niveau, das jeder einzelne Test unterbieten muss, damit die ganze Studie die registrierte Fehlalarmrate einhält.")
    if not _is_num(n_corrected) or int(n_corrected) != 0:
        problems.append("n_corrected is off: how many p-values are below alpha_corrected? / n_corrected stimmt nicht: Wie viele p-Werte liegen unter alpha_corrected?")
    if not _is_num(headache_adjusted) or min(abs(headache_adjusted - 0.730331), abs(headache_adjusted - 0.729016)) > 0.001:
        problems.append("headache_adjusted is off: the headache p-value multiplied by the number of tests (at most 1). / headache_adjusted stimmt nicht: der p-Wert für Kopfschmerzen mal die Zahl der Tests (höchstens 1).")
    return _verdict(problems)
