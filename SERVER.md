# Caldrith žemėlapis Linux serveryje

Redaktorius – statinis puslapis: serveris tik atiduoda failus (`app/`, `maps/`). Reikia tik **Python 3** – papildomų paketų nereikia. Prievadas – **31101**.

## 1. Greitai paleisti

```bash
unzip caldrith-planet-*.zip
cd caldrith-planet
python3 tools/serve.py --host 0.0.0.0
```

Atidarykite `http://SERVERIO-IP:31101/`. Sustabdyti – Ctrl+C. Kitas prievadas – `--port 8080`.

## 2. Nuolat veikianti paslauga (systemd)

```bash
sudo sh deploy/install.sh
```

Scenarijus nukopijuoja failus į `/opt/caldrith`, įdiegia `caldrith.service` ir ją paleidžia. Paslauga paleidžiama ir perkrovus serverį. Kitas prievadas: `sudo PORT=8080 sh deploy/install.sh`.

```bash
sudo systemctl status caldrith
```

```bash
sudo journalctl -u caldrith -f
```

Ugniasienė (jei yra):

```bash
sudo ufw allow 31101/tcp
```

## 3. Docker

```bash
docker build -t caldrith .
```

```bash
docker run -d --restart unless-stopped -p 31101:31101 --name caldrith caldrith
```

## Svarbu

- **Kiekvieno žmogaus pakeitimai lieka jo naršyklėje** (`localStorage`). Serveris nieko neįrašo, todėl bendro redagavimo nėra. Jei norite pasidalyti žemėlapiu, naudokite redaktoriaus „Eksportuoti“ ir „Importuoti“.
- Jei ZIP atsisiųstas iš redaktoriaus („Serverio paketas (ZIP)“), jo `app/index.html` pradinis žemėlapis yra tas, kurį tuo metu turėjote naršyklėje.
- Interneto adresui ir HTTPS naudokite atvirkštinį tarpinį serverį (nginx, Caddy) į `http://127.0.0.1:31101`. Tada paleiskite su `--host 127.0.0.1`.
- „Išsaugoti į failą“ (File System Access API) naršyklės leidžia tik per HTTPS arba `localhost`.

---

# Caldrith map on a Linux server (English)

The editor is a static site: only **Python 3** is needed, with no extra packages. The port is **31101**.

- **Quick start:** unzip the package, then run `python3 tools/serve.py --host 0.0.0.0` and open `http://SERVER-IP:31101/`.
- **Permanent service:** run `sudo sh deploy/install.sh` (systemd, `/opt/caldrith`). Use `PORT=8080` to change the port.
- **Docker:** run `docker build -t caldrith .`, then `docker run -d -p 31101:31101 caldrith`.
- Each user's edits stay in their own browser (`localStorage`); the server stores nothing.
- For a public domain with HTTPS, put nginx or Caddy in front of `127.0.0.1:31101`.
