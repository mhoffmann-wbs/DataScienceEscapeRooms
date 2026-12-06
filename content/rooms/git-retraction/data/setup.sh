# The Retraction (git-retraction): the lab computer holt-lab of Maren Holt's seagrass group, on the
# night the Journal of Coastal Ecology threatens to retract their paper. Builds two repositories with
# fixed authors and dates, so every commit hash is the same on every machine. Runs as root on a fresh
# machine (src/vm/job.ts); the login user `postdoc` already exists.

export GIT_CONFIG_GLOBAL=/root/.gitconfig-build
git config --global init.defaultBranch main
git config --global advice.detachedHead false
repo=
# as <date> <who> <git args...>: runs git in $repo as that person at that time (commits, tags and reflog)
as() {
  local when="$1" who="$2" name email
  shift 2
  case "$who" in
    maren) name='Maren Holt'; email='maren.holt@holt-lab.example' ;;
    tomas) name='Tomas Ek'; email='tomas.ek@holt-lab.example' ;;
    priya) name='Priya Nair'; email='priya.nair@holt-lab.example' ;;
    lukas) name='Lukas Brandt'; email='lukas.brandt@holt-lab.example' ;;
  esac
  GIT_AUTHOR_NAME="$name" GIT_AUTHOR_EMAIL="$email" GIT_COMMITTER_NAME="$name" GIT_COMMITTER_EMAIL="$email" \
    GIT_AUTHOR_DATE="$when +0100" GIT_COMMITTER_DATE="$when +0100" git -C "$repo" "$@"
}
commit() { git -C "$repo" add -A && as "$1" "$2" commit -q -m "$3"; }

# --- ~/eelgrass: the analysis --------------------------------------------------------------------------
repo=/home/postdoc/eelgrass
mkdir -p $repo/data
git init -q $repo
cat > $repo/README.md <<'EOF'
# Eelgrass recovery

How much the seagrass meadows of the west coast recovered after the 2023 die-off.

    ./analyse.sh

