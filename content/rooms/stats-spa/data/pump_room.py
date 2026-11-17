# The pump room: every guest of the 2025 season, one row each. Loaded before your code runs.
# guest: the guest card's number; age; sex ("f" or "m"); litres: how much Elisa water the guest
# drank a day on average, counted from the pump room's cup tokens; headache_days: days with a
# headache during the three-week stay, from the guest's diary.
import numpy as np
import pandas as pd

guests = pd.DataFrame({
    "guest": [f"K{1001 + i}" for i in range(640)],
    "age": [
    31, 75, 81, 68, 60, 53, 69, 45, 74, 63, 54, 36, 82, 83, 71, 53, 33, 27, 57, 66,
    40, 41, 75, 54, 60, 83, 53, 78, 64, 25, 81, 24, 49, 35, 46, 64, 82, 29, 53, 49,
    29, 26, 58, 82, 69, 38, 42, 64, 73, 60, 52, 72, 57, 55, 76, 53, 51, 63, 77, 49,
    78, 37, 54, 67, 35, 33, 26, 81, 47, 54, 63, 76, 74, 40, 44, 63, 63, 57, 73, 49,
    64, 66, 48, 35, 34, 46, 24, 47, 76, 73, 35, 45, 53, 42, 62, 45, 81, 44, 67, 39,
    45, 72, 72, 45, 46, 39, 53, 36, 73, 36, 34, 28, 35, 43, 46, 50, 54, 45, 42, 76,
    61, 77, 35, 37, 73, 37, 72, 29, 67, 40, 67, 67, 25, 64, 35, 27, 38, 46, 29, 53,
    65, 74, 57, 44, 26, 64, 41, 67, 51, 32, 44, 82, 67, 82, 66, 41, 56, 41, 61, 60,
    62, 83, 36, 62, 52, 81, 66, 82, 79, 37, 65, 26, 72, 83, 73, 33, 65, 81, 62, 53,
    61, 48, 54, 72, 76, 72, 82, 66, 29, 55, 32, 71, 33, 26, 63, 83, 51, 43, 46, 64,
    80, 48, 50, 54, 38, 80, 67, 75, 47, 23, 70, 28, 78, 50, 63, 34, 77, 27, 40, 28,
    61, 34, 27, 22, 48, 32, 59, 63, 54, 47, 66, 46, 30, 68, 65, 30, 45, 36, 72, 83,
    38, 64, 75, 60, 73, 51, 31, 83, 63, 35, 48, 25, 82, 36, 39, 50, 57, 66, 75, 72,
    43, 72, 28, 43, 64, 22, 24, 36, 39, 54, 48, 27, 47, 29, 38, 68, 66, 82, 72, 83,
    68, 63, 43, 61, 44, 58, 70, 43, 62, 42, 61, 31, 22, 58, 36, 35, 67, 40, 45, 47,
    73, 81, 27, 23, 57, 72, 81, 22, 25, 48, 64, 77, 83, 63, 44, 59, 39, 36, 40, 60,
    28, 58, 83, 26, 63, 23, 27, 80, 79, 46, 48, 33, 36, 35, 83, 49, 66, 45, 80, 42,
    35, 79, 32, 22, 25, 45, 24, 57, 79, 63, 32, 38, 63, 30, 69, 39, 62, 71, 66, 33,
    22, 38, 38, 34, 73, 26, 50, 55, 66, 52, 63, 60, 22, 73, 49, 48, 74, 35, 50, 57,
    79, 26, 54, 23, 33, 53, 53, 35, 55, 40, 53, 66, 44, 63, 51, 36, 23, 53, 51, 82,
    33, 32, 81, 27, 74, 47, 51, 83, 48, 46, 77, 57, 80, 31, 80, 81, 52, 22, 53, 76,
    25, 31, 59, 77, 62, 27, 78, 78, 51, 71, 77, 65, 34, 40, 73, 46, 39, 24, 30, 49,
    52, 80, 48, 22, 73, 69, 65, 23, 42, 67, 75, 25, 53, 50, 67, 66, 65, 57, 82, 80,
    74, 83, 57, 79, 27, 26, 68, 75, 39, 76, 33, 68, 31, 56, 58, 61, 52, 37, 78, 60,
    64, 74, 53, 68, 73, 41, 77, 74, 83, 44, 42, 78, 43, 35, 73, 25, 25, 67, 22, 72,
    72, 51, 80, 53, 55, 76, 29, 51, 39, 81, 47, 60, 39, 63, 46, 42, 45, 73, 47, 66,
    64, 31, 57, 79, 25, 23, 38, 34, 31, 68, 82, 71, 82, 32, 63, 76, 56, 67, 80, 80,
    41, 53, 24, 31, 38, 40, 52, 78, 56, 35, 37, 50, 49, 42, 71, 23, 68, 51, 73, 50,
    49, 62, 39, 38, 60, 57, 48, 38, 37, 80, 74, 61, 37, 81, 56, 73, 49, 76, 49, 66,
    55, 36, 72, 47, 77, 34, 80, 30, 57, 31, 24, 28, 66, 58, 27, 50, 49, 22, 27, 74,
    32, 62, 40, 77, 55, 71, 57, 45, 75, 61, 50, 61, 39, 42, 59, 65, 34, 44, 58, 75,
    74, 35, 74, 63, 79, 36, 81, 32, 56, 61, 30, 65, 47, 66, 45, 61, 61, 48, 40, 48,
],
    "sex": list(
    "mfmmmfffmmmmmffmffmffmmffffffffffffmffmmfmfffmmfffmmmffmmffffffmmffmmfffffffffmm"
    "mffmmmmmfffffmmmmfmmfmfmmfmmmffffffmfffmfmmmmfffmfffmffffffmffffffmfffmmfmmffffm"
    "mmfmmfmmfffmmfmfmffffmfmffffmmffffmfmmmffmmfmffmmmmffffffmfffffmfmmfffmfmmffmfmm"
    "mfmfffmfffmmfmfffffmffffmfmmmffmfmfmmfffmffmffmfmfmfffffmffffmfffmmmmffmmffffmff"
    "mfmmfffffmfmfmmffmfffmfffffffffmffmmmmfffmfffffmmffmmmffmmfmfffmfmfmffffmfmmffmf"
    "mfmfmmmfmffmfffmffffffmfmmfmfmfffmffmfffmffffmmfffmmfffmmmmmffffmmffffmmmfmffmfm"
    "fmffmfffffmfmfmfffmffmfmmffmmfmfmmmffmmffmffffffmmmfmmffffmffmfmffmmffmffffmfmfm"
    "mffmmmffffffmfmfmffmfmfmffmfmfffmmffffmfmfmmmfmmmfmmmfmffmmmmfmmfmmffffmffmmfffm"
),
    "litres": [
    1.0, 1.8, 2.0, 2.1, 1.8, 0.8, 0.8, 1.4, 1.3, 1.3, 0.2, 0.5, 1.4, 1.0, 1.7, 0.6,
    0.4, 0.5, 0.3, 1.2, 0.9, 0.1, 1.8, 0.4, 1.5, 1.4, 0.1, 1.2, 1.3, 0.4, 1.1, 0.4,
    1.0, 0.5, 0.7, 1.5, 1.5, 0.4, 0.8, 0.4, 0.4, 0.5, 0.4, 1.8, 0.8, 0.6, 0.7, 1.4,
    2.0, 2.0, 1.5, 1.2, 1.2, 0.3, 1.7, 0.8, 0.8, 1.5, 0.9, 1.0, 1.5, 0.7, 1.2, 1.5,
    0.6, 0.8, 0.2, 1.4, 0.9, 1.3, 1.4, 1.4, 1.6, 0.7, 0.9, 1.5, 1.6, 0.6, 1.4, 1.4,
    2.0, 1.8, 1.1, 0.6, 1.1, 1.2, 0.2, 0.7, 1.0, 1.5, 0.6, 1.0, 1.0, 0.6, 1.3, 0.6,
    1.3, 0.9, 1.1, 0.9, 0.1, 1.6, 1.5, 1.1, 1.2, 0.6, 1.0, 1.1, 1.2, 0.9, 0.3, 1.3,
    0.6, 0.9, 0.3, 1.1, 0.9, 1.2, 0.6, 1.2, 1.1, 1.1, 0.4, 0.5, 1.7, 0.8, 1.4, 0.8,
    1.3, 1.0, 0.8, 1.5, 0.3, 1.2, 0.4, 1.1, 0.8, 1.0, 0.2, 0.8, 0.9, 1.2, 0.4, 0.7,
    0.6, 1.3, 0.9, 1.6, 0.2, 0.5, 1.0, 1.8, 1.6, 1.5, 1.2, 0.8, 1.0, 0.7, 1.3, 1.5,
    1.4, 0.9, 0.8, 1.8, 0.2, 1.6, 1.5, 1.4, 1.5, 0.5, 1.4, 0.6, 1.5, 1.3, 1.5, 0.5,
    1.2, 1.8, 1.5, 0.8, 1.8, 1.1, 1.0, 1.3, 1.0, 0.6, 1.5, 1.9, 0.9, 0.5, 0.6, 1.5,
    0.8, 0.4, 1.6, 0.9, 0.6, 0.7, 0.3, 1.4, 1.4, 1.1, 0.8, 1.4, 1.0, 1.8, 1.0, 0.8,
    0.7, 1.2, 1.9, 0.1, 1.9, 0.5, 1.4, 0.9, 0.9, 0.3, 0.6, 0.7, 1.1, 0.5, 1.0, 0.3,
    0.7, 0.6, 0.4, 1.8, 1.1, 1.0, 1.5, 0.5, 0.7, 1.3, 1.5, 0.3, 0.3, 0.7, 1.8, 0.9,
    0.5, 1.3, 1.3, 1.4, 0.9, 0.6, 0.8, 1.3, 1.5, 0.2, 0.3, 0.3, 1.8, 0.3, 0.2, 0.7,
    0.6, 2.1, 1.1, 1.3, 0.5, 1.1, 0.6, 1.1, 1.3, 0.7, 0.3, 0.5, 0.6, 0.6, 1.5, 0.3,
    0.7, 0.4, 0.5, 2.1, 1.4, 1.2, 1.2, 1.7, 1.7, 1.6, 0.5, 1.5, 0.3, 0.3, 1.6, 0.3,
    1.6, 0.2, 1.4, 0.3, 0.5, 1.0, 0.1, 0.9, 1.4, 1.1, 1.5, 0.4, 1.0, 0.9, 0.7, 0.5,
    0.6, 0.4, 1.6, 0.6, 0.5, 0.6, 1.7, 1.3, 1.5, 1.2, 0.3, 0.2, 1.1, 0.7, 0.7, 2.0,
    0.4, 0.5, 1.6, 0.5, 1.9, 1.1, 0.8, 1.5, 1.8, 0.3, 0.9, 0.9, 0.3, 0.7, 1.6, 0.5,
    1.4, 0.6, 1.8, 0.5, 0.5, 1.2, 0.3, 0.7, 0.8, 1.0, 0.2, 0.8, 1.1, 1.9, 0.7, 0.7,
    1.7, 0.2, 1.4, 0.5, 0.3, 1.0, 1.1, 0.6, 0.4, 0.4, 0.1, 0.7, 1.7, 0.5, 1.4, 1.4,
    1.4, 1.1, 1.4, 0.8, 1.1, 1.6, 1.1, 0.7, 1.3, 0.4, 1.2, 0.7, 1.4, 0.3, 1.0, 0.9,
    0.5, 0.1, 0.7, 0.3, 1.2, 0.7, 0.8, 1.3, 1.2, 0.9, 0.5, 0.1, 1.0, 1.4, 0.7, 1.8,
    1.0, 1.0, 1.4, 0.1, 1.7, 0.3, 1.1, 1.5, 1.0, 0.9, 1.7, 0.7, 1.6, 0.5, 1.5, 1.4,
    0.3, 0.7, 1.3, 1.5, 0.3, 0.8, 0.3, 1.4, 1.4, 0.1, 1.4, 1.2, 1.1, 1.9, 2.1, 0.9,
    0.1, 1.3, 1.6, 0.1, 0.3, 0.6, 0.3, 0.9, 1.1, 1.2, 1.0, 0.9, 1.6, 1.6, 1.1, 0.4,
    1.5, 1.6, 1.7, 1.1, 0.3, 1.0, 1.4, 1.4, 1.6, 0.8, 1.8, 0.9, 1.4, 1.3, 1.5, 1.5,
    0.6, 0.5, 0.5, 1.6, 0.1, 1.7, 0.9, 1.3, 0.1, 1.3, 0.8, 1.4, 1.5, 0.5, 1.6, 1.5,
    1.9, 0.8, 0.7, 1.2, 1.2, 1.3, 1.8, 1.5, 1.9, 1.1, 1.1, 1.8, 0.8, 0.5, 1.6, 0.8,
    1.2, 1.1, 0.7, 0.9, 1.3, 1.6, 1.5, 0.7, 1.2, 1.7, 1.1, 0.9, 0.6, 1.5, 0.4, 1.3,
    0.1, 1.9, 0.3, 0.9, 1.0, 2.0, 0.8, 1.7, 1.9, 1.3, 0.8, 1.2, 0.7, 1.1, 0.7, 1.0,
    0.8, 2.0, 1.1, 1.9, 1.7, 0.4, 1.3, 1.9, 0.6, 1.9, 1.7, 1.9, 0.6, 0.3, 0.7, 0.5,
    0.6, 0.7, 0.4, 0.9, 0.8, 0.6, 0.1, 1.4, 1.0, 0.3, 1.7, 1.0, 1.3, 0.9, 1.4, 0.9,
    0.8, 1.6, 1.0, 0.6, 1.7, 1.1, 1.3, 0.7, 0.8, 1.5, 1.6, 1.0, 0.8, 1.5, 0.6, 1.9,
    1.5, 1.3, 0.9, 1.5, 0.4, 0.6, 0.7, 0.6, 2.0, 1.0, 1.4, 0.8, 0.4, 0.5, 0.2, 0.2,
    1.8, 1.1, 1.1, 0.3, 0.9, 0.5, 0.3, 1.7, 0.3, 1.7, 1.2, 1.3, 0.5, 1.5, 1.1, 1.0,
    1.3, 0.6, 0.9, 1.7, 0.3, 0.3, 1.0, 1.3, 0.3, 1.2, 1.2, 1.1, 1.2, 0.7, 1.1, 1.7,
    1.1, 0.8, 1.1, 0.5, 0.6, 1.1, 0.6, 1.4, 0.9, 1.4, 0.5, 1.7, 0.5, 0.3, 0.5, 0.8,
],
    "headache_days": [
    2, 6, 0, 3, 2, 6, 0, 3, 1, 1, 4, 6, 4, 0, 1, 3, 2, 4, 1, 5, 9, 4, 4, 7,
    3, 1, 9, 4, 4, 8, 1, 6, 7, 10, 4, 1, 3, 8, 6, 3, 8, 6, 5, 3, 5, 2, 3, 2,
    1, 6, 2, 2, 2, 11, 2, 4, 4, 0, 1, 6, 1, 12, 7, 2, 8, 16, 8, 1, 2, 3, 2, 4,
    5, 4, 10, 1, 2, 3, 1, 6, 2, 2, 7, 6, 6, 3, 6, 6, 0, 3, 3, 6, 6, 4, 3, 3,
    1, 6, 2, 4, 2, 1, 4, 6, 2, 8, 3, 9, 4, 9, 10, 9, 8, 3, 7, 3, 4, 8, 7, 0,
    3, 2, 10, 4, 3, 7, 3, 7, 4, 5, 2, 5, 7, 3, 8, 13, 10, 3, 6, 4, 1, 0, 9, 3,
    6, 3, 1, 6, 4, 11, 5, 0, 3, 2, 1, 10, 7, 3, 1, 2, 2, 2, 8, 3, 6, 4, 2, 0,
    4, 8, 3, 5, 3, 4, 3, 6, 1, 1, 2, 5, 3, 3, 6, 3, 3, 5, 6, 5, 2, 4, 11, 1,
    6, 9, 3, 3, 3, 2, 5, 3, 4, 4, 4, 3, 5, 2, 4, 1, 10, 5, 0, 8, 4, 6, 0, 3,
    3, 8, 7, 4, 3, 9, 4, 2, 4, 4, 3, 1, 8, 7, 2, 9, 4, 0, 3, 10, 5, 5, 2, 1,
    8, 2, 1, 2, 6, 5, 2, 0, 6, 10, 2, 6, 4, 4, 11, 5, 7, 7, 2, 3, 11, 0, 10, 5,
    1, 8, 2, 3, 4, 4, 4, 3, 5, 6, 7, 2, 1, 2, 3, 2, 3, 4, 6, 1, 6, 5, 1, 6,
    3, 7, 5, 3, 7, 6, 4, 8, 3, 5, 6, 10, 2, 2, 4, 8, 8, 4, 2, 6, 3, 3, 2, 1,
    2, 0, 3, 6, 13, 6, 6, 5, 6, 8, 0, 8, 0, 5, 10, 1, 2, 3, 4, 9, 10, 2, 3, 3,
    2, 3, 3, 5, 12, 3, 7, 5, 11, 8, 6, 1, 3, 3, 8, 5, 7, 9, 3, 4, 3, 2, 4, 6,
    11, 5, 6, 8, 4, 10, 2, 3, 1, 5, 3, 3, 7, 1, 5, 10, 3, 7, 1, 3, 3, 8, 8, 3,
    4, 1, 5, 7, 4, 6, 6, 6, 5, 2, 3, 5, 5, 6, 9, 1, 5, 5, 1, 13, 0, 6, 7, 3,
    5, 5, 1, 3, 3, 6, 7, 5, 8, 4, 6, 4, 6, 5, 3, 0, 3, 7, 6, 4, 2, 2, 5, 2,
    10, 5, 4, 8, 5, 6, 10, 4, 5, 6, 7, 5, 5, 5, 2, 11, 4, 1, 1, 5, 5, 3, 1, 2,
    2, 1, 2, 3, 2, 2, 9, 4, 3, 4, 1, 1, 8, 3, 5, 0, 5, 5, 0, 4, 8, 10, 2, 2,
    1, 0, 3, 2, 1, 3, 2, 2, 1, 1, 3, 1, 4, 7, 2, 5, 9, 1, 3, 3, 3, 5, 3, 5,
    7, 3, 4, 5, 5, 3, 2, 0, 2, 0, 4, 4, 9, 5, 7, 6, 0, 3, 8, 3, 4, 7, 4, 6,
    4, 0, 2, 6, 2, 7, 4, 1, 5, 5, 2, 0, 7, 4, 9, 7, 5, 2, 3, 3, 10, 4, 6, 3,
    7, 7, 3, 6, 2, 0, 5, 6, 2, 1, 4, 8, 0, 2, 5, 5, 5, 6, 4, 2, 5, 2, 2, 4,
    3, 1, 5, 2, 6, 4, 5, 3, 7, 6, 2, 4, 4, 8, 7, 1, 2, 3, 6, 1, 6, 4, 4, 3,
    4, 2, 2, 2, 3, 5, 5, 5, 2, 4, 11, 3, 3, 5, 4, 6, 7, 5, 5, 0, 4, 5, 2, 2,
    4, 7, 2, 4, 8, 2, 3, 2, 5, 4, 3, 0, 1, 4, 6, 3,
],
})

