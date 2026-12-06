# Weather station: runs the relief keeper's ~/bin/log-weather once, as they would, and shows what it
# added to the two logs and what it printed on the screen.
f=/home/relief/bin/log-weather
w=/home/relief/weather.log
e=/home/relief/sensor-errors.log
[ -f "$f" ] || { echo "There is no ~/bin/log-weather yet. / Es gibt noch kein ~/bin/log-weather."; exit 0; }
[ -x "$f" ] || echo "~/bin/log-weather is not executable. / ~/bin/log-weather ist nicht ausführbar."
head -n 1 "$f" | grep -q '^#!' || echo "~/bin/log-weather has no #! line. / ~/bin/log-weather hat keine #!-Zeile."
lines() { if [ -f "$1" ]; then wc -l < "$1"; else echo 0; fi; }
wb=$(lines "$w")
eb=$(lines "$e")
out=$(cd /home/relief && runuser -u relief -- env -i HOME=/home/relief USER=relief PATH=/usr/local/bin:/usr/bin:/bin "$f" 2>&1)
echo "new in ~/weather.log:"
[ -f "$w" ] && [ "$(lines "$w")" -gt "$wb" ] && tail -n +"$((wb + 1))" "$w"
echo "new in ~/sensor-errors.log:"
[ -f "$e" ] && [ "$(lines "$e")" -gt "$eb" ] && tail -n +"$((eb + 1))" "$e"
echo "on the screen:"
[ -n "$out" ] && echo "$out"
exit 0
