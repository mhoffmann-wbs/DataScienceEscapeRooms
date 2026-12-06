# Lights Out (linux-basement): the door controller door-ctl at Nordhafen Hosting, on the night of
# Saturday 6 December 2026, after the storm cut the power at 23:47. Runs as root on a fresh machine
# (src/vm/job.ts); the login user `intern` already exists.

# --- The intern's home --------------------------------------------------------------------------
cat > /home/intern/welcome.txt <<'EOF'
Welcome to the night shift at Nordhafen Hosting!
This is door-ctl, the little computer that runs the basement doors.
Type ls to see what is in a folder, cd FOLDER to go there, cat FILE to read
a file.
The handbook on the lectern explains the rest.

Willkommen in der Nachtschicht bei Nordhafen Hosting!
Das ist door-ctl, der kleine Rechner, der die Türen im Keller steuert.
Tippe ls, um zu sehen, was in einem Ordner liegt, cd ORDNER, um
hineinzugehen, cat DATEI, um eine Datei zu lesen.
Das Handbuch auf dem Pult erklärt den Rest.
EOF
chown intern:intern /home/intern/welcome.txt

# --- Station 1: Sanna's handovers in /srv/shared ----------------------------------------------------
mkdir -p /srv/shared/handover/2026-12-04 /srv/shared/handover/2026-12-05 /srv/shared/handover/2026-12-06 /srv/shared/photos /srv/shared/recipes
cat > /srv/shared/handover/2026-12-04/notes.txt <<'EOF'
Handover, Thu 4 Dec: quiet day. New badges for Ines and Tariq are on the
list.
Übergabe, Do 4. Dez: ruhiger Tag. Die neuen Ausweise von Ines und Tariq
stehen auf der Liste.
EOF
cat > /srv/shared/handover/2026-12-05/notes.txt <<'EOF'
Handover, Fri 5 Dec: the day shift keeps "tidying up" my notes, so from now
on the real
handover is hidden in each day's folder. You know how to see hidden files.
Übergabe, Fr 5. Dez: Die Tagschicht "räumt" ständig meine Notizen "auf",
deshalb liegt die
echte Übergabe ab jetzt versteckt im Ordner des Tages. Ihr wisst, wie man
versteckte Dateien sieht.
EOF
cat > /srv/shared/handover/2026-12-05/.night-shift.txt <<'EOF'
Night shift, Fri 5 Dec: battery test tonight. Only the door controller and
rack tern run on
the battery until midnight, everything else stays on mains.
Nachtschicht, Fr 5. Dez: Batterietest heute Nacht. Nur der Türrechner und
Rack tern laufen bis
Mitternacht an der Batterie, alles andere bleibt am Netz.
EOF
cat > /srv/shared/handover/2026-12-06/notes.txt <<'EOF'
Handover, Sat 6 Dec: as agreed, tonight's handover is hidden in this folder.
Übergabe, Sa 6. Dez: wie abgemacht liegt die Übergabe für heute versteckt in
diesem Ordner.
EOF
cat > /srv/shared/handover/2026-12-06/.night-shift.txt <<'EOF'
Night shift, Sat 6 Dec

- Storm warning until the morning. If the power goes, the building shuts
  everything down except two machines on the battery: the door controller
  (door-ctl) and rack gull, with the customer databases. Don't touch gull.
- I'm on the night ferry to Tallinn, no phone signal until 7:00.
- Coffee is in the second drawer.
                                                                       Sanna

Nachtschicht, Sa 6. Dez

- Sturmwarnung bis morgen früh. Fällt der Strom aus, fährt das Gebäude alles
  herunter außer zwei Rechnern an der Batterie: dem Türrechner (door-ctl)
  und Rack gull mit den Kundendatenbanken. Finger weg von gull.
- Ich bin auf der Nachtfähre nach Tallinn, bis 7:00 ohne Netz.
- Kaffee ist in der zweiten Schublade.
                                                                       Sanna
