# Reply to the journal: whether the tag v1.1 exists, builds on main, and what the analysis prints there.
# Checks run as root, so git must be told to trust the postdoc's repositories.
export GIT_CONFIG_GLOBAL=/run/dser-check-gitconfig
printf '[safe]\n\tdirectory = *\n' > "$GIT_CONFIG_GLOBAL"
cd /home/postdoc/eelgrass
git rev-parse -q --verify 'v1.1^{commit}' > /dev/null || { echo "There is no tag v1.1 yet. / Es gibt noch keinen Tag v1.1."; exit 0; }
if git merge-base --is-ancestor ab64238 v1.1; then echo "v1.1 builds on main: yes"; else echo "v1.1 builds on main: no"; fi
d=$(mktemp -d)
git archive v1.1 | tar -x -C "$d"
echo "analyse.sh at v1.1: $(cd "$d" && bash ./analyse.sh 2>&1)"
rm -rf "$d"
