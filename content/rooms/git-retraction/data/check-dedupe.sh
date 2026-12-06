# Lukas's lost branch: where the branch dedupe points, if it exists.
# Checks run as root, so git must be told to trust the postdoc's repositories.
export GIT_CONFIG_GLOBAL=/run/dser-check-gitconfig
printf '[safe]\n\tdirectory = *\n' > "$GIT_CONFIG_GLOBAL"
cd /home/postdoc/eelgrass
if git rev-parse -q --verify refs/heads/dedupe > /dev/null; then
  git log -1 --format='dedupe: %h %s (%an)' dedupe
else
  echo "There is no branch dedupe. / Es gibt keinen Branch dedupe."
fi