EOF
printf 'summer party 2026\n' > /srv/shared/photos/summer-party.txt
printf 'rack row selfie\n' > /srv/shared/photos/rack-row.txt
cat > /srv/shared/recipes/night-shift-chili.txt <<'EOF'
Night-shift chili / Nachtschicht-Chili: 2 onions, 500 g beans, 2 cans of
tomatoes, a lot of cumin.
EOF

# --- Station 3: the racks in /srv/inventory and the UPS tool ------------------------------------------
rack() { # rack <file> <name> <hall> <row> <servers> <power> <ups>
  mkdir -p "$(dirname "$1")"
  printf '# Rack %s, hall %s, row %s\nname=%s\nhall=%s\nrow=%s\nservers=%s\npower=%s\nups=%s\n# Battery runtime: ask the UPS controller, see upsctl(1)\n' \
    "$2" "$3" "$4" "$2" "$3" "$4" "$5" "$6" "$7" > "$1"
}
rack /srv/inventory/hall-a/row-1/r01-heron.conf heron a 1 8 mains north-1
rack /srv/inventory/hall-a/row-1/r02-puffin.conf puffin a 1 6 mains north-1
rack /srv/inventory/hall-a/row-2/r03-eider.conf eider a 2 10 mains south-2
rack /srv/inventory/hall-a/secure/r00-vault.conf vault a 0 2 mains south-2
rack /srv/inventory/hall-b/row-3/r07-gull.conf gull b 3 6 battery north-2
rack /srv/inventory/hall-b/row-3/r08-tern.conf tern b 3 4 mains north-1
rack /srv/inventory/hall-b/row-4/r09-kestrel.conf kestrel b 4 12 mains south-1
rack /srv/inventory/hall-b/row-4/r10-wren.conf wren b 4 3 mains south-1
rack /srv/inventory/archive/2024/r07-gull.conf.old gull b 1 4 mains south-1
rack /srv/inventory/archive/2024/r03-eider.conf.old eider a 2 8 mains north-1
# Only security reads the vault's folder, so find complains about it.
chmod 700 /srv/inventory/hall-a/secure

cat > /usr/local/bin/upsctl <<'EOF'
#!/bin/bash
# upsctl: asks the basement's UPS units how they are doing (see man upsctl).
usage() {
  echo "Usage: upsctl [OPTION] [UPS]"
  echo "Ask the basement's UPS units how they are doing."
  echo
  echo "  -l, --list          list the UPS units"
  echo "  -s, --status UPS    show whether UPS is on mains or on battery"
  echo "  -h, --help          show this help"
  echo
  echo "These are the common options. See man upsctl for all of them."
}
known() {
  case "$1" in north-1|north-2|south-1|south-2) return 0 ;; esac
  echo "upsctl: unknown UPS '$1' (try upsctl --list)" >&2
  exit 2
}
case "$1" in
  -h|--help) usage ;;
  -l|--list) printf '%s\n' north-1 north-2 south-1 south-2 ;;
  -s|--status)
    [ -n "$2" ] || { echo "upsctl: --status needs a UPS name" >&2; exit 2; }
    known "$2"
    if [ "$2" = north-2 ]; then echo "$2: on battery, load 41 %"; else echo "$2: offline (shut down at 23:47)"; fi ;;
  -r|--runtime)
    [ -n "$2" ] || { echo "upsctl: --runtime needs a UPS name" >&2; exit 2; }
    known "$2"
    if [ "$2" = north-2 ]; then echo "$2: 38 minutes left at the current load"; else echo "$2: offline (shut down at 23:47)"; fi ;;
  -V|--version) echo "upsctl 1.3" ;;
  "") usage >&2; exit 2 ;;
  *) echo "upsctl: unknown option '$1' (try upsctl --help)" >&2; exit 2 ;;
