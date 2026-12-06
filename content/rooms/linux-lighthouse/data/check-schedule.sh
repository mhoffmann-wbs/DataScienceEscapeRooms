# Archive box: where the lamp's schedule link points, and the start of the file it reaches.
l=/opt/beacon/etc/schedule
[ -L "$l" ] || echo "/opt/beacon/etc/schedule is not a link. / /opt/beacon/etc/schedule ist kein Link."
echo "schedule -> $(readlink -f "$l")"
head -n 2 "$l" 2>&1
exit 0
