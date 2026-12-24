# Atsarginės kopijos ir atkūrimas (savas serveris)

Bendras žemėlapis serveryje saugomas kaip „duomenų bazė“ – aplankas su failais:

| Diegimas | Kur |
|---|---|
| systemd (`deploy/install.sh`) | `/var/lib/caldrith` (`map.json`, `meta.json`, `history/` – 30 senų versijų) |
| Docker | tomas `caldrith-data` (konteineryje – `/data`) |
| rankiniu būdu | `data_shared/` arba `CALDRITH_DATA` / `--data` |

Kopijas galima laikyti **dviem būdais** (galima ir abiem):

- **JSON failais** aplanke `backups/` – `caldrith_<data>_v<versija>.json`, `latest.json`, `index.json` (sąrašas su SHA-256);
- **SQLite duomenų bazėje** (`--sqlite backups/caldrith.db`) – lentelė `backups`: `id`, `version`, `saved_at`, `backup_at`, `size`, `objects`, `sha256`, `map`.

Abiem atvejais nepasikeitęs žemėlapis antrą kartą nekopijuojamas, o senos kopijos trinamos, kai jų daugiau nei `--keep` (numatyta 60).

## 1. Kopija ranka

```bash
python3 tools/backup.py
```

Taip kopija paimama iš veikiančio serverio (`http://localhost:31101`). Kiti variantai:

```bash
python3 tools/backup.py --data /var/lib/caldrith --history
```

```bash
python3 tools/backup.py --sqlite backups/caldrith.db
```

```bash
python3 tools/backup.py --url https://zemelapis.lt --git
```

`--git` kopiją įrašo į saugyklą ir išsiunčia į GitHub (`git add`, `commit`, `push`).

## 2. Kopija automatiškai kas parą į GitHub

### Pasiruošimas (vieną kartą)

1. Serveryje turėkite saugyklos kloną, iš kurio galima `git push`:

   ```bash
   git clone git@github.com:neocristal/caldrith-planet.git ~/caldrith-planet
   ```

   Reikia SSH rakto, pridėto prie GitHub (*Settings → SSH and GPG keys* arba saugyklos *Settings → Deploy keys* su „Allow write access“), arba `gh auth login`.
2. Patikrinkite, kad veikia:

   ```bash
   cd ~/caldrith-planet && python3 tools/backup.py --data /var/lib/caldrith --git
   ```

### systemd laikmatis

```bash
sudo REPO=$HOME/caldrith-planet USER_NAME=$USER sh deploy/install-backup.sh
```

Įdiegiama `caldrith-backup.service` ir `caldrith-backup.timer`: kopija kas parą 03:17, su istorija, į GitHub. Jei serveris tuo metu buvo išjungtas, kopija padaroma įjungus. Patikrinti:

```bash
sudo systemctl start caldrith-backup && journalctl -u caldrith-backup -n 20
```

### arba cron

```bash
crontab -e
```

Įrašykite eilutę:

```
17 3 * * * cd $HOME/caldrith-planet && python3 tools/backup.py --data /var/lib/caldrith --history --git >> $HOME/caldrith-backup.log 2>&1
```

SQLite vietoj JSON – pakeiskite `--history` į `--sqlite backups/caldrith.db`.

### arba GitHub darbo eiga (serveris pasiekiamas iš interneto)

Darbo eiga **„Atsarginė kopija“** (`.github/workflows/backup.yml`) kas parą 03:17 UTC paima žemėlapį per `/api/map` ir įrašo į saugyklos aplanką `backups/` (JSON ir `caldrith.db`). Serveryje nieko diegti nereikia:

1. *Settings → Secrets and variables → Actions → Variables → New repository variable*: `CALDRITH_URL` = jūsų serverio adresas (pvz. `https://zemelapis.lt`).
2. Patikrinti iškart: *Actions → Atsarginė kopija → Run workflow*.

Kol `CALDRITH_URL` nenurodytas, darbo eiga nieko nedaro ir parašo pastabą. Raktas nereikalingas – žemėlapis skaitomas be jo.

### Docker

Duomenys yra tome, todėl kopiją darykite per API iš pagrindinio kompiuterio:

