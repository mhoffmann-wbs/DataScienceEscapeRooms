# The missing figure: the data file behind figure 2 in the last commit on main.
# Checks run as root, so git must be told to trust the postdoc's repositories.
export GIT_CONFIG_GLOBAL=/run/dser-check-gitconfig
printf '[safe]\n\tdirectory = *\n' > "$GIT_CONFIG_GLOBAL"
cd /home/postdoc/manuscript
if git cat-file -e main:figures/fig2-cover.csv 2> /dev/null; then
  echo "figures/fig2-cover.csv on main:"
  git show main:figures/fig2-cover.csv
else
  echo "figures/fig2-cover.csv is not in the last commit on main. / figures/fig2-cover.csv ist nicht im letzten Commit auf main."
fi
