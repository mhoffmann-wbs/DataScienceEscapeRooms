# Badge cabinet: lists the door controller's allow list, one badge file per line with the name in it.
cd /srv/doorctl/allow 2> /dev/null || { echo "No allow list: /srv/doorctl/allow does not exist. / Keine Allow-Liste: /srv/doorctl/allow gibt es nicht."; exit 0; }
shopt -s nullglob dotglob
files=(*)
[ ${#files[@]} -eq 0 ] && echo "The allow list is empty. / Die Allow-Liste ist leer."
for f in "${files[@]}"; do
  printf '%s  %s\n' "$f" "$(grep -h '^name=' "$f" 2> /dev/null | cut -d= -f2)"
done