```bash
cd ~/caldrith-planet && python3 tools/backup.py --url http://localhost:31101 --git
```

Arba tiesiai iš tomo, laikinu konteineriu:

```bash
docker run --rm -v caldrith-data:/data:ro -v "$PWD":/repo -w /repo python:3.12-slim python3 tools/backup.py --data /data --history
```

## Iš naršyklės ar artefakto į savo serverį

Jei žemėlapį redagavote naršyklėje (Claude artefakte, faile ar svetainėje), jis saugomas toje naršyklėje. Perkelti į savo serverį:

1. Redaktoriuje skiltyje **„Bendras žemėlapis (serveris)“** spauskite **„⭳ Atsisiųsti atsarginę kopiją“** – atsisiunčiamas `caldrith_kopija_<data>_<laikas>.json` (visas žemėlapis: miestai, planai su variantais, šešiakampiai, įvykiai, vertimai).
2. Įkelkite į serverį vienu iš būdų:
   - atidarykite **savo serverio** redaktorių → **„Importuoti“** → pasirinkite failą → **„⭱ Išsaugoti į serverį“** (su raktu);
   - arba serveryje: `sudo python3 tools/restore.py caldrith_kopija_….json --data /var/lib/caldrith && sudo systemctl restart caldrith`;
   - arba per API: `CALDRITH_TOKEN=raktas python3 tools/restore.py caldrith_kopija_….json --url https://jusu-serveris`.
3. Kopiją galima įdėti ir į saugyklą: `backups/` aplanke (`git add backups/… && git commit && git push`).

## 3. Atkūrimas (importas atgal į serverio duomenų bazę)

Atkuriant įrašoma **nauja versija**, o dabartinė lieka serverio istorijoje (`history/`), todėl atkūrimą galima atšaukti.

**Per veikiantį serverį** (reikia rakto `CALDRITH_TOKEN`):

```bash
CALDRITH_TOKEN=jusu-raktas python3 tools/restore.py
```

Taip atkuriamas `backups/latest.json`. Kita kopija arba redaktoriaus „Eksportuoti“ projektas:

```bash
CALDRITH_TOKEN=jusu-raktas python3 tools/restore.py backups/caldrith_2026-12-24_0317_v12.json
```

**Iš SQLite:**

```bash
python3 tools/restore.py --sqlite backups/caldrith.db --list
```

```bash
CALDRITH_TOKEN=jusu-raktas python3 tools/restore.py --sqlite backups/caldrith.db --id 7
```

**Tiesiai į duomenų aplanką** (serveris gali ir neveikti; systemd):

```bash
sudo python3 tools/restore.py backups/latest.json --data /var/lib/caldrith && sudo systemctl restart caldrith
```

**Į Docker tomą:**

```bash
docker run --rm -v caldrith-data:/data -v "$PWD":/repo -w /repo python:3.12-slim python3 tools/restore.py backups/latest.json --data /data
```

Po atkūrimo naršyklėse, kur įjungta „Sinchronizuoti automatiškai“, atkurtas žemėlapis atsiras per ~15 s; kitur – „⭳ Įkelti iš serverio“.

## 4. Visas serveris iš naujo (pvz. naujame kompiuteryje)

```bash
git clone https://github.com/neocristal/caldrith-planet.git && cd caldrith-planet
```

```bash
sudo sh deploy/install.sh
```

```bash
sudo python3 tools/restore.py backups/latest.json --data /var/lib/caldrith && sudo systemctl restart caldrith
```

Jei raktą norite palikti senąjį, prieš paleisdami įrašykite jį į `/etc/caldrith.env` (`CALDRITH_TOKEN=...`).

## Svarbu

- Kopijose yra visas žemėlapis, įskaitant miestų aprašymus, pastabas ir šešiakampių duomenis. Jei saugykla vieša, **kopijos GitHub matomos visiems**. Slaptiems žaidimo duomenims naudokite privačią saugyklą arba laikykite `backups/` tik serveryje (be `--git`).
- `backups/` neįtraukiamas į ZIP paketus ir į redaktorių.
- Raktas (`CALDRITH_TOKEN`) į kopijas nepatenka.
