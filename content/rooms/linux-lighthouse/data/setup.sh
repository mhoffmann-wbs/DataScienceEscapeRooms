# The Last Keeper (linux-lighthouse): beacon, the lamp controller of Skarvholmen lighthouse, a week
# after its keeper Edvin retired and his account was deleted. Runs as root on a fresh machine
# (src/vm/job.ts); the login user `relief` already exists.

# --- Accounts: the lamp daemon, the harbour master, the ferry company, the group lamp -----------------
groupadd -g 1050 lamp
useradd -r -u 998 -g lamp -d /opt/beacon -s /usr/sbin/nologin -c 'Lamp daemon' lampd
useradd -m -u 1002 -s /bin/bash -c 'Ingrid Saether, harbour master' harbour
useradd -m -u 1003 -s /bin/false -c 'Ferry company (timetable uploads)' ferry
useradd -m -u 1004 -s /bin/bash -c 'Visitor centre kiosk' kiosk
# Edvin's account is gone, but the group still names him.
sed -i 's/^lamp:x:1050:.*/lamp:x:1050:lampd,ferry,edvin,harbour/' /etc/group
# The relief keeper may use sudo for everything, without a password.
echo 'relief ALL=(ALL) NOPASSWD: ALL' > /etc/sudoers.d/relief
chmod 440 /etc/sudoers.d/relief

mkdir -p /opt/beacon/bin /opt/beacon/etc /opt/beacon/share /var/log/beacon /var/lib/beacon /etc/beacon
chown lampd:lamp /var/log/beacon /var/lib/beacon

# --- Station 1: the rotation motor's script, saved on Edvin's laptop with Windows line endings ----------
printf '#!/bin/bash\r\n# rotate: drives the rotation motor of the lamp\r\nperiod=12\r\necho "rotation motor: ok, one turn every ${period} s"\r\n' > /opt/beacon/bin/rotate
# Owned by Edvin's old user ID: no name shows any more.
chown 1077:1077 /opt/beacon/bin/rotate
chmod 644 /opt/beacon/bin/rotate

# --- Station 2: the runaway foghorn and the fog watch, both running as lampd ----------------------------
cat > /opt/beacon/bin/foghorn <<'EOF'
#!/bin/bash
# foghorn: sounds the horn. This one got stuck and ignores polite requests to stop.
trap '' TERM HUP INT
while true; do
  echo "$(date +%T) BOOOOOM" >> /var/log/beacon/foghorn.log
  sleep 3
done
EOF
cat > /opt/beacon/bin/fogwatch <<'EOF'
#!/bin/bash
# fogwatch: measures the visibility and starts the foghorn when fog comes in.
while true; do
  echo "$(date +%T) visibility 4 km, no fog" >> /var/log/beacon/fogwatch.log
  sleep 10
done
EOF
chmod 755 /opt/beacon/bin/foghorn /opt/beacon/bin/fogwatch
for p in fogwatch foghorn; do
  setsid -f runuser -u lampd -- /opt/beacon/bin/$p > /dev/null 2>&1 < /dev/null
done

# --- Station 3: the weather sensors ------------------------------------------------------------------
cat > /usr/local/bin/readsensors <<'EOF'
#!/bin/bash
# readsensors: asks the weather sensors on the gallery for one reading each.
echo "temperature=3.8"
echo "pressure=978"
echo "wind_south=24"
echo "readsensors: wind_north: no answer (anemometer offline)" >&2
EOF
chmod 755 /usr/local/bin/readsensors

# --- Station 4: Edvin's files, saved in an archive before his home was deleted ---------------------------
mkdir -p /root/pack/edvin/schedules
cat > /root/pack/edvin/notes.txt <<'EOF'
Notes for whoever comes after me / Notizen für meine Nachfolge

The lamp switches itself on and off from a schedule. There are two: winter
(October to March) and summer (April to September). The link
/opt/beacon/etc/schedule points to the one in force.

Die Lampe schaltet sich nach einem Zeitplan an und aus. Es gibt zwei:
Winter (Oktober bis März) und Sommer (April bis September). Der Link
/opt/beacon/etc/schedule zeigt auf den gültigen.
                                                                       Edvin
EOF
printf '# Winter schedule (October to March) / Winterplan (Oktober bis März)\non=15:20\noff=08:40\n' > /root/pack/edvin/schedules/winter.txt
printf '# Summer schedule (April to September) / Sommerplan (April bis September)\non=22:10\noff=04:30\n' > /root/pack/edvin/schedules/summer.txt
touch -d '2026-11-20 16:05' /root/pack/edvin/notes.txt /root/pack/edvin/schedules/*.txt /root/pack/edvin/schedules /root/pack/edvin
tar -czf /home/relief/edvin-files.tar.gz -C /root/pack --owner=0 --group=0 edvin
rm -rf /root/pack
chown relief:relief /home/relief/edvin-files.tar.gz
touch -d '2026-11-27 18:30' /home/relief/edvin-files.tar.gz
# The link still points into Edvin's deleted home.
ln -s /home/edvin/schedules/winter.txt /opt/beacon/etc/schedule

# --- The final: the lamp's settings and its controller ------------------------------------------------
cat > /etc/beacon/lamp.conf <<'EOF'
# Settings for Skarvholmen light. lampctl reads this file.
# Einstellungen für das Leuchtfeuer Skarvholmen. lampctl liest diese Datei.
period=
schedule=
wind=
horn=
keeper=
EOF
cat > /usr/local/bin/lampctl <<'EOF'
#!/bin/bash
# lampctl: lights the lamp of Skarvholmen if the settings in /etc/beacon/lamp.conf are right.
conf=/etc/beacon/lamp.conf
state=/var/lib/beacon/state
val() { grep -E "^$1=" "$conf" 2> /dev/null | tail -n 1 | cut -d= -f2- | tr -d ' \r'; }
fingerprint() { printf '%s|%s|%s|%s|%s' "$(val period)" "$(val schedule)" "$(val wind)" "$(val horn)" "$(val keeper)" | sha256sum | cut -c1-16; }
case "$1" in
  start)
    if [ "$(id -u)" != 0 ]; then echo "lampctl: only root may light the lamp (try sudo)" >&2; exit 1; fi
    if [ "$(fingerprint)" = 84f3089c2475d51f ]; then
      echo ON > "$state"
      echo "Skarvholmen light: ON"
    else
      echo "lampctl: the settings in $conf are not right yet, the lamp stays dark" >&2
      exit 1
    fi ;;
  status)
    if [ "$(cat "$state" 2> /dev/null)" = ON ] && [ "$(fingerprint)" = 84f3089c2475d51f ]; then echo "Skarvholmen light: ON"; else echo "Skarvholmen light: dark"; fi ;;
  *) echo "Usage: lampctl start|status"; exit 2 ;;
esac
EOF
chmod 755 /usr/local/bin/lampctl
