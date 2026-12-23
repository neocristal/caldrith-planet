#!/bin/sh
# Caldrith žemėlapio redaktorius Linux serveryje: įdiegimas į /opt/caldrith kaip systemd paslauga.
#   sudo sh deploy/install.sh            # prievadas 31101
#   sudo PORT=8080 sh deploy/install.sh  # kitas prievadas
# Bendro žemėlapio raktas sukuriamas /etc/caldrith.env (tik root gali skaityti); žemėlapis saugomas /var/lib/caldrith.
set -e
DIR=/opt/caldrith
PORT=${PORT:-31101}
if [ "$(id -u)" != 0 ]; then echo "Paleiskite su sudo: sudo sh deploy/install.sh"; exit 1; fi
if ! command -v python3 >/dev/null 2>&1; then echo "Reikia python3 (pvz. sudo apt install python3)"; exit 1; fi
SRC=$(cd "$(dirname "$0")/.." && pwd)
mkdir -p "$DIR"
rm -rf "$DIR/app" "$DIR/tools" "$DIR/maps"
cp -r "$SRC/app" "$DIR/"
mkdir -p "$DIR/tools" && cp "$SRC/tools/serve.py" "$DIR/tools/"
if [ -d "$SRC/maps" ]; then cp -r "$SRC/maps" "$DIR/"; fi
sed "s/--port 31101/--port $PORT/; s/port 31101/port $PORT/" "$SRC/deploy/caldrith.service" > /etc/systemd/system/caldrith.service
if [ ! -f /etc/caldrith.env ]; then
  umask 077
  echo "CALDRITH_TOKEN=$(python3 -c 'import secrets; print(secrets.token_urlsafe(18))')" > /etc/caldrith.env
  NEWTOKEN=1
fi
systemctl daemon-reload
systemctl enable caldrith >/dev/null 2>&1 || true
systemctl restart caldrith
sleep 1
systemctl --no-pager --lines=0 status caldrith || true
IP=$(hostname -I 2>/dev/null | awk '{print $1}')
echo
echo "Caldrith veikia: http://${IP:-SERVERIS}:$PORT/"
echo "Jei yra ugniasienė: sudo ufw allow $PORT/tcp"
if [ -n "$NEWTOKEN" ]; then
  echo "Bendro žemėlapio raktas įrašymui (įveskite redaktoriuje, skiltyje „Bendras žemėlapis“):"
  sed -n 's/^CALDRITH_TOKEN=//p' /etc/caldrith.env
  echo "Raktą pakeisti: sudo nano /etc/caldrith.env && sudo systemctl restart caldrith"
else
  echo "Bendro žemėlapio raktas – /etc/caldrith.env (sudo cat /etc/caldrith.env)"
fi
