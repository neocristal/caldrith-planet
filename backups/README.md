# Atsarginės kopijos

Čia saugomos bendro žemėlapio (serverio „duomenų bazės“) atsarginės kopijos:

- `caldrith_<data>_v<versija>.json` – kopija (projekto JSON; redaktoriuje atidaroma per „Importuoti“);
- `latest.json` – paskutinė kopija;
- `index.json` – visų kopijų sąrašas (versija, data, dydis, SHA-256);
- `caldrith.db` – tos pačios kopijos SQLite duomenų bazėje (lentelė `backups`).

**Kaip čia atsiranda kopijos:**

- **automatiškai iš GitHub** – darbo eiga „Atsarginė kopija“ kas parą 03:17 UTC, kai nurodytas serverio adresas: *Settings → Secrets and variables → Actions → Variables* → `CALDRITH_URL`;
- **iš jūsų serverio** – `python3 tools/backup.py --git` arba kasdienis laikmatis `sudo sh deploy/install-backup.sh`.

Atkurti – `tools/restore.py`. Išsamiai – [BACKUP.md](../BACKUP.md).

Žemėlapis, kurį redaguojate tik naršyklėje (be serverio), saugomas naršyklėje. Jo kopiją padarykite redaktoriuje mygtuku **„Eksportuoti“** (projekto JSON). Tą failą galima įdėti čia arba įkelti į serverį per `tools/restore.py`.
