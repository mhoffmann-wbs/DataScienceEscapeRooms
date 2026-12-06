# Rotation motor: who owns the script, its mode, and what it prints when the lamp daemon runs it.
f=/opt/beacon/bin/rotate
stat -c '%U:%G %a' "$f"
runuser -u lampd -- "$f" 2>&1 | head -n 3