prints the recovery of the mean cover between the 2024 and the 2026 survey.
EOF
cat > $repo/params.conf <<'EOF'
max_depth=3
EOF
cat > $repo/analyse.sh <<'EOF'
#!/bin/bash
# Eelgrass recovery: how much the mean seagrass cover grew from 2024 to 2026,
# over the plots no deeper than max_depth (params.conf).
source ./params.conf
mean() {
  awk -F, -v d="$max_depth" 'NR > 1 && $3 <= d { s += $4; n++ } END { printf "%.4f", s / n }' "$1"
}
before=$(mean data/plots-2024.csv)
after=$(mean data/plots-2026.csv)
awk -v a="$before" -v b="$after" 'BEGIN { printf "recovery: %.1f %%\n", (b - a) / a * 100 }'
EOF
chmod 755 $repo/analyse.sh
commit '2026-08-17 10:12' maren 'Start the eelgrass analysis'
cat > $repo/data/plots-2024.csv <<'EOF'
plot,site,depth_m,cover_pct
P01,Lysekil,2.2,3
P02,Nordvik,2.3,21
P03,Tjarno,2.4,21
P04,Fiskeback,2.4,34
P05,Lysekil,2.9,30
P06,Nordvik,1.7,39
P07,Tjarno,0.9,23
P08,Fiskeback,0.8,17
P09,Lysekil,4.1,43
P10,Nordvik,2.8,24
P11,Tjarno,1.2,44
P12,Fiskeback,0.8,22
P13,Lysekil,1.3,41
P14,Nordvik,2.3,35
P15,Tjarno,2.2,46
P16,Fiskeback,2.9,29
P17,Lysekil,2.4,11
P18,Nordvik,1.6,6
P19,Tjarno,4.2,47
P20,Fiskeback,3.1,30
P21,Lysekil,1.7,41
P22,Nordvik,0.9,39
P23,Tjarno,3.4,16
P24,Fiskeback,2.0,49
P25,Lysekil,4.0,30
P26,Nordvik,1.4,38
P27,Tjarno,3.9,5
P28,Fiskeback,2.0,29
P29,Lysekil,0.9,13
P30,Nordvik,1.6,12
P31,Tjarno,0.9,14
P32,Fiskeback,3.3,50
P33,Lysekil,1.0,37
P34,Nordvik,0.8,35
P35,Tjarno,3.5,35
P36,Fiskeback,2.2,50
EOF
commit '2026-08-24 15:40' lukas 'Add the 2024 survey'
cat > $repo/data/plots-2025.csv <<'EOF'
plot,site,depth_m,cover_pct
P01,Lysekil,1.3,34
P02,Nordvik,2.9,32
P03,Tjarno,1.0,31
P04,Fiskeback,1.6,38
P05,Lysekil,4.1,38
P06,Nordvik,3.8,28
P07,Tjarno,1.4,22
P08,Fiskeback,2.9,46
P09,Lysekil,1.0,41
P10,Nordvik,1.5,36
P11,Tjarno,3.4,31
P12,Fiskeback,0.9,42
P13,Lysekil,0.9,29
P14,Nordvik,2.8,32
P15,Tjarno,1.9,13
P16,Fiskeback,2.3,42
P17,Lysekil,2.7,39
P18,Nordvik,1.2,31
P19,Tjarno,3.9,38
P20,Fiskeback,1.3,29
P21,Lysekil,3.3,41
P22,Nordvik,4.0,33
P23,Tjarno,3.8,28
P24,Fiskeback,1.0,29
P25,Lysekil,0.7,41
P26,Nordvik,3.1,33
P27,Tjarno,1.5,41
P28,Fiskeback,1.7,24
P29,Lysekil,1.2,34
P30,Nordvik,1.4,32
P31,Tjarno,2.6,43
P32,Fiskeback,1.6,25
P33,Lysekil,3.9,35
P34,Nordvik,1.6,37
P35,Tjarno,2.2,40
P36,Fiskeback,1.9,37
EOF
commit '2026-08-31 09:05' lukas 'Add the 2025 survey'
cat > $repo/data/plots-2026.csv <<'EOF'
plot,site,depth_m,cover_pct
P01,Lysekil,2.7,45
P01,Lysekil,2.7,45
P02,Nordvik,3.8,45
P03,Tjarno,4.1,31
P04,Fiskeback,2.7,27
P05,Lysekil,1.1,41
P05,Lysekil,1.1,41
P06,Nordvik,3.9,39
P07,Tjarno,3.1,41
P08,Fiskeback,2.9,39
P09,Lysekil,2.3,38
P10,Nordvik,4.2,31
P11,Tjarno,0.9,25
P12,Fiskeback,3.8,35
P13,Lysekil,3.3,34
P14,Nordvik,3.9,24
P15,Tjarno,1.9,31
P16,Fiskeback,3.7,21
P17,Lysekil,2.1,44
P18,Nordvik,2.7,22
P19,Tjarno,2.8,30
P20,Fiskeback,2.8,47
P21,Lysekil,0.9,21
P22,Nordvik,3.8,17
P23,Tjarno,3.2,28
P24,Fiskeback,2.7,47
P25,Lysekil,2.2,41
P26,Nordvik,3.3,36
P27,Tjarno,0.7,31
P28,Fiskeback,1.4,32
P29,Lysekil,3.1,27
P30,Nordvik,3.9,39
P31,Tjarno,1.5,47
P32,Fiskeback,3.0,40
P33,Lysekil,1.3,48
P34,Nordvik,3.0,56
P35,Tjarno,2.2,45
P35,Tjarno,2.2,45
P36,Fiskeback,3.0,34
EOF
commit '2026-09-14 16:22' priya 'Add the 2026 survey'
cat >> $repo/README.md <<'EOF'

Only plots no deeper than `max_depth` metres count: deeper plots were surveyed by a
different diver with a different method.
EOF
commit '2026-09-21 11:30' tomas 'README: explain the depth limit'
cat > $repo/plot.sh <<'EOF'
#!/bin/bash
# Mean cover per year, as in figure 2 of the paper.
for f in data/plots-*.csv; do
  awk -F, -v f="$f" 'NR > 1 { s += $4; n++ } END { printf "%s %.1f\n", f, s / n }' "$f"
