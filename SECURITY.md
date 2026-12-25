# Saugumo politika

## Palaikomos versijos

| Versija | Palaikoma |
|---|---|
| 1.30.x | ✅ |
| < 1.30 | ❌ (atnaujinkite į naujausią – žr. [SERVER.md](SERVER.md#4-atnaujinti-į-naują-versiją)) |

## Kaip pranešti apie spragą

Prašome **nepranešti apie saugumo spragas viešuose „Issues“**. Naudokite GitHub privatų pranešimą:
repozitorijos skirtukas **Security → Report a vulnerability**.

Nurodykite: kas pažeidžiama, kaip atkartoti, kokį poveikį tai turi ir, jei žinote, kaip ištaisyti.
Atsakome per 7 dienas; patvirtintą spragą stengiamės ištaisyti per 30 dienų ir apie tai pranešame `CHANGELOG.md`.

## Ką verta žinoti apie šį projektą

- **Redaktorius** (`app/index.html`) veikia naršyklėje, be paskyrų. Be serverio duomenys saugomi naršyklės `localStorage` ir IndexedDB – kiti naudotojai jų nemato. Statinėje svetainėje (svetainės paketas, GitHub Pages) serverio dalies nėra.
- **Serveris** (`tools/serve.py`, prievadas 31101):
  - atiduoda tik `app/` ir `maps/` failus – kelias normalizuojamas, `..` ir kiti katalogai atmetami;
  - visi atsakymai su `X-Content-Type-Options: nosniff`;
  - **bendras žemėlapis** (`/api/map`) skaitomas visiems, o įrašyti galima tik su raktu (`CALDRITH_TOKEN`, antraštė `Authorization: Bearer`), kuris lyginamas pastovaus laiko palyginimu; po neteisingo rakto – pauzė;
  - be rakto įrašymas išjungtas;
  - įrašomas tik Caldrith projekto JSON iki 40 MB, atominiu būdu, su 30 atsarginių versijų;
  - `install.sh` raktą sukuria atsitiktinai ir saugo `/etc/caldrith.env` (skaityti gali tik root); systemd paslauga veikia be teisių (`DynamicUser`, `ProtectSystem=strict`), Docker – kaip `nobody`;
  - vienu metu aptarnaujama ne daugiau kaip 32 užklausos, užklausos laiko riba – 30 s; žemėlapis ir jo versija skaitomi kartu (po užraktu);
  - raktas siunčiamas su kiekvienu įrašymu, todėl viešame serveryje **naudokite HTTPS** (nginx ar Caddy priekyje).
- **Atsarginės kopijos** (`tools/backup.py --git`, [BACKUP.md](BACKUP.md)) turi visą bendrą žemėlapį; viešoje saugykloje jos matomos visiems. Raktas į jas nepatenka.
- **Kodo skenavimas:** CodeQL (`.github/workflows/codeql.yml`) tikrina JavaScript, Python ir GitHub Actions po kiekvieno pakeitimo ir kas savaitę; GitHub darbo eigų `GITHUB_TOKEN` teisės apribotos iki būtinų.
- **Redaktorius ir svetimi duomenys:** visi duomenys iš importuoto failo ar bendro žemėlapio į puslapį įrašomi kaip tekstas arba pabėgti (`esc`), spalvos tikrinamos (`safeCol`); `build.py` į skriptą įterpiamą JSON pabėga (`</`, `<!--`).
- **Importas** (projekto JSON, GeoJSON, Leaflet `data.json`) skaito tik duomenis; pavadinimai ir aprašymai į puslapį įrašomi kaip tekstas, ne HTML. Neįkelkite failų iš nepatikimų šaltinių, jei nesate tikri dėl jų turinio.
- **SQLite eksportas** (`caldrith_miestai.sql`) – tekstinės reikšmės ekranuojamos; `tools/cities_to_sqlite.py` naudoja parametrizuotas užklausas.
- Įrankiai `tools/*.py` skirti vietiniam naudojimui su jūsų pačių failais.