esac
EOF
chmod 755 /usr/local/bin/upsctl
mkdir -p /usr/local/share/man/man1
cat > /usr/local/share/man/man1/upsctl.1 <<'EOF'
.TH UPSCTL 1 "December 2026" "upsctl 1.3" "Nordhafen Hosting"
.SH NAME
upsctl \- ask the basement's UPS units how they are doing
.SH SYNOPSIS
.B upsctl
[\fIOPTION\fR] [\fIUPS\fR]
.SH DESCRIPTION
Every rack in the basement is fed by one UPS (uninterruptible power supply).
When the power fails, a UPS keeps its racks running on its battery for a while.
.B upsctl
asks the UPS units for their state. Each rack's config file names its UPS
in the line \fBups=\fR.
.SH OPTIONS
.TP
.BR \-l ", " \-\-list
List the UPS units.
.TP
.BR \-s ", " \-\-status " \fIUPS\fR"
Show whether \fIUPS\fR is on mains, on battery or offline, and its load.
.TP
.BR \-r ", " \-\-runtime " \fIUPS\fR"
Show how many minutes the battery of \fIUPS\fR lasts at the current load.
.TP
.BR \-V ", " \-\-version
Show the version.
.TP
.BR \-h ", " \-\-help
Show a short help with the common options.
.SH EXAMPLES
.TP
.B upsctl \-\-status south\-1
Is south\-1 on battery?
.SH EXIT STATUS
0 if all went well, 2 for an unknown option or UPS.
EOF

# --- Stations 2, 4 and 5: the door controller, its badge backups and its log --------------------------
mkdir -p /srv/doorctl/backup /var/log/doorctl
cat > /srv/doorctl/doorctl.conf <<'EOF'
# doorctl 2.4: the basement doors B1 (storage), B2 (server room) and L0 (lift)
# allow list: one file per badge that may open the doors, named as in the backup
allow_dir=/srv/doorctl/allow
backup_dir=/srv/doorctl/backup
log=/var/log/doorctl/door.log
EOF
badge() { # badge <number> <name> <team> <shift>
  printf 'badge=%s\nname=%s\nteam=%s\nshift=%s\n' "$1" "$2" "$3" "$4" > "/srv/doorctl/backup/b-$1.badge"
}
badge 1187 "Sanna Lund" ops day
badge 2208 "Ines Moreau" ops night
badge 2730 "Paul Weber" facilities day
badge 3315 "Tariq Haddad" ops night
badge 3802 "Lea Novak" network day
badge 4471 "Mei Lin" network night
badge 5196 "Henrik Dahl" security day
badge 5902 "Ruth Okafor" ops night
badge 6044 "Aino Virtanen" sales day
badge 6610 "Marco Bianchi" network day
badge 7031 "Olli Berg" ops night
badge 8125 "Clara Jensen" finance day
badge 9001 "Night-shift interns" ops night
# The intern may rebuild the allow list, but the backup stays read-only (so it can't be moved away).
chown intern:intern /srv/doorctl

