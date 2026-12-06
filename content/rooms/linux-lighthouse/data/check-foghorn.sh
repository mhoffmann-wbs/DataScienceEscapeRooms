# Foghorn: which of the two lamp daemon programs still run.
for p in foghorn fogwatch; do
  if pgrep -x "$p" > /dev/null; then echo "$p: running"; else echo "$p: stopped"; fi
done
