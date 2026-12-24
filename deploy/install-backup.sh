#!/bin/sh
# Caldrith: kas parą bendro žemėlapio atsarginė kopija į GitHub (systemd laikmatis).
#   sudo REPO=/home/jonas/caldrith-planet USER_NAME=jonas sh deploy/install-backup.sh
# REPO – git saugyklos klonas, iš kurio galima „git push“ (to naudotojo SSH raktas arba „gh auth login“).
set -e
if [ "$(id -u)" != 0 ]; then echo "Paleiskite su sudo"; exit 1; fi
REPO=${REPO:-$(cd "$(dirname "$0")/.." && pwd)}
USER_NAME=${USER_NAME:-${SUDO_USER:-root}}
if [ ! -d "$REPO/.git" ]; then echo "$REPO nėra git saugykla (git clone https://github.com/neocristal/caldrith-planet.git)"; exit 1; fi
SRC=$(cd "$(dirname "$0")" && pwd)
sed "s#CALDRITH_REPO#$REPO#g; s#CALDRITH_USER#$USER_NAME#g" "$SRC/caldrith-backup.service" > /etc/systemd/system/caldrith-backup.service
cp "$SRC/caldrith-backup.timer" /etc/systemd/system/caldrith-backup.timer
# naudotojas turi galėti skaityti duomenis (/var/lib/caldrith priklauso DynamicUser paslaugai)
if [ -d /var/lib/private/caldrith ]; then setfacl -R -m u:"$USER_NAME":rX /var/lib/private/caldrith /var/lib/private 2>/dev/null || chmod -R o+rX /var/lib/private/caldrith; fi
systemctl daemon-reload
systemctl enable --now caldrith-backup.timer
echo "Įdiegta. Patikrinti dabar:  sudo systemctl start caldrith-backup && journalctl -u caldrith-backup -n 20"
systemctl list-timers caldrith-backup.timer --no-pager || true
