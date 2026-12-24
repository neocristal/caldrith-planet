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
docker run -d --restart unless-stopped -p 31101:31101 -v caldrith-data:/data -e CALDRITH_TOKEN=jusu-raktas --name caldrith caldrith
```

Tomas `caldrith-data` saugo bendrą žemėlapį (žr. [Bendras žemėlapis](#bendras-žemėlapis)); be `CALDRITH_TOKEN` jį galima tik skaityti.

## Atsarginės kopijos

Bendro žemėlapio kopijas (JSON arba SQLite, rankiniu būdu arba kas parą į GitHub) ir atkūrimą atgal į serverį aprašo [BACKUP.md](BACKUP.md): `tools/backup.py`, `tools/restore.py`, `deploy/install-backup.sh`.

## 4. Atnaujinti į naują versiją

Redaktorius įdėtas į paketą, todėl nauja versija atsiranda tik įdiegus naują paketą. Kol to nepadarysite, serveryje veiks senoji (pvz. nebus „✎ Redaguoti planą“ miesto lange).

1. Gaukite naują paketą: GitHub *Actions → dist → Artifacts*, laida (Release) arba `git pull`.
2. Išpakuokite jį vietoj senojo aplanko.
3. Paleiskite iš naujo.

**Docker** – vaizdą reikia perkurti (senas konteineris naudoja seną vaizdą):

```bash
docker build -t caldrith .
```

```bash
docker stop caldrith && docker rm caldrith
```

```bash
docker run -d --restart unless-stopped -p 31101:31101 -v caldrith-data:/data -e CALDRITH_TOKEN=jusu-raktas --name caldrith caldrith
```

Bendras žemėlapis tome `caldrith-data` išlieka. Raktą naudokite tą patį.

**systemd** – tiesiog paleiskite diegimą dar kartą; raktas `/etc/caldrith.env` ir duomenys `/var/lib/caldrith` lieka:

```bash
sudo sh deploy/install.sh
```

**Rankiniu būdu** – sustabdykite `tools/serve.py` (Ctrl+C) ir paleiskite iš naujo naujame aplanke.

Naršyklėje kartais reikia perkrauti puslapį (Ctrl+Shift+R). Kiekvieno naršyklėje išsaugotas žemėlapis, miestų planai ir vertimai atnaujinus išlieka.

## Svarbu

- **Be bendro žemėlapio** kiekvieno žmogaus pakeitimai lieka jo naršyklėje (`localStorage`). Kad visi matytų ir redaguotų tą patį, naudokite [bendrą žemėlapį](#bendras-žemėlapis) arba „Eksportuoti“ ir „Importuoti“.
- Jei ZIP atsisiųstas iš redaktoriaus („Serverio paketas (ZIP)“), jo `app/index.html` pradinis žemėlapis yra tas, kurį tuo metu turėjote naršyklėje.
- Interneto adresui ir HTTPS naudokite atvirkštinį tarpinį serverį (nginx, Caddy) į `http://127.0.0.1:31101`. Tada paleiskite su `--host 127.0.0.1`.
- „Išsaugoti į failą“ (File System Access API) naršyklės leidžia tik per HTTPS arba `localhost`.

---

# Caldrith map on a Linux server (English)

The editor is a static site: only **Python 3** is needed, with no extra packages. The port is **31101**.

- **Quick start:** unzip the package, then run `python3 tools/serve.py --host 0.0.0.0` and open `http://SERVER-IP:31101/`.
- **Permanent service:** run `sudo sh deploy/install.sh` (systemd, `/opt/caldrith`). Use `PORT=8080` to change the port.
- **Docker:** run `docker build -t caldrith .`, then `docker run -d -p 31101:31101 -v caldrith-data:/data -e CALDRITH_TOKEN=your-key --name caldrith caldrith`.
- **Updating to a new version:** get the new package (GitHub *Actions → dist*, a release or `git pull`) and unpack it over the old folder.
  - Docker: rebuild the image with `docker build -t caldrith .`, then `docker stop caldrith && docker rm caldrith` and the same `docker run …` (the shared map in the `caldrith-data` volume is kept).
  - systemd: run `sudo sh deploy/install.sh` again (the key and data are kept).
  - Until you do this, the server keeps running the old version (e.g. without “✎ Edit plan” in the town window).
- Without the shared map, each user's edits stay in their own browser (`localStorage`); with it (`CALDRITH_TOKEN`), everyone sees and edits one map stored on the server.
- For a public domain with HTTPS, put nginx or Caddy in front of `127.0.0.1:31101`.

## Bendras žemėlapis

Serveris saugo vieną bendrą žemėlapį, kurį mato visi, kas atidaro redaktorių. Redaktoriuje – skiltis **„Bendras žemėlapis (serveris)“**:

- **„⭳ Įkelti iš serverio“** – gauti bendrą žemėlapį (prieš tai jūsų dabartinis išsaugomas kaip versija);
- **„⭱ Išsaugoti į serverį“** – įrašyti savąjį (reikia rakto);
- **„Sinchronizuoti automatiškai“** – jūsų pakeitimai įrašomi po 2,5 s pauzės, kitų gaunami kas 15 s;
- jei kažkas įrašė naujesnę versiją, niekas neperrašoma: galite **įkelti naujesnę** arba **perrašyti savąja**.

Pirmą kartą atidarius redaktorių naršyklėje, kurioje dar nieko nebuvo, bendras žemėlapis įkeliamas automatiškai. Peržiūros režime (`?embed=1`) jis įkeliamas ir atnaujinamas visada.

**Raktas įrašymui:**
- `install.sh` jį sukuria pats ir išsaugo `/etc/caldrith.env` (`CALDRITH_TOKEN=...`, skaityti gali tik root). Pakeitus – `sudo systemctl restart caldrith`.
- Docker: `-e CALDRITH_TOKEN=jusu-raktas -v caldrith-data:/data`.
- Rankiniu būdu: `CALDRITH_TOKEN=jusu-raktas python3 tools/serve.py --host 0.0.0.0`.
- Be rakto bendrą žemėlapį galima tik skaityti.

**Duomenys:** `/var/lib/caldrith` (systemd), `/data` (Docker) arba `data_shared/` (rankiniu būdu); kitą aplanką nurodo `CALDRITH_DATA` arba `--data`. Ten – `map.json`, `meta.json` ir `history/` su 30 paskutinių versijų. Atsarginei kopijai užtenka nukopijuoti šį aplanką.

**Saugumas:** raktas siunčiamas su kiekvienu įrašymu, todėl viešame serveryje naudokite HTTPS (pvz. nginx su `certbot`, žr. `deploy/web/nginx-caldrith.conf` ir pridėkite `location / { proxy_pass http://127.0.0.1:31101; client_max_body_size 40m; }`).

**API:** `GET /api/map/info`, `GET /api/map`, `PUT /api/map` (antraštės `Authorization: Bearer <raktas>`, `If-Match: <versija>`; 409 – yra naujesnė versija).