def _is_num(v):
    from numbers import Real
    return isinstance(v, Real) and not isinstance(v, bool) and v == v


def _is_bool(v):
    return isinstance(v, (bool, np.bool_))


def _verdict(problems):
    for p in problems:
        print(p)
    return "approved" if not problems else "rejected"


def _poster_check(old_heavy, old_light, pooled_diff, band_diffs, adjusted_diff, confounded):
    """The pump room poster: who drinks a lot, the pooled difference, the difference within the doctor's age bands."""
    problems = []
    if not (_is_num(old_heavy) and _is_num(old_light)):
        problems.append("old_heavy and old_light must be numbers. / old_heavy und old_light müssen Zahlen sein.")
    elif old_heavy > 1 or old_light > 1:
        problems.append("old_heavy and old_light are shares between 0 and 1, not percentages. / old_heavy und old_light sind Anteile zwischen 0 und 1, keine Prozente.")
    elif abs(old_heavy - 0.714286) > 0.002 or abs(old_light - 0.085526) > 0.002:
        problems.append("old_heavy or old_light is off: the share of guests aged 60 or older among those who drink at least a litre a day, and among the others. / old_heavy oder old_light stimmt nicht: der Anteil der Gäste ab 60 unter denen, die mindestens einen Liter am Tag trinken, und unter den anderen.")
    if not _is_num(pooled_diff) or abs(pooled_diff - -2.172306) > 0.01:
        problems.append("pooled_diff is off: the mean headache days of guests drinking at least 1 litre a day minus that of the others, over all guests. / pooled_diff stimmt nicht: die mittleren Kopfschmerztage der Gäste mit mindestens 1 Liter am Tag minus die der anderen, über alle Gäste.")
    try:
        diffs = [float(d) for d in band_diffs]
    except Exception:
        diffs = None
    if diffs is None or len(diffs) != 3:
        problems.append("band_diffs should be a list of three numbers, one per age band, youngest first. / band_diffs soll eine Liste aus drei Zahlen sein, eine pro Altersgruppe, die jüngste zuerst.")
    elif any(abs(a - b) > 0.01 for a, b in zip(diffs, [-0.151667, -0.118056, -0.038462])):
        if all(abs(a + b) <= 0.01 for a, b in zip(diffs, [-0.151667, -0.118056, -0.038462])):
            problems.append("band_diffs has the wrong sign: heavy drinkers minus the others, like pooled_diff. / band_diffs hat das falsche Vorzeichen: Viel-Trinker minus die anderen, wie pooled_diff.")
        else:
            problems.append("band_diffs is off: within each age band, the mean headache days of guests drinking at least 1 litre a day minus that of the others, youngest band first. Check where the bands start and end. / band_diffs stimmt nicht: innerhalb jeder Altersgruppe die mittleren Kopfschmerztage der Gäste mit mindestens 1 Liter am Tag minus die der anderen, die jüngste Gruppe zuerst. Prüft, wo die Gruppen anfangen und enden.")
    if not _is_num(adjusted_diff):
        problems.append("adjusted_diff must be a number. / adjusted_diff muss eine Zahl sein.")
    elif min(abs(adjusted_diff - -0.094112), abs(adjusted_diff - -0.063603)) > 0.005:
        if abs(adjusted_diff - -0.102728) <= 0.005:
            problems.append("adjusted_diff is the plain mean of the three bands. Weight each band by how many guests it has. / adjusted_diff ist der einfache Mittelwert der drei Gruppen. Gewichtet jede Gruppe mit der Zahl ihrer Gäste.")
        else:
            problems.append("adjusted_diff is off: the band differences, averaged with each band weighted by its number of guests. / adjusted_diff stimmt nicht: die Differenzen der Gruppen, gemittelt, jede Gruppe gewichtet mit der Zahl ihrer Gäste.")
    if not _is_bool(confounded):
        problems.append("confounded should be True or False. / confounded soll True oder False sein.")
    elif not confounded:
        problems.append("confounded is off: does the difference survive once you compare guests of the same age? / confounded stimmt nicht: Bleibt der Unterschied, wenn ihr Gäste gleichen Alters vergleicht?")
    return _verdict(problems)