done
EOF
chmod 755 $repo/plot.sh
commit '2026-09-29 18:02' maren 'Add plot.sh for figure 2'
as '2026-09-30 09:15' maren tag -a paper-v1 -m 'Version submitted to the Journal of Coastal Ecology'
cat > $repo/CITATION.cff <<'EOF'
cff-version: 1.2.0
title: Eelgrass recovery on the west coast
authors:
  - family-names: Holt
    given-names: Maren
  - family-names: Ek
    given-names: Tomas
  - family-names: Nair
    given-names: Priya
  - family-names: Brandt
    given-names: Lukas
EOF
commit '2026-10-06 14:00' maren 'Add CITATION.cff'
cat >> $repo/README.md <<'EOF'

## Data

`data/plots-YEAR.csv`, one row per plot: `plot`, `site`, `depth_m` (depth in metres),
`cover_pct` (share of the plot covered by eelgrass, in percent).
EOF
commit '2026-10-13 10:48' priya 'README: describe the data columns'
printf 'Lysekil\nNordvik\nTjarno\nFiskeback\n' > $repo/sites.txt
commit '2026-10-20 13:15' lukas 'Add the list of sites'
cat > $repo/analyse.sh <<'EOF'
#!/bin/bash
# Eelgrass recovery: how much the mean seagrass cover grew between the first
# and the last survey, over the plots no deeper than max_depth (params.conf).
source ./params.conf

mean() {
  awk -F, -v d="$max_depth" 'NR > 1 && $3 <= d { s += $4; n++ } END { printf "%.4f", s / n }' "$1"
}

# Find the surveys by themselves, so a new year needs no change here.
surveys=(data/plots-*.csv)
first=${surveys[1]}
last=${surveys[-1]}

before=$(mean "$first")
after=$(mean "$last")
awk -v a="$before" -v b="$after" 'BEGIN { printf "recovery: %.1f %%\n", (b - a) / a * 100 }'
EOF
commit '2026-10-27 17:55' tomas 'Refactor analyse.sh: find the surveys by themselves'
cat > $repo/params.conf <<'EOF'
# Deeper plots were surveyed with a different method (see README).
max_depth=3
EOF
commit '2026-11-03 09:30' maren 'params: say why the depth limit is 3 m'
cat >> $repo/README.md <<'EOF'

## Running it

Run `./analyse.sh` in this folder. It needs nothing but bash and awk.
EOF
commit '2026-11-10 11:11' priya 'README: how to run the analysis'
printf '*~\n*.swp\n' > $repo/.gitignore
commit '2026-11-17 16:40' tomas 'Ignore editor backup files'
# Lukas's deduplication, on a branch he deleted by mistake before anyone merged it.
as '2026-11-25 10:02' lukas switch -q -c dedupe
cat > $repo/find-dupes.sh <<'EOF'
#!/bin/bash
# Lists rows that occur more than once in a survey file.
sort "${1:?usage: find-dupes.sh FILE}" | uniq -d
EOF
chmod 755 $repo/find-dupes.sh
commit '2026-11-25 10:31' lukas 'Add find-dupes.sh to list repeated rows'
cat > $repo/data/plots-2026.csv <<'EOF'
plot,site,depth_m,cover_pct
P01,Lysekil,2.7,45
P02,Nordvik,3.8,45
P03,Tjarno,4.1,31
P04,Fiskeback,2.7,27
P05,Lysekil,1.1,41
P06,Nordvik,3.9,39
P07,Tjarno,3.1,41
P08,Fiskeback,2.9,39
P09,Lysekil,2.3,38
P10,Nordvik,4.2,31
P11,Tjarno,0.9,25
P12,Fiskeback,3.8,35
P13,Lysekil,3.3,34
P14,Nordvik,3.9,24
P15,Tjarno,1.9,31
P16,Fiskeback,3.7,21
P17,Lysekil,2.1,44
P18,Nordvik,2.7,22
P19,Tjarno,2.8,30
P20,Fiskeback,2.8,47
P21,Lysekil,0.9,21
P22,Nordvik,3.8,17
P23,Tjarno,3.2,28
P24,Fiskeback,2.7,47
P25,Lysekil,2.2,41
P26,Nordvik,3.3,36
P27,Tjarno,0.7,31
P28,Fiskeback,1.4,32
P29,Lysekil,3.1,27
P30,Nordvik,3.9,39
P31,Tjarno,1.5,47
P32,Fiskeback,3.0,40
P33,Lysekil,1.3,48
P34,Nordvik,3.0,56
P35,Tjarno,2.2,45
P36,Fiskeback,3.0,34
EOF
commit '2026-11-26 14:47' lukas 'Remove three repeated rows from the 2026 survey'
as '2026-11-26 17:38' lukas switch -q main
as '2026-11-26 17:39' lukas branch -q -D dedupe