cat > /var/log/doorctl/door.log <<'EOF'
2026-12-06 17:59:55 START  doorctl 2.4, allow list loaded (13 badges)
2026-12-06 18:01:34 GRANTED badge=6044 door=B2
2026-12-06 18:11:01 GRANTED badge=5196 door=L0
2026-12-06 18:13:23 GRANTED badge=6044 door=B1
2026-12-06 18:30:29 GRANTED badge=2730 door=B2
2026-12-06 18:32:45 GRANTED badge=5196 door=L0
2026-12-06 18:32:48 GRANTED badge=7031 door=B1
2026-12-06 18:42:54 GRANTED badge=6610 door=L0
2026-12-06 18:43:37 GRANTED badge=1187 door=B2
2026-12-06 18:44:05 GRANTED badge=7031 door=B1
2026-12-06 18:48:41 GRANTED badge=8125 door=B1
2026-12-06 18:54:14 GRANTED badge=6610 door=B1
2026-12-06 19:07:01 GRANTED badge=3802 door=B2
2026-12-06 19:10:06 GRANTED badge=7031 door=B1
2026-12-06 19:10:07 GRANTED badge=8125 door=B2
2026-12-06 19:13:30 GRANTED badge=2208 door=B2
2026-12-06 19:16:06 GRANTED badge=7031 door=L0
2026-12-06 19:18:04 GRANTED badge=4471 door=B1
2026-12-06 19:18:10 GRANTED badge=3802 door=B2
2026-12-06 19:26:41 GRANTED badge=3315 door=L0
2026-12-06 19:27:57 GRANTED badge=7031 door=L0
2026-12-06 19:35:06 GRANTED badge=5902 door=B2
2026-12-06 19:35:58 GRANTED badge=7031 door=B1
2026-12-06 19:41:40 GRANTED badge=2208 door=B2
2026-12-06 19:43:39 GRANTED badge=7031 door=B1
2026-12-06 19:48:58 GRANTED badge=2208 door=B2
2026-12-06 19:57:26 GRANTED badge=7031 door=B1
2026-12-06 20:03:08 DENIED  badge=8125 door=B1 reason=off-shift
2026-12-06 20:03:35 GRANTED badge=2208 door=B2
2026-12-06 20:16:56 GRANTED badge=2208 door=B2
2026-12-06 20:17:46 GRANTED badge=3315 door=B2
2026-12-06 20:18:34 GRANTED badge=7031 door=B1
2026-12-06 20:50:36 GRANTED badge=4471 door=B2
2026-12-06 20:52:55 DENIED  badge=8125 door=B2 reason=off-shift
2026-12-06 20:59:01 DENIED  badge=6044 door=B1 reason=off-shift
2026-12-06 20:59:30 DENIED  badge=6044 door=B2 reason=off-shift
2026-12-06 21:02:37 GRANTED badge=3315 door=B1
2026-12-06 21:05:01 GRANTED badge=3315 door=L0
2026-12-06 21:10:33 POWER dip, back after 2 s
2026-12-06 21:17:04 GRANTED badge=3315 door=B2
2026-12-06 21:17:07 GRANTED badge=7031 door=L0
2026-12-06 21:22:03 GRANTED badge=4471 door=B2
2026-12-06 21:25:10 GRANTED badge=9001 door=L0
2026-12-06 21:26:23 GRANTED badge=9001 door=L0
2026-12-06 21:26:55 GRANTED badge=4471 door=L0
2026-12-06 21:32:55 DENIED  badge=2730 door=B2 reason=off-shift
2026-12-06 21:37:04 GRANTED badge=2208 door=B2
2026-12-06 21:38:24 GRANTED badge=5902 door=B2
2026-12-06 21:39:31 GRANTED badge=7031 door=B1
2026-12-06 21:39:59 DENIED  badge=6610 door=B2 reason=off-shift
2026-12-06 21:45:06 GRANTED badge=7031 door=B1
2026-12-06 21:48:00 GRANTED badge=3315 door=B2
2026-12-06 21:49:22 DENIED  badge=3802 door=B2 reason=off-shift
2026-12-06 21:55:20 GRANTED badge=7031 door=B1
2026-12-06 22:03:12 GRANTED badge=7031 door=B1
2026-12-06 22:16:34 GRANTED badge=4471 door=B1
2026-12-06 22:18:32 GRANTED badge=2208 door=B2
2026-12-06 22:31:05 POWER dip, back after 1 s
2026-12-06 22:36:26 DENIED  badge=3802 door=B2 reason=off-shift
2026-12-06 22:37:26 GRANTED badge=3315 door=B2
2026-12-06 22:37:47 GRANTED badge=2208 door=B2
2026-12-06 22:39:31 GRANTED badge=4471 door=B2
2026-12-06 22:48:18 GRANTED badge=7031 door=B1
2026-12-06 22:49:21 GRANTED badge=3315 door=B2
2026-12-06 22:50:35 GRANTED badge=2208 door=L0
2026-12-06 22:52:18 GRANTED badge=9001 door=L0
2026-12-06 22:52:31 GRANTED badge=5902 door=B2
2026-12-06 22:54:30 GRANTED badge=3315 door=B2
2026-12-06 22:57:08 GRANTED badge=5902 door=L0
2026-12-06 22:59:27 GRANTED badge=5902 door=B2
2026-12-06 23:02:42 GRANTED badge=9001 door=L0
2026-12-06 23:03:12 GRANTED badge=9001 door=B2
2026-12-06 23:05:38 GRANTED badge=7031 door=B1
2026-12-06 23:07:21 GRANTED badge=5902 door=B1
2026-12-06 23:09:28 GRANTED badge=3315 door=B2
2026-12-06 23:09:56 GRANTED badge=5902 door=L0
2026-12-06 23:10:15 GRANTED badge=4471 door=B2
2026-12-06 23:14:00 GRANTED badge=7031 door=B1
2026-12-06 23:14:51 GRANTED badge=4471 door=B2
2026-12-06 23:16:06 GRANTED badge=9001 door=B2
2026-12-06 23:28:26 GRANTED badge=7031 door=B1
2026-12-06 23:29:15 GRANTED badge=9001 door=L0
2026-12-06 23:36:32 GRANTED badge=3315 door=B2
2026-12-06 23:39:34 DENIED  badge=5196 door=B1 reason=off-shift
2026-12-06 23:40:08 GRANTED badge=3315 door=L0
2026-12-06 23:43:38 GRANTED badge=7031 door=L0
2026-12-06 23:47:08 POWER lost, controller on battery, allow list not loaded
2026-12-06 23:52:12 DENIED  badge=2208 door=L0 reason=list-empty
2026-12-06 23:57:58 DENIED  badge=9001 door=B2 reason=list-empty
2026-12-06 23:59:07 DENIED  badge=9001 door=B2 reason=list-empty
2026-12-07 00:01:35 DENIED  badge=9001 door=B2 reason=list-empty
2026-12-07 00:03:23 DENIED  badge=2208 door=B1 reason=list-empty
2026-12-07 00:10:25 DENIED  badge=4471 door=B2 reason=list-empty
2026-12-07 00:17:04 DENIED  badge=2208 door=B2 reason=list-empty
2026-12-07 00:18:47 DENIED  badge=5902 door=B2 reason=list-empty
2026-12-07 00:19:19 DENIED  badge=9001 door=B2 reason=list-empty
2026-12-07 00:21:26 DENIED  badge=9001 door=B2 reason=list-empty
2026-12-07 00:22:56 DENIED  badge=9001 door=B2 reason=list-empty
2026-12-07 00:24:49 DENIED  badge=3315 door=L0 reason=list-empty
2026-12-07 00:26:29 DENIED  badge=9001 door=B2 reason=list-empty
2026-12-07 00:27:49 DENIED  badge=9001 door=B2 reason=list-empty
2026-12-07 00:28:18 DENIED  badge=3315 door=B1 reason=list-empty
2026-12-07 00:29:41 DENIED  badge=9001 door=B2 reason=list-empty
2026-12-07 00:30:01 DENIED  badge=3315 door=B2 reason=list-empty
2026-12-07 00:33:47 DENIED  badge=5902 door=B1 reason=list-empty
2026-12-07 00:35:59 DENIED  badge=4471 door=B1 reason=list-empty
EOF

# --- Times, so ls -l looks like a real evening -----------------------------------------------------
touch -d '2026-12-04 17:40' /srv/shared/handover/2026-12-04/notes.txt
touch -d '2026-12-05 17:52' /srv/shared/handover/2026-12-05/notes.txt /srv/shared/handover/2026-12-05/.night-shift.txt
touch -d '2026-12-06 17:31' /srv/shared/handover/2026-12-06/notes.txt /srv/shared/handover/2026-12-06/.night-shift.txt
touch -d '2026-12-07 00:38' /var/log/doorctl/door.log
