# Two authors, one paragraph: whether main contains maren-edits, and the contested paragraphs on main.
# Checks run as root, so git must be told to trust the postdoc's repositories.
export GIT_CONFIG_GLOBAL=/run/dser-check-gitconfig
printf '[safe]\n\tdirectory = *\n' > "$GIT_CONFIG_GLOBAL"
cd /home/postdoc/manuscript
if git merge-base --is-ancestor maren-edits main 2> /dev/null; then echo "maren-edits merged into main: yes"; else echo "maren-edits merged into main: no"; fi
if git show main:paper.md | grep -q -E '^(<<<<<<<|=======|>>>>>>>)'; then echo "conflict markers left in paper.md"; else echo "conflict markers in paper.md: none"; fi
para() { git show main:paper.md | awk -v h="## $1" '$0 == h { f = 1; next } f && NF { print; exit }'; }
echo "Abstract: $(para Abstract)"
echo "Methods: $(para Methods)"