# --- ~/manuscript: the paper -----------------------------------------------------------------------------
repo=/home/postdoc/manuscript
mkdir -p $repo/figures
git init -q $repo
cat > $repo/paper.md <<'EOF'
# Eelgrass meadows recover after the 2023 die-off

## Abstract

Eelgrass meadows on the west coast are coming back.

## Methods

We surveyed plots at four sites.

## Results

The mean eelgrass cover grew from 2024 to 2026 (figure 2).
EOF
commit '2026-09-01 09:00' maren 'First draft'
cat > $repo/paper.md <<'EOF'
# Eelgrass meadows recover after the 2023 die-off

## Abstract

Eelgrass meadows on the west coast are coming back.

## Methods

We surveyed 36 plots at four sites each summer from 2024 to 2026, counting only plots no deeper than 3 m.

## Results

The mean eelgrass cover grew from 2024 to 2026 (figure 2).
EOF
commit '2026-09-10 15:20' tomas 'Methods: describe the plots'
cat > $repo/figures/fig2-cover.csv <<'EOF'
year,mean_cover_pct
2024,28.7
2025,34.1
2026,38.5
EOF
commit '2026-09-20 12:00' priya 'Add the data behind figure 2'
cat > $repo/paper.md <<'EOF'
# Eelgrass meadows recover after the 2023 die-off

## Abstract

Eelgrass meadows on the west coast are coming back: their mean cover grew by about a third between 2024 and 2026.

## Methods

We surveyed 36 plots at four sites each summer from 2024 to 2026, counting only plots no deeper than 3 m.

## Results

The mean eelgrass cover grew by 34.2 % from 2024 to 2026 (figure 2).
EOF
commit '2026-09-28 17:45' maren 'Results: the recovery'
printf 'Figure 3 will show the cover per site.\n' > $repo/figures/README
git -C $repo rm -q figures/fig2-cover.csv
commit '2026-10-15 10:20' tomas 'Clean up the figures folder'
# Maren's edits, on their own branch
as '2026-11-04 08:30' maren switch -q -c maren-edits
sed -i 's/^Eelgrass meadows on the west coast are coming back:.*/Eelgrass meadows on the west coast are recovering: within two years their mean cover grew by about a third./' $repo/paper.md
commit '2026-11-04 08:52' maren 'Abstract: shorter and plainer'
sed -i 's/^We surveyed 36 plots.*/Each summer we dived to the same 36 plots at four sites./' $repo/paper.md
commit '2026-11-05 21:10' maren 'Methods: plain words'
as '2026-11-05 21:12' maren switch -q main
# Tomas's edits on main touch the same two lines
sed -i 's/^We surveyed 36 plots.*/We surveyed 36 plots at four sites each summer from 2024 to 2026; plots deeper than 3 m were left out, as they were surveyed with a different method./' $repo/paper.md
commit '2026-11-06 10:05' tomas 'Methods: say why deep plots are left out'
sed -i 's/^Eelgrass meadows on the west coast are coming back:.*/Eelgrass meadows on the west coast are coming back: their mean cover grew by 34.2 % between 2024 and 2026./' $repo/paper.md
commit '2026-11-06 10:40' tomas 'Abstract: give the exact number'

# --- The postdoc's own settings, and the files handed over to them ------------------------------------------
rm -f /root/.gitconfig-build
cat > /home/postdoc/.gitconfig <<'EOF'
[user]
	name = Postdoc
	email = postdoc@holt-lab.example
[init]
	defaultBranch = main
[core]
	pager = less -FRX
	editor = nano
[gc]
	auto = 0
EOF
chown -R postdoc:postdoc /home/postdoc
