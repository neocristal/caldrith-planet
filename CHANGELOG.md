# Pakeitimų žurnalas

Formatas pagal [Keep a Changelog](https://keepachangelog.com/lt/1.1.0/), versijos – [SemVer](https://semver.org/).

## [1.31.0] – 2026-12-25

### Pridėta
- **Apylinkių žemėlapis pagal metų laiką ir orą** – tie patys „Metų laikas“ ir „Oras“ kaip miesto plane (bendri miestui ir jo apylinkėms, saugomi su miestu):
  - sausumos atspalvis – pavasarį gaivus, rudenį auksinis, žiemą apsnigtas;
  - laukai – žali, prinokę, ražienos ir arimai, žiemą balti;
  - vanduo – žiemą užšalęs, keliai žiemą apsnigti;
  - kalnai ir miškai – rudenį rudeniniai, žiemą apsnigti;
  - sodybos ir kaimai – pagal metų laiką;
  - oras – debesuota, lietus, rūkas, sninga, audra.
- Naujas naršyklės patikrinimas (iš viso 122). Ekrano vaizdai 150–151.

### Pakeista
- ROADMAP: „Apylinkių žemėlapis pagal metų laiką ir orą“ pažymėtas atliktu.

## [1.30.1] – 2026-12-25

### Saugumas (GitHub „Code scanning“ AI Scan įspėjimai #1–#11)
- **XSS (CWE-79), #1, #3–#9:**
  - duomenys iš importuoto failo ar bendro serverio žemėlapio nebegali tapti HTML;
  - pabėgami sluoksnių id ir spalvos, valstybių spalvos suvestinėje ir savybėse, skaičių laukai (dydis, posūkis, metai), plano redaktoriaus reikšmės, valdytojų sąrašas, kelionės ir požemių skydelių tekstai;
  - spalvos tikrinamos (`safeCol`) – priimama tik tikra spalva.
- **`build.py` (#3):**
  - į `<script>` įterpiamas JSON (žemėlapis, vertimai, vardai, skeno vardai) pabėga `</`, `<!--`, U+2028/U+2029;
  - duomenys nebegali užbaigti skripto.
- **`serve.py` – lenktynių sąlyga (CWE-362, #11):**
  - žemėlapis ir jo versija (`ETag`) skaitomi kartu, po tuo pačiu užraktu kaip įrašymas;
  - nebegali būti atiduota viena versija su kitos numeriu.
- **`serve.py` – neribotas išteklių naudojimas (CWE-400, #2, #10):**
  - vienu metu aptarnaujama ne daugiau kaip 32 užklausos, kitos laukia eilėje (o ne kuriama vis nauja gija);
  - užklausos laiko riba 30 s (lėtas klientas neužlaiko gijos);
  - žemėlapis atmintyje laikomas vienu egzemplioriumi kiekvienai versijai, o ne skaitomas iš disko kiekvienai užklausai.
- **Testai:**
  - naršyklėje – pavojingi duomenys (`"><img onerror=…>` spalvose, pavadinimuose, laukuose) nevykdomi;
  - Python – `snapshot()`, užklausų riba, saugus įterpimas. Iš viso 121 naršyklės ir 13 Python patikrinimų.

### Pakeista
- README ir README.en.md: skyrius „Saugumas“ – AI Scan, svetimų duomenų pabėgimas, serverio užklausų ribos.
- Pirmoji GitHub laida – [v1.30.0](https://github.com/neocristal/caldrith-planet/releases/tag/v1.30.0) (darbo eiga „Sukurti laidą“) su trimis ZIP paketais.
- Laida [v1.30.1](https://github.com/neocristal/caldrith-planet/releases/tag/v1.30.1) su šiais saugumo pataisymais ir trimis ZIP paketais: serveris su 4K žemėlapiais, serveris be jų, svetainė.

## [1.30.0] – 2026-12-24

### Pridėta
- **Požemiai po miestais** (miesto plane – „⛏ Požemiai“; iki 2 lygių):
  - 1 lygis – rūsiai po svarbiais pastatais (kripta po bažnyčia, slėptuvė po pilimi ar dvaru, kalėjimas po bokštu, sandėliai, rūsiai), cisterna po aikšte, koridoriai ir slapti išėjimai už sienų; blankus miesto plano šešėlis orientacijai;
  - 2 lygis – katakombos, kriptos, kalėjimas, šventykla; laiptai tarp lygių sutampa;
  - **tuneliai į kitus miestus** – abipusiai, iki plano krašto to miesto kryptimi, su kryptimi ir atstumu.
- **Atskiri požemiai** prie bet kurio žemėlapio ženklo („⛏ Požemiai“ prie pažymėto ženklo; iki 6 lygių): kambariai ir salės, giliau – urvai su netaisyklingais kraštais ir vingiuotomis perėjomis, kasyklose – šachtos; giliausiame lygyje – lobynas.
- **Požemių redaktorius**, kiekvienas lygis atskirai:
  - kambariai (tempiant; neužlipa vienas ant kito; rūšis ir pavadinimas – numeruojami legendoje), koridoriai, 15 ženklų, užrašai;
  - trynimas, atšaukimas (Ctrl+Z), lygių skaičius, kitas variantas.
- Legenda plane (kambarių rūšys ir ženklai), PNG ir PDF eksportas (`pozemiai_<lygis>_lygis_<vardas>`).
- 3 nauji naršyklės patikrinimai (iš viso 120). Ekrano vaizdai 148–149.

### Pakeista
- **GitHub Actions veiksmai atnaujinti** (Dependabot PR #40–#44): `actions/setup-python` 5 → 7, `actions/setup-node` 4 → 7, `actions/upload-artifact` 4 → 7, `actions/configure-pages` 5 → 6, `actions/deploy-pages` 4 → 5 – nebėra „Node.js 20 is deprecated“ perspėjimų; patikrinta, kad „dist“ ZIP paketai kuriami.
- SECURITY.md: palaikoma versija – 1.30.x.
- CodeQL: ištaisytos paskutinės kokybės pastabos (nenaudojami kintamieji); vietoje su CodeQL 2.27.7 – 0 įspėjimų visuose rinkiniuose (numatytasis, išplėstinis saugumo, „security-and-quality“) JavaScript, Python ir GitHub Actions kodui.

## [1.29.1] – 2026-12-24

### Pridėta
- **„⭳ Atsisiųsti atsarginę kopiją“** skiltyje „Bendras žemėlapis (serveris)“ – visas dabartinis žemėlapis vienu JSON failu su data ir laiku pavadinime (`caldrith_kopija_<data>_<laikas>.json`); veikia ir Claude artefakte. Šalia – kaip ją įkelti į savo serverį.
- BACKUP.md: skyrius „Iš naršyklės ar artefakto į savo serverį“.
- Naujas naršyklės patikrinimas (iš viso 117).

## [1.29.0] – 2026-12-24

### Pridėta
- **Miesto plano aplinka** – vietoj vienodo rudai geltono fono:
  - **kalvos ir kalnai** – senoviškais kauburiais su šešėlio brūkšneliais; daugiau ir didesni ten, kur pasaulio žemėlapyje aplink miestą kalvos ar kalnai;
  - **upeliai** – nuo kalvų ar plano krašto į upę, ežerą, tvenkinį ar jūrą, su lieptais per kelius;
  - **tvenkinys** (jei plane nėra ežero), **pelkės** (jei jos aplink miestą), **miško žemė** po medžių grupėmis, žolės lopai;
  - niekas neužlipa ant pastatų; laukai, per kuriuos eina keliukas ar upelis, nerodomi.
- **Keliukai iki kiekvienos sodybos** už sienų – nuo artimiausio kelio, gatvės ar kito keliuko, aplenkiant pastatus, tvenkinius ir kalvas.
- **Kelrodžiai** ten, kur kelias išeina už plano:
  - medinis stulpas su viena ar dviem lentelėmis, akmeninis riboženklis arba vikingų runų akmuo;
  - rodyklė ir pasaulio šalis, kur kelias veda: artimiausias miestas ar kaimas ta kryptimi pagal pasaulio žemėlapį su atstumu, kita valstybė arba jūra.
- **Metų laikas ir oras miesto plane** (dešinėje, po miesto duomenimis; saugoma su miestu):
  - metų laikas – pagal žemėlapį, pavasaris, vasara, ruduo, žiema: žolė, laukai, vanduo, keliai, aikštė, medžiai ir stogai;
  - oras – giedra, debesuota, lietus, rūkas, sninga, audra su žaibu.
- **Miesto plano variantai** – „Kitas variantas“ nebeištrina ankstesnio plano: saugomas pirmasis ir trys paskesni variantai su rankiniais pakeitimais; mygtukai „1 2 3 4“ perjungti.
- 3 nauji naršyklės patikrinimai (iš viso 116). Ekrano vaizdai 146–147.

### Pakeista
- „Kitas variantas“ nebeklausia „Tikrai? Rankiniai pakeitimai dings“ – pakeitimai lieka savo variante.

## [1.28.2] – 2026-12-24

### Pridėta
- **Laida vienu paspaudimu** – darbo eiga „Sukurti laidą“ (`.github/workflows/release.yml`, paleidžiama ranka: *Actions → Sukurti laidą → Run workflow*):
  - versija ir aprašas – iš viršutinio `CHANGELOG.md` skyriaus;
  - sukuriama žyma `vX.Y.Z`, laida ir trys ZIP paketai;
  - jei tokia laida jau yra, sustoja; galima pažymėti kaip bandomąją.
- **Atsarginė kopija iš GitHub** – darbo eiga „Atsarginė kopija“ (`.github/workflows/backup.yml`) kas parą paima bendrą žemėlapį iš jūsų serverio (`CALDRITH_URL` saugyklos kintamuosiuose) ir įrašo į `backups/` (JSON ir SQLite); kol adresas nenurodytas – nieko nedaro. Aplankas `backups/` su paaiškinimu.
- **GitHub saugyklos tvarka:**
  - Dependabot kas savaitę siūlo GitHub Actions veiksmų atnaujinimus (pvz. Node 20 → 24);
  - klaidų ir pasiūlymų formos („Issues“), saugumo spragoms – nuoroda į privatų pranešimą;
  - PR šablonas su testų sąrašu.

### Pataisyta
- **Miesto plano redaktoriuje nesimatė ženklų ikonų** (mygtukai „Namai“, „Pastatai“, „Pilis ir gynyba“… buvo tušti):
  - bendra žemėlapio drobės taisyklė (`canvas{position:absolute}`) iškeldavo ikonėlių drobeles iš mygtukų į skydelio kampą; dabar jos mygtukų viduje;
  - jei ikonų paveikslėliai atkeliauja vėliau nei atveriamas redaktorius, mygtukai ir miesto vaizdas perpiešiami;
  - testas tikrina, kad kiekvienas ženklo mygtukas turi matomą ikoną.

### Pakeista
- README ir README.en.md:
  - įžangoje – atsarginės kopijos ([BACKUP.md](BACKUP.md));
  - skyriuje „Miesto plano redagavimas“ – kur rasti „✎ Redaguoti planą“;
  - testų aprašymai (113 naršyklės, 11 Python);
  - kaip sukurti laidą.
- SECURITY.md – pastaba apie atsargines kopijas viešoje saugykloje.

## [1.28.1] – 2026-12-24

### Pridėta
- **Bendro žemėlapio atsarginės kopijos ir atkūrimas** – [BACKUP.md](BACKUP.md):
  - `tools/backup.py` – kopija iš veikiančio serverio (`/api/map`) arba tiesiai iš duomenų aplanko (`--data`, su `--history`), į `backups/` (JSON su `index.json` ir SHA-256) arba į **SQLite** (`--sqlite`); nepasikeitęs žemėlapis nekopijuojamas, senos kopijos trinamos (`--keep`); `--git` – iškart `commit` ir `push` į GitHub;
  - `tools/restore.py` – atkūrimas į serverio duomenų bazę: per API su raktu arba tiesiai į aplanką / Docker tomą; iš JSON, „Eksportuoti“ projekto arba SQLite (`--list`, `--id`); ankstesnė versija lieka istorijoje;
  - `deploy/install-backup.sh`, `caldrith-backup.service`, `caldrith-backup.timer` – kasdienė kopija į GitHub savame serveryje; cron ir Docker pavyzdžiai;
  - įtraukta į Linux ZIP paketus; nauji Python testai (iš viso 11).

### Pakeista
- **Miesto vaizde aiškiau matyti, kad planą galima koreguoti:** dešinėje, po miesto duomenimis, – langelis „✎ Miestą galite koreguoti patys“ su mygtuku „Redaguoti planą“ (pastatai, pilis, medžiai, gatvės, upės, ežerai, užrašai). Išverstas ir „Geografija“. Naujas naršyklės patikrinimas (iš viso 113).

### Saugumas ir kodo kokybė
- **CodeQL:**
  - dabar naudojamas išplėstinis saugumo rinkinys (`security-extended`), nustatymai – `.github/codeql/codeql-config.yml`;
  - šablonas `app/app_template.html` praleidžiamas (jame vietos žymės, kurias `build.py` pakeičia), o tikrinamas iš jo sukurtas `app/index.html`.
- **Ištaisytos visos CodeQL kokybės pastabos** („security-and-quality“ rinkinys, 45):
  - Python – failai atidaromi ir visada uždaromi (`pathlib`, `with open`) įrankiuose `build.py`, `make_atlas.py`, `make_city_atlas.py`, `make_dist.py`, `name_crops.py`, `scan_features.py`, `vectorize.py`, `cities_to_sqlite.py` ir testuose;
  - pašalinti nenaudojami importai ir kintamieji;
  - `serve.py` – aiškūs grąžinimai ir paaiškintas `except`;
  - JavaScript – pašalinti nenaudojami kintamieji redaktoriuje ir testuose; testų failų lango pakaitalai priima tuos pačius argumentus.
- Patikrinta vietoje su CodeQL 2.27.7: saugumo rinkiniai (numatytasis ir išplėstinis) ir „security-and-quality“ – 0 įspėjimų.
- `SECURITY.md`: palaikoma versija – 1.28.x.

### Pataisyta
- **„Paskelbti (GitHub Pages)“ nebebaigia klaida:**
  - priežastis – saugykloje neįjungtas GitHub Pages (`configure-pages`: „Get Pages site failed … Not Found“);
  - dabar darbo eiga pirma patikrina, ar Pages įjungtas: jei ne, paskelbimas praleidžiamas su paaiškinimu („GitHub Pages neįjungtas“), todėl nesikuria nesėkmingi `github-pages` „deployment“ įrašai;
  - įjungus Pages (*Settings → Pages → Source: GitHub Actions*), redaktorius paskelbiamas kartu su favicon;
  - raktas komandai perduodamas aplinkos kintamuoju.

## [1.28.0] – 2026-12-24

### Pridėta
- **Šešiakampių duomenys** – nauja skiltis „Šešiakampiai“:
  - **danga** automatiškai iš žemėlapio (lygumos, miškas, kalvos, kalnai, dykuma, pelkė, ledynai, vanduo); tapytame žemėlapyje – pagal jo klimato laukus; galima pakeisti, yra ir „Dirbamos žemės“;
  - **valdytojas** automatiškai pagal valstybės ribas; galima pasirinkti kitą valstybę, „Niekieno“ arba įrašyti savo;
  - **12 išteklių rūšių** (mediena, grūdai, geležis, auksas, akmuo, žuvis, druska, vynas, arkliai, prieskoniai, brangakmeniai, kailiai) – priartinus rodomi šešiakampių centruose; **pastaba**;
  - **„⬡ Šešiakampis“** – pasirinkti spustelėjus; **„Dažyti tempiant“** – perkelti dangą, valdytoją ir išteklius ant kitų; „Grąžinti automatines reikšmes“;
  - **spalvinimas** pagal dangą, valdytoją arba išteklius – žemėlapio, pasaulio ir gaublio vaizduose;
  - **suvestinė** pagal valstybes: šešiakampių skaičius, apytikslis plotas, ištekliai;
  - saugomi tik rankiniai pakeitimai (`S.hexd`); automatinės reikšmės (~31 800 šešiakampių, ~0,2 s) persiskaičiuoja pasikeitus žemėlapiui.
- 3 nauji naršyklės patikrinimai (iš viso 112). Ekrano vaizdas 145.

### Pakeista
- README, README.en.md, ROADMAP („Šešiakampių duomenys“ pažymėti atlikti).

## [1.27.0] – 2026-12-24

### Pridėta
- **Miestų vardų patikra** – skiltis „Miestai ir geografija“ → „Tikrinti vardus pagal skeną“:
  - kiekvienam iš 70 skeno miestų – **iškarpa iš ranka rašyto skeno** (apskritimas ir užrašas), vardas, kurį galima taisyti, ir „Teisingai“;
  - Enter patvirtina ir pereina prie kito; filtras „Tik nepatikrinti“, paieška, ⌖ – parodyti miestą žemėlapyje;
  - skaitiklis „Patikrinta: N / 70“; patvirtinimai (`nok`) saugomi su projektu;
  - vardo pakeitimai veikia ir kitomis kalbomis (kaip vardo keitimas žemėlapyje);
  - seniems projektams miestas su skeno vardu susiejamas pagal vietą.
- **`tools/name_crops.py`** – iškarpų lapas `app/icons/scan_names.webp` (154 KB) ir `data/scan_names.json`; `build.py` juos įdeda į `index.html`, o skeno miestams prideda numerį `sn`.
- 1 naujas naršyklės patikrinimas (iš viso 109). Ekrano vaizdas 144.

### Pakeista
- README, README.en.md, ROADMAP („Miestų vardų patikra“ pažymėta atlikta; liko kraštų ir jūrų pavadinimai).

## [1.26.2] – 2026-12-24

### Saugumas
- **Kodo skenavimo (CodeQL) įspėjimai ištaisyti:**
  - `actions/missing-workflow-permissions` (2, vidutinis): `tests.yml` dabar riboja `GITHUB_TOKEN` iki `contents: read`;
  - `js/file-system-race` (`tools/render_4k.js`): `plan.json` skaitomas ir kuriamas be „patikrink, tada daryk“ lenktynių (`flag: 'wx'`).
- **`dist.yml`:**
  - rašymo teisė (`contents: write`) palikta tik darbui, kuris prisega ZIP prie laidos;
  - laidos pavadinimas komandai perduodamas aplinkos kintamuoju, ne tiesiai į komandą.
- **Nauja darbo eiga `codeql.yml`:** CodeQL skenuoja JavaScript, Python ir GitHub Actions po kiekvieno pakeitimo `main` šakoje, kiekviename PR ir kas pirmadienį; rezultatai – *Security → Code scanning*.
- **`SECURITY.md` atnaujintas:**
  - palaikoma versija – 1.26.x;
  - aprašyta serverio apsauga: keliai, raktas, pastovaus laiko palyginimas, dydžio riba, atsarginės versijos, systemd ir Docker be teisių, HTTPS.
- Patikrinta vietoje su CodeQL 2.27.7 (numatytasis ir išplėstinis „security-extended“ rinkiniai): po pataisymų – 0 įspėjimų.

### Pakeista
- **SERVER.md:**
  - naujas skyrius „4. Atnaujinti į naują versiją“ (Docker – perkurti vaizdą, systemd – iš naujo `install.sh`, rankiniu būdu);
  - Docker paleidimas su tomu `caldrith-data` ir `CALDRITH_TOKEN`;
  - pataisytas pasenęs teiginys, kad serveris „nieko neįrašo“.
- **README ir README.en.md:**
  - kaip atnaujinti serverį;
  - skyrelis „Saugumas“;
  - pataisytas pasenęs teiginys, kad „bendro redagavimo nėra“;
  - svetainės pakete paminėti `favicon.svg` ir `apple-touch-icon.png`.

### Pataisyta
- **Naršyklės testai WebKit (Safari) naršyklėje:** išskleidus „Failai“ grupę, WebKit drobę perskaičiuoja vėliau, todėl nepavykdavo du patikrinimai. Testas dabar palaukia perskaičiavimo; programos elgsena nepakito.

### Patikrinta
- GitHub Actions vėl veikia (mokėjimo problema išspręsta): „dist“ kuria ZIP paketus, „Testai“ tikrina Chromium, Firefox ir WebKit.

## [1.26.1] – 2026-12-24

### Pridėta
- **Favicon** – viduramžių kompaso rožė pergamento rate (SVG), įdėta tiesiai į `index.html`, todėl rodoma visur: vietoje, serveryje, svetainės pakete ir artefakte.
  - 180 px piktograma telefono pradžios ekranui (`apple-touch-icon`) ir naršyklės juostos spalva.
  - Failai `app/favicon.svg` ir `app/apple-touch-icon.png` įtraukti ir į ZIP paketus.
- 1 naujas naršyklės patikrinimas (iš viso 108). Ekrano vaizdas 143.

### Pataisyta
- **Sugeneruotos upės nebekerta ranka sudėtų ženklų:**
  - anksčiau upė buvo tikrinama tik prieš išlyginimą ir vingiavimą, todėl vingis kartais užlipdavo ant ženklo (atsitiktinai nepavykdavo patikrinimas „Upės … nekerta ranka sudėtų ženklų“);
  - dabar tikrinama ir galutinė upė: užkliuvusi ji nupjaunama ties ženklu (lieka žemupys);
  - tikrinami ir paslėptų sluoksnių ženklai;
  - patikrinta 15 perkūrimų iš eilės – 0 susikirtimų, upių skaičius nepakito.

## [1.26.0] – 2026-12-24

### Pridėta
- **Įvykiai ir laiko juosta** – nauja skiltis:
  - **naujas įvykis:** 12 tipų (mūšis, sukilimas, potvynis, maras, gaisras, karūnavimas, sutartis, įkūrimas, atradimas, pabaisa, žemės drebėjimas, kita), metai, pavadinimas; dedamas spustelėjus žemėlapyje į sluoksnį „Įvykiai“;
  - **laikas bet kuriam objektui** („Pažymėtas objektas“ → „Laikas“: nuo–iki);
  - **karo zonų būklių istorija:** metai ir būklė (užimta, vyksta mūšiai, atgauta), eilutės pridedamos, keičiamos, šalinamos;
  - **„Rodyti žemėlapį pagal datą“:**
    - slankiklis, metų laukelis, ▶ paleidimas;
    - rodoma tik tai, kas tais metais buvo; karo zonos – su tų metų būkle (ir legendoje);
    - akimirkos įvykiai matomi kelerius metus (nustatoma, numatyta 5);
    - metai žemėlapyje po kartušu, keičiama metų žymė;
  - **įvykių sąrašas** pagal metus: vykstantys paryškinti, spustelėjus – parodo vietą ir pažymi objektą;
  - neatsiradę ar išnykę objektai nespaudžiami.
- 3 nauji naršyklės patikrinimai (iš viso 107). Ekrano vaizdas 142.

### Pakeista
- README, README.en.md, ROADMAP („Įvykių sluoksnis“ ir „Karo zonų laiko juosta“ pažymėti atlikti).

## [1.25.0] – 2026-12-24

### Pridėta
- **„🪣 Visa sala“** skiltyje „Valstybės ir karo zonos“ – spustelėjus salą ar žemyną sukuriama valstybė:
  - laisva sala – tiksli kranto linija (tie patys taškai kaip sausumos);
  - sala su kitomis valstybėmis – užpildoma likusi laisva dalis (rastras, užpildymas, kontūras, supaprastinimas) be tarpų ir persidengimų;
  - siena su kaimynu imama iš jo sienos taškų, o galiniai taškai įterpiami ir į kaimyno sieną, todėl siena tikrai bendra;
  - pakrantė šiek tiek išplečiama į jūrą (bet ne link kitų salų ir ne į kaimynus), kad apkirpus pagal krantą neliktų tarpų;
  - jau užimtos vietos neperimamos.
- **Bendros sienos redagavimas vienu kartu** (valstybės ir karo zonos):
  - tempiant tašką kartu juda toje pačioje vietoje esantis kaimyno taškas;
  - naujas taškas ant bendros kraštinės įterpiamas abiem;
  - ištrintas taškas dingsta abiem.
- 3 nauji naršyklės patikrinimai (iš viso 104). Ekrano vaizdas 141.

### Pakeista
- README, README.en.md, ROADMAP („Valstybių sienos pagal kranto liniją“ pažymėta atlikta), skilties „Valstybės ir karo zonos“ paaiškinimas.

## [1.24.0] – 2026-12-24

### Pridėta
- **Miesto plano redagavimas** – mygtukas „✎ Redaguoti planą“ miesto plano lange:
  - **įrankiai:** žymėti ir tampyti, pastatas, medžiai (teptukas), gatvė, upė, ežeras, užrašas, trinti;
  - **paletė** pagal grupes: namai, pastatai, pilis ir gynyba (pilies vartai, bokštai, vartai, sienos, palisados), aikštės ir sodai, medžiai ir gamta, griuvėsiai; siūlomas dydis pagal tipą;
  - **pažymėtam:** pavadinimas, dydis, posūkis ([ ]), upės plotis, ištrynimas (Delete);
  - **pavadinti pastatai** sunumeruojami ir patenka į legendą „Svarbios vietos“;
  - **niekas nepersidengia:**
    - pastatas dedamas į artimiausią laisvą vietą, numestas ant kito pasislenka;
    - nauja gatvė, upė ar ežeras nuima po jais buvusius namus, medžius ir laukus;
    - medžiai nesodinami ant laukų ir vandens;
  - **atšaukimas** (Ctrl+Z, iki 60 žingsnių), „Atkurti sugeneruotą“ (du paspaudimai);
  - rankiniai pakeitimai saugomi su miestu; „Kitas variantas“ juos išmeta tik paspaudus du kartus.
- Miesto plane piešiami ežerai, papildomos upės (su tiltais), skersinės gatvės, užrašai ir pasukti pastatai.
- 6 nauji naršyklės patikrinimai (iš viso 101). Ekrano vaizdai 139–140.

### Pakeista
- **Sugeneruotas miesto planas:**
  - skersinės gatvės tarp namų (žiedai aplink aikštę) ir namai palei jas;
  - sienų bokštai ir vartai nebeužlipa ant namų;
  - bokštas prie vartų neberodomas;
  - prieplaukos išstumia ant jų stovėjusius namus.
- README ir README.en.md: paaiškinta, kur rasti suskleistą „Failai“ grupę; prie PDF nurodyta grupė „Failai“.

### Patikrinta
- 1.23.0 sujungta į `main` be GitHub CI (GitHub paskyra užblokuota dėl mokėjimo problemos); vietoje praėjo visi patikrinimai.

## [1.23.0] – 2026-12-24

### Pridėta
- **Terra incognita žaidėjams** – skiltis „Terra incognita (žaidėjams)“:
  - **nežinomos žemės:** žaidėjų vaizde neištirtos vietos uždengtos pergamentu su štrichais, po juo nematyti nei miestų, nei užrašų; žaidimo vedėjas mato viską, neištirta tik pritemdyta;
  - **atidengimas:** teptuku (tempiant), aplink pažymėtą objektą, palei suplanuotą kelionę; uždengimas teptuku, „Atidengti viską“, „Uždengti viską“; spindulys 20–2000 km; švelnūs kraštai;
  - **žaidėjų vaizdas** („Rodyti kaip žaidėjams“, `?player=1`, peržiūros režimas `?embed=1`):
    - neištirti objektai nespaudžiami;
    - kelionės sąrašuose – tik ištirtos gyvenvietės;
    - apžvalgos langelis paslėptas;
    - kompasas, legenda ir rėmas – virš rūko;
  - ištirtos sausumos procentas; atidengimas saugomas su projektu (ir bendrame serverio žemėlapyje);
  - veikia žemėlapio, pasaulio ir gaublio vaizduose.
- 3 nauji naršyklės patikrinimai (iš viso 96). Ekrano vaizdai 137–138.

### Pakeista
- Platesniame nei telefono, bet siauresniame nei 1800 px ekrane grupė „Failai“ iš pradžių suskleista, kad viršutinė juosta tilptų į vieną eilutę.

## [1.22.0] – 2026-12-24

### Pridėta
- **Kelionės planavimas** – skiltis „Kelionė“:
  - iš kur, į kur (pavadintos gyvenvietės) ir kaip: pėsčiomis, raitu, vežimu, laivu;
  - greičiausias maršrutas – A* paieška pagal laiką: keliais greičiausiai, ne keliu – pagal dangą (lygumos, kalvos, miškas, dykuma, kalnai, ledynai, pelkės); laivu – vandeniu;
  - atstumas, dienų skaičius, kiek kelio tenka kokiai dangai;
  - dienų sąrašas su nakvynėmis: jei paskutinėje dienos dalyje kelias eina pro gyvenvietę, nakvojama joje, kitaip – lauke; viena tinklelio atkarpa gali trukti kelias dienas;
  - maršrutas žemėlapyje su dienų žymomis, kurios nepersidengia; sukeisti kryptį, išsaugoti kaip liniją, išvalyti;
  - savi greičiai saugomi su projektu.
- **Ctrl (⌘) ir + / − / 0** keičia žemėlapio mastelį (vietoj viso puslapio artinimo naršyklėje).
- **Šoninė juosta suskleidžiama ir išskleidžiama** – mygtukas ☰ žemėlapio kampe arba klavišas `\`; būsena įsimenama, žemėlapio centras lieka vietoje.
- **Visas ekranas** – mygtukas ⛶ arba klavišas `F`; jei naršyklė neleidžia (pvz. įterptame puslapyje), paaiškinama.
- **PDF: A2, A1, A0** (iki ~13 200 px ilgajai kraštinei, ~280 dpi). Prieš piešiant patikrinama, kokio dydžio vaizdą naršyklė gali sukurti; jei per didelis – raiška sumažinama ir apie tai pranešama.
- 8 nauji naršyklės patikrinimai (iš viso 93). Ekrano vaizdas 136.

### Pataisyta
- Viršutinė juosta po PDF pridėjimo (1.21.0) lūždavo į dvi eilutes: popieriaus dydis dabar pasirenkamas meniu ant mygtuko „PDF ▾“.
- Pakeitimai, padaryti tiesiai artefakte, perkelti į saugyklą:
  - tamsūs išskleidžiamieji sąrašai su sava rodykle;
  - viršutinės juostos grupės „Įrankiai“ ir „Failai“ suskleidžiamos (būsena įsimenama) – suskleidus juosta telpa į vieną eilutę; telefone iš pradžių suskleistos, kad žemėlapiui liktų vietos;
  - pataisyta: paspaudus „Įrankiai“, nebeišjungiamas pasirinktas įrankis.

### Pakeista
- README ir README.en.md: PDF paminėtas prie miesto plano, mastelio juostos ir peržiūros režimo; nauji skyriai „Kelionės planavimas“.

### Patikrinta
- 1.21.0 sujungta į `main` be GitHub CI: GitHub Actions darbai nepaleidžiami, nes GitHub paskyra užblokuota dėl mokėjimo problemos („account is locked due to a billing issue“). Vietoje praėjo visi patikrinimai. Kol mokėjimas nesutvarkytas (*Settings → Billing and plans*), neveikia testai, ZIP paketų kūrimas („dist“) ir GitHub Pages.

## [1.21.0] – 2026-12-23

### Pridėta
- **PDF spausdinimui:**
  - mygtukas „PDF“ ir popieriaus dydis (A4 / A3) viršutinėje juostoje; miesto plano ir apylinkių lange – savas „PDF“;
  - vaizdas iš naujo nupiešiamas spaudos raiška (ilgoji kraštinė ~3300 px A4, ~4700 px A3, ~280 dpi) ir įdedamas į lapą su 10 mm paraštėmis; lapo padėtis – pagal vaizdo formą, proporcijos nekeičiamos;
  - miesto plano ir apylinkių PDF – tik lapas, be fono aplink;
  - PDF rašomas pačioje naršyklėje (JPEG lape, pavadinimas – PDF savybėse), be papildomų bibliotekų.
- 3 nauji naršyklės patikrinimai (iš viso 85): PDF struktūra (objektų poslinkiai, xref), raiška, lapo dydis ir proporcijos. Ekrano vaizdas 135.

### Pakeista
- README, README.en.md, ROADMAP (PDF eksportas pažymėtas atliktu).

## [1.20.0] – 2026-12-23

### Pakeista
- **Apylinkių žemėlapio keliai tiesiami A* paieška:**
  - vietos tinklelis 10 px langeliais;
  - kaina skaičiuojama pagal sausumos kaukę (ežerai ir jūra neįveikiami), kalnus (reljefo modelis, skeno kalnynai, kalnagūbriai), pakilimą, upes (kertamos su tiltu) ir esamus kelius (pigesni, todėl keliai jungiasi);
  - kelias į lapo kraštą veda į sausumos tašką ta kryptimi;
  - keliai supaprastinami ir išlyginami, bet nekerta vandens.
  
  Anksčiau nauji keliai buvo beveik tiesios linijos, kurios kirsdavo kalnus.
- README, README.en.md, ROADMAP.

### Pridėta
- Naršyklės patikrinimas „Apylinkių keliai (A*)“: 14 gyvenviečių apylinkėse nė vienas naujas kelias nekerta vandens (iš viso 82). Ekrano vaizdas 134.

## [1.19.0] – 2026-12-23

### Pridėta
- **Keliai aplenkia kliūtis** – A* paieška pagal dangos kainą:
  - visą pasaulį dengiantis kainų tinklelis (~25 km langeliai, sukuriamas per ~0,1 s): sausuma, ežerai ir jūra, upės, esami keliai, aukštis pagal reljefo modelį ir skeno kalnynai;
  - kelias eina aplink ežerus ir jūrą, vengia kalnų, renkasi perėjas (baudžiama už pakilimą), per upę – su tiltu, o prie esamų kelių prisijungia, užuot ėjęs greta;
  - kelias supaprastinamas ir išlyginamas, galai lieka gyvenvietėse; jei išlyginimas nukirstų kampą per įlanką, kelias lyginamas mažiau;
  - kelias netiesiamas, jei gyvenvietė už žemėlapio ribų arba toli nuo sausumos.
- **„Keliai aplenkia kliūtis (pagal reljefą)“** skiltyje „Ženklai“ (įjungta pagal nutylėjimą): nubrėžtas kelias ar takas veda pagal reljefą tarp jūsų taškų.
- Generuojant kaimus su keliais ir „Perkurti viską“ keliai tiesiami ta pačia paieška; per upes automatiškai dedami tiltai.
- 4 nauji naršyklės patikrinimai (iš viso 81): kelias apeina vandenį, perkūrus viską (3 kartus) keliai nekerta jūros ir ežerų, nubrėžtas kelias veda pagal reljefą. Ekrano vaizdas 133.

### Pakeista
- Sugeneruoti keliai nebėra beveik tiesios vingiuotos linijos per kalnus – jie seka reljefą.
- README.en.md suderintas su lietuvišku README:
  - funkcijų sąrašas papildytas svetainės paketu ir bendru žemėlapiu;
  - skaičiai atnaujinti, projekto struktūroje – `WEB.md`, `deploy/web/`, bendro žemėlapio API.
- README: projekto struktūroje nurodyta, kur saugomas bendras žemėlapis.

### Patikrinta
- „Paskelbti (GitHub Pages)“ vis dar nepavyksta, nes Pages saugykloje neįjungtas (*Settings → Pages → Source: GitHub Actions*).

## [1.18.0] – 2026-12-23

### Pridėta
- **Bendras žemėlapis serveryje** – visi, kas atidaro redaktorių serveryje, mato ir redaguoja tą patį žemėlapį:
  - skiltis „Bendras žemėlapis (serveris)“: „Įkelti iš serverio“, „Išsaugoti į serverį“, „Sinchronizuoti automatiškai“ (įrašoma po 2,5 s pauzės, kitų pakeitimai gaunami kas 15 s);
  - įrašyti galima tik su **raktu** (`CALDRITH_TOKEN`); be jo – tik skaityti;
  - **konfliktų aptikimas**: jei kažkas įrašė naujesnę versiją, niekas neperrašoma – „Įkelti naujesnę“ arba „Perrašyti savąja“;
  - serveris laiko 30 paskutinių versijų (`history/`); prieš įkeliant iš serverio, dabartinis žemėlapis išsaugomas kaip vietinė versija;
  - naujoje naršyklėje ir peržiūros režime (`?embed=1`) bendras žemėlapis įkeliamas automatiškai.
- `tools/serve.py`: API `GET /api/map/info`, `GET /api/map`, `PUT /api/map` (`Authorization: Bearer`, `If-Match`), `--data`, `--token`; atominis įrašymas.
- Diegimas:
  - `install.sh` sukuria raktą `/etc/caldrith.env` ir jį parodo;
  - systemd duomenys – `/var/lib/caldrith` (`StateDirectory`);
  - Docker – tomas `/data` ir `CALDRITH_TOKEN`.
- Testai: Python – serverio API (raktas, konfliktas, istorija, tik skaitymas); naršyklėje – 5 nauji (iš viso 77). Ekrano vaizdas 132.

### Pakeista
- README, README.en.md, SERVER.md, WEB.md – skyrius „Bendras žemėlapis“; ROADMAP – bendras išsaugojimas pažymėtas atliktu.

## [1.17.0] – 2026-12-23

### Pridėta
- **Paruošta perkelti į svetainę**:
  - **„⬇ Svetainei (ZIP)“** redaktoriuje, `tools/make_dist.py --web` ir GitHub Actions „dist“ (`caldrith-web-<versija>.zip`). Pakete `index.html` šaknyje, `icons/`, `maps/4k/`, `.htaccess` (Apache), `_headers` (Netlify / Cloudflare), `nginx-caldrith.conf`, `embed-example.html`, `WEB.md`.
  - **Nuorodos parametrai:** `?lang=` (kalba), `?view=flat|world|globe` (vaizdas), `?embed=1` (tik peržiūra – įdėti į kitą puslapį rėmeliu, be šoninės juostos ir redagavimo įrankių).
  - Visi keliai santykiniai: veikia ir domeno šaknyje, ir poaplankyje.
- **WEB.md** – perkėlimas į svetainę (cPanel / FTP, Netlify, Cloudflare Pages, GitHub Pages, nginx), įdėjimas į kitą puslapį (lietuviškai ir angliškai).
- **README.en.md** – visas README angliškai; README.md ir README.en.md susieti nuorodomis viršuje.
- 3 nauji naršyklės patikrinimai (iš viso 72); ekrano vaizdas 131.

### Pakeista
- README:
  - nauji skyriai „Svetainė“ (ir angliškai);
  - sąsajos tekstų skaičius (647).
- Anglų sąsajoje ikonų grupė „Aplinka“ dabar „Environment“ (anksčiau sutapo su „Apylinkės“ – „Surroundings“).

### Patikrinta
- Svetainės paketas išpakuotas į poaplankį ir atiduotas paprastu statiniu serveriu: ikonos, parametrai ir įdėjimas rėmeliu veikia be klaidų.
- „Paskelbti (GitHub Pages)“ vis dar nepavyksta, nes Pages saugykloje neįjungtas (*Settings → Pages → Source: GitHub Actions*).

## [1.16.0] – 2026-12-23

### Pridėta
- **Apylinkių žemėlapis**: pažymėjus gyvenvietę ar pilį – mygtukas „Apylinkės“; miesto plano lange galima perjungti tarp plano ir apylinkių.
  - Iš pasaulio duomenų: krantas ir ežerai (vingiuota pakrantė), upės, keliai, kaimyninės gyvenvietės, kalnai (skeno srityje – kur nupiešti), miškai, dykumos ir pelkės pagal klimatą.
  - Sukuriama: laukai, sodybos ir kaimeliai palei kelius, keliai į kaimynus, tiltai, malūnas. Jei gyvenvietės saloje nėra duomenyse, sala sukuriama.
  - Dydis pagal tipą (26–60 km spinduliu); „Kitas variantas“ ir PNG.
- 3 nauji naršyklės patikrinimai (iš viso 69); ekrano vaizdai 128–130.

### Pakeista
- README:
  - redaktorius adresu `neocristal.github.io/caldrith-planet` veikia tik įjungus GitHub Pages (*Settings → Pages → Source: GitHub Actions*);
  - kol Pages neįjungtas, darbo eiga „Paskelbti (GitHub Pages)“ baigiasi klaida „Get Pages site failed … Not Found“ – tai ne kodo klaida;
  - naujas skyrius „Apylinkių žemėlapis“.

## [1.15.0] – 2026-12-19

### Pridėta
- **Žemėlapio užrašai keičiasi pagal kalbą**:
  - `i18n/names.json` – 126 pavadinimai 5 kalbomis: aprašomieji išversti, jūros ir įlankos pilnai, kraštai ir miestai japoniškai katakana;
  - srovių pavadinimai sudaromi pagal kalbą;
  - užrašai pakeičiami ir SVG eksporte bei miesto plane;
  - pervadinus objektą, kai pasirinkta kita kalba, įrašomas vertimas, o lietuviškas originalas lieka;
  - sava kalba pavadinimus perima iš kalbos, iš kurios nukopijuota.
- **Suskleidžiamos šoninės juostos skiltys**: paspaudus antraštę (su Shift – visos skiltys, veikia ir klaviatūra); būsena įsimenama.
- **Pavadinimai išsaugomi rašant**, be Enter: sluoksnio pavadinimas, miesto aprašymo langas („Atšaukti“ grąžina pakeitimus), vertimų ir žemėlapio pavadinimų sąrašai.
- **Pavadinimo keitimas žemėlapyje**: dukart spustelėkite miesto vardą ar užrašą ir rašykite (Enter – baigti, Esc – atšaukti).
- 8 nauji naršyklės patikrinimai (iš viso 66).

### Pakeista
- README:
  - pilnas turinys (pridėti skyriai „Fizinis žemėlapis“, „Vandenynų srovės“, „Miestai: planas ir aprašymas“, „Testai“);
  - naujas skyrius „Šoninė juosta ir pavadinimų keitimas“;
  - GitHub paketo vieta (*Actions → dist → Artifacts → caldrith-planet-server*);
  - nauji ekrano vaizdai (126–127).

## [1.14.0] – 2026-12-19

### Pridėta
- **Paketas Linux serveriui (ZIP)**:
  - **Redaktoriuje** – skiltis „Serveris (Linux)“ → „⬇ Serverio paketas (ZIP)“. Pakete yra redaktorius su dabartiniu žemėlapiu kaip pradiniu, ikonos, `tools/serve.py`, `deploy/` ir Dockerfile. Jei norite, pridedami ir 4K kadrai iš naršyklės.
  - **GitHub Actions „dist“** – po kiekvieno pakeitimo `main` šakoje sukuria `caldrith-planet-<versija>.zip` (su 4K) ir `-lite.zip`; sukūrus laidą, juos prisega prie jos.
  - `tools/make_dist.py` – tas pats paketas vietoje.
- `deploy/install.sh` (įdiegimas į `/opt/caldrith`, systemd paslauga, prievadas keičiamas `PORT=`), `deploy/caldrith.service`, `Dockerfile`, `SERVER.md` (lietuviškai ir angliškai).
- Naujų tekstų vertimai į 5 kalbas (iš viso 638 tekstai).
- 3 nauji naršyklės patikrinimai (iš viso 58).

### Pakeista
- README:
  - įžanga su dabartine versija ir trumpu aprašu anglų kalba;
  - nauji skyriai „Linux serveris (ZIP)“ ir projekto struktūra;
  - „Kaip perstatyti“ papildyta skeno (`scan_features.py`), vertimų ir 4K žingsniais;
  - „Duomenų formatas“ – nauji laukai (`tr`, `carto.paint`, `carto.fstyle`, `mtns`, `scanbox`, kalbų saugykla);
  - atnaujinti „Žinomi apribojimai“ ir ekrano vaizdų skaičius (125).
- CI: kodo atsisiuntimas kartojamas iki 4 kartų, kai GitHub tinklas nutrūksta („RPC failed“).

## [1.13.0] – 2026-12-18

### Pridėta
- **Kalbos**: redaktorius lietuvių, anglų, lenkų, japonų, vokiečių ir prancūzų kalbomis (628 tekstai). Kalba pasirenkama viršutinėje juostoje; numatytoji – lietuvių.
- **Kalbos ir tekstai** (skiltis):
  - bet kurį sąsajos tekstą galima perrašyti bet kuria kalba, ir lietuvišką; yra paieška;
  - žemėlapio pavadinimai kiekviena kalba: bendrieji žodžiai (jūra, įlanka, sala, srovė) išverčiami savaime, savas vertimas įrašomas kiekvienam pavadinimui;
  - naujos kalbos pridėjimas (kodas, pavadinimas, iš kurios kalbos kopijuoti);
  - kalbos failo eksportas ir importas (JSON); pakeitimai saugomi atskirai nuo žemėlapio.
- Verčiama ir tai, kas piešiama ant žemėlapio: legenda, projekcijos aprašas, koordinačių raidės.
- `i18n/` – vertimų failai; `build.py` juos įdeda į `app/index.html`.
- 7 nauji naršyklės patikrinimai (iš viso 55).

## [1.12.1] – 2026-12-18

### Pakeista
- **Tapyta kartografija įjungiama savaime**, kai atidarote redaktorių. Tai vyksta vieną kartą, jei stilius dar nebuvo pasirinktas:
  - prieš pakeitimą automatiškai išsaugoma versija „prieš tapytą kartografiją“;
  - išimami seni išmėtyti gamtos ženklai;
  - jūros ženklai, kaimai, keliai ir jūsų pačių objektai lieka;
  - grąžinti galima per „Versijos“ arba išjungus *Kartografija → Tapytas žemėlapis*.
- Naršyklės testai: senojo ikonų stiliaus patikrinimai tapytą režimą išjungia; naujas patikrinimas „Naujame žemėlapyje tapyta kartografija įjungta“ – iš viso 48.

## [1.12.0] – 2026-12-18

### Pridėta
- **🎨 Perkurti kartografiją – tapytas žemėlapis**:
  - sausuma nudažoma akvarele pagal klimatą ir aukštį;
  - kalnai piešiami grandinėmis, miškai – masyvais, dar piešiamos kalvos, kopos ir pelkės;
  - ženklai nėra objektai: jie piešiami iš reljefo ir klimato pagal detalumo lygius. Artinant atsiranda smulkesnių kalnų ir medžių, tolinant jie tankėja ir susilieja;
  - ženklai nededami ant upių, kelių, miestų ir pavadinimų;
  - legendoje rodomi tapyti ženklai;
  - įjungiama ir išjungiama: *Kartografija → Tapytas žemėlapis*.
- **Ranka piešto skeno turinys** (`tools/scan_features.py`, `data/scan_features.json`):
  - 17 upių iš pilko pieštuko, ežerai, kalnynai iš juodo rašalo smailių, sienos;
  - 70 miestų su vardais pagal apskritimus (◎ – miestas, ○ – miestelis);
  - skeno srityje kalnai ir reljefas – tik ten, kur nupiešta; generuotos upės ir kaimai ten nededami.
- Seniau išsaugoti žemėlapiai vieną kartą gauna skeno upes, ežerus, sienas, miestus ir kalnus. Senos sutrupėjusios linijos paslėptos.
- `source/caldrith_scan_center_hi.webp` – centrinė skeno dalis didesne raiška.
- `maps/4k` perpieštas tapytu stiliumi. `render_4k.js` pagal nutylėjimą piešia tapytą žemėlapį, o `--icons` – senąjį.
- README: galerija „Kaip atrodo naujas žemėlapis“ (toli, vidutiniškai, arti, pasaulis, gaublys, skeno atpažinimas, 4K); nauji ekrano vaizdai `docs/screenshots/116–123`.
- 7 nauji naršyklės patikrinimai skenui ir tapytai kartografijai, 7 – ženklų dydžiams ir susidūrimams (iš viso 47); pytest testas skeno įrankiui (iš viso 9).

### Pataisyta
- **Ženklai keičiant mastelį**: gamtos ir jūros ženklai nebeauga be galo (anksčiau priartinus kopa siekė ~600 px) – visi dauginami iš to paties mastelio koeficiento, kuris ribojamas taip, kad didžiausias ženklas (ledynas, 160 km) būtų ne didesnis kaip 64 px; tarpusavio proporcijos išlieka. Nutolinus jie nebetampa 3 px taškeliais: mažiausiai 12 px (ir vandenyje), o kas netelpa – paslepiama. Gyvenviečių ženklai – ne mažesni kaip 14 px, sostinės ir kaimo santykis visada 1,6. Srities užrašai (pvz. „BRUKANAR“) ribojami iki 60 px.
- **Užrašai ir ženklai neužlipa vienas ant kito**: gyvenvietės dedamos pagal svarbą (sostinė → miestas → miestelis → kaimas → orientyrai), mažiau svarbi, užlipanti ant svarbesnės, tame mastelyje nerodoma. Užrašas ieško laisvos vietos aplink ženklą (po, virš, šonuose, įstrižai), neužlipa ant kitų užrašų ir ženklų, stengiasi nekirsti kelių, upių, sienų ir srities užrašų. Gamtos ženklai užleidžia vietą gyvenvietėms ir jų užrašams. Veikia plokščiame, pasaulio ir gaublio vaizduose.
- Tiesiant kelius gyvenvietės nebešalinamos nuo žemėlapio.
- Skeno miestai išdėstomi ta pačia ženklų ir užrašų tvarka: neužlipa vienas ant kito, vardai – tik ten, kur telpa.

## [1.11.0] – 2026-12-18

### Pridėta
- **Viduramžių pergamentas** (Kartografija → Stilius, numatytasis): pergamento tekstūra, dėmės, patamsėję kraštai, languota kraštinė, užsirietę pergamento kampai, pavadinimas ant juostos. Veikia visuose vaizduose ir 4K kadruose.
- **Išvalyti ir perkurti**:
  - „Išvalyti pažymėtus“ pašalina pasirinktas grupes (miestus, upes, kelius, gamtą, skeno linijas, valstybes, sroves, pavadinimus, savo objektus). Sausuma ir jūros lieka. Prieš valant automatiškai išsaugoma versija, Ctrl+Z viską grąžina.
  - „↻ Perkurti viską“ sugeneruoja naują reljefą, upes, gamtą, kaimus, miestelius ir miestus, kelius ir sroves.
- **Upės pagal reljefą**: teka nuo kalnų į jūrą ar ežerą (prioritetinis užliejimas ir nuotėkio kaupimas), su intakais, tolygiai po visas sausumas; ranka sudėtų ženklų nekerta.
- 4K kadrai ir lapo (skeno) projekcijoje, bet kokio dydžio: `maps/4k/L3_caldrith_skenas.webp` – ranka piešto žemėlapio sritis 2880×3840. `maps/4k` perpieštas nauju stiliumi su upėmis.
- 6 nauji naršyklės patikrinimai – iš viso 33.

## [1.10.0] – 2026-12-18

### Pridėta
- **4K žemėlapiai (WebP)**: skiltis „4K žemėlapiai (WebP)“ – „Visas pasaulis 4K“, „2×2“ (keturios dvigubai artimesnės dalys – kitas artinimo etapas), „Ši vieta 4K“. Kiekvienas kadras 3840×2160 WebP, saugomas naršyklėje (IndexedDB), atsisiunčiamas po vieną arba visi kartu ZIP su `manifest.json` (centras, ribos, km/px, tėvinis kadras).
- `maps/4k/`: pradinio žemėlapio 4K kadrai – pasaulis (L0), 4 ketvirčiai (L1), 8 sausumos kadrai (L2), Eruskul L3 ir L4; `tools/render_4k.js` juos perpiešia, `plan.json` – papildomos vietos.
- `tools/serve.py` – vietinis serveris prievade **31101** (redaktorius ir `/maps/` 4K žemėlapiai); juo naudojasi testai, `render_4k.js` ir CI.
- 4 nauji naršyklės patikrinimai (4K pasaulis, ekrano vaizdas po piešimo nepakitęs, 2×2 ir ZIP, be klaidų) – iš viso 27.

### Pataisyta
- 4K kadrai saugomi kaip `ArrayBuffer`, nes Safari/WebKit privačiame lange neįrašo `Blob` į IndexedDB (tada kadrai liktų tik atmintyje).

## [1.9.0] – 2026-12-14

### Pridėta
- **Failas kompiuteryje**: „Išsaugoti į failą…“ susieja žemėlapį su failu ir įrašo į jį kiekvieną pakeitimą (Chrome, Edge); „Atidaryti failą…“ įkelia projektą ir toliau rašo į tą patį failą; po perkrovimo – „Tęsti įrašymą“. Firefox ir Safari failas atsisiunčiamas ir atidaromas rankiniu būdu.
- **GitHub Pages**: redaktorius su ikonomis paskelbiamas po kiekvieno pakeitimo `main` šakoje.
- **Miestai pagal geografiją**: pakrantės miestas pritraukiamas prie kranto, uostas statomas tik ant kranto, miestas prie upės perkeliamas ant jos (upė dalija miestą pusiau, plane – ta pačia kryptimi kaip žemėlapyje, su tiltais). Tikrinama dedant, tempiant ir generuojant kaimus; skiltis „Miestai ir geografija“ su „Patikrinti miestus“ ir „Pataisyti visus“. Miesto plane nebepiešiama upė, kurios žemėlapyje nėra.
- **CI**: naršyklės testai Chromium, Firefox ir WebKit; patikra, ar `app/index.html` sutampa su `app_template.html`.
- 7 nauji naršyklės patikrinimai (įrašymas į failą ir atidarymas iš jo, miestai prie kranto ir ant upės) – iš viso 23.

### Pataisyta
- README: lapo aukštis `H` – 13 977 px, kaip redaktoriuje.
- Siaurame telefone (390 px) viršutinė mygtukų juosta nebetelpa į vieną eilutę ir keliasi žemyn, todėl puslapis neslenka į šoną (aptikta Firefox ir WebKit testuose).

## [1.8.0] – 2026-12-14

### Pridėta
- **Telefonai ir planšetės**: dviejų pirštų artinimas ir stumdymas, gaublio sukimas pirštu, ilgas paspaudimas – pridėti ikoną prie pažymėtų; kompaktiškesnis išdėstymas, legenda iš pradžių suskleista, trumpas projekcijos užrašas.
- **Lapo centras**: skiltyje „Planeta“ galima perkelti Caldrith lapo centrą į pasirinktą platumą ir ilgumą (pvz. 45° Š) – keičiasi klimatas, srovės, diena ir naktis.
- **SVG eksportas su ikonų piešiniais** (symbol + use, su posūkiu).
- **Atsarginis saugojimas IndexedDB**: jei žemėlapis netelpa į `localStorage`, jis saugomas ir atkuriamas iš IndexedDB.
- **Testai**: `tests/test_tools.py` (pytest, 8 testai) ir `tests/e2e/check.js` (Playwright, 16 patikrinimų).
- `SECURITY.md` užpildytas.

### Pataisyta
- Pasaulio vaizde valstybės ir karo zonos per 180° dienovidinį ir ties ašigaliu piešiamos teisingai; pavadinimas – teisingoje vietoje.
- Jutikliniame ekrane `setPointerCapture` klaida nebelaužia valdymo.

### Patikrinta
- Chromium: 16/16 patikrinimų; 20 000 ženklų – vienas kadras 46–82 ms.
- Firefox ir Safari (WebKit) **nepatikrinti** – šioje aplinkoje jų nėra.

## [1.7.1] – 2026-12-13

### Pakeista
- Mėnuliai pavadinti: **Aelira** (artimesnis, sidabrinis, sukasi prieš laikrodžio rodyklę) ir **Morrhūna** (tolimesnis, rusvas, sukasi priešinga kryptimi).

## [1.7.0] – 2026-12-13

### Pridėta
- **Dangus gaublio vaizde**: du mėnuliai – Mėnulis I arčiau (≈1,4 planetos spindulio, apsisuka per 22 s, prieš laikrodžio rodyklę), Mėnulis II toliau (≈2 spinduliai, 50 s, priešinga kryptimi), pakreiptos orbitos, mėnuliai pasislepia už planetos ir apšviesti iš saulės pusės.
- **Saulė**: toli esanti saulė, diena ir naktis ant gaublio su prieblandos juosta; para – 40 s; saulės aukštis pagal metų laiką.
- Skiltis „Dangus (gaublys)“: įjungti / išjungti mėnulius, orbitas, saulę, judėjimą; greitis ×0,2–×6.

## [1.6.0] – 2026-12-13

### Pridėta
- **Ikonų trynimas žemėlapyje**: pažymėjus ikoną prie jos atsiranda mygtukas „🗑 Ištrinti“; Shift + spustelėjimas – pažymėti kelias, Ctrl (⌘) + tempimas – pažymėti visas ikonas stačiakampyje (žemėlapio užrašai nežymimi); Delete ištrina visas pažymėtas; Ctrl+Z grąžina.
- **Gaublio sukimas su inercija**: metus gaublį jis sukasi toliau, lėtėja iki lėto pastovaus sukimosi; spustelėjus – sustoja.

## [1.5.0] – 2026-12-13

### Pridėta
- **Versijos**: išsaugojimas su data, laiku ir numeriu (v1, v2…), pasirinktinis pavadinimas; atkūrimas, atsisiuntimas, ištrynimas. Saugoma naršyklės IndexedDB. Automatinė versija prieš „Perkurti visą florą“, „Iš naujo“ ir prieš atkuriant (laikomos 10 paskutinių automatinių).
- **„↻ Perkurti visą florą“**: ištrina sugeneruotą gamtą (pasirinktinai ir teptuku barstytą reljefą), sukuria naują aukščių modelį ir iš naujo sudėlioja kalnų grandines, ledynus, kalvas, plokščiakalnius, miškus, dykumas, pelkes, jūros ženklus, kaimus ir kelius.
- Kalnai ir kalvos generatoriuje dedami pagal aukščių modelį (grandinės), sugeneruoti kalnai nebeįtakoja paties modelio.

### Pakeista
- Antras paspaudimas ant pasirinkto paletės ženklo jį atlaisvina ir grąžina „Žymėti“; Esc daro tą patį.

## [1.4.0] – 2026-12-13

### Pakeista
- **Ženklų dydis ir mastelis (derinimas)**: vienas pagrindo dydis piešimui ir skaičiavimams (anksčiau piešiniai buvo 25 % didesni nei skaičiuota ir išlįsdavo už kranto); dydis visada proporcingas žemės atstumui.
- **Apibendrinimas nutolinus**: ženklai retinami pagal mastelį (tarpas 22 px artinant – iki 90 px ties ~5 000 km liniuote); kiekvienas paliktas ženklas atstovauja šalia esantiems ir užima jų žemės plotą, bet neviršija tarpo ir savo sausumos. Iš toli – keli bendro vaizdo ženklai, artinant jų daugėja.
- Vandenynų srovės 50 % blankesnės ir plonesnės, rodyklės mažesnės ir retesnės; ženkliukai ir pavadinimai rodomi tik priartinus.

### Pataisyta
- Srovės nebekerta sausumos: kiekviena atkarpa tikrinama ir ties sausuma nutraukiama; esamos sugeneruotos srovės perskaičiuotos.

### Patikrinta (matavimas)
| km/px | ženklų ekrane | tikras ir nupieštas dydis (priartinus) | už kranto | persidengimų |
|---|---|---|---|---|
| 2 | visi | 1,00 | 0 | 0 |
| 6 | 85 % | 1,0–2,6 (apibendrinti) | 0 | 0 |
| 15 | 20 % | apibendrinti | 0 | 0 |
| 40 | 4 % | apibendrinti | 0 | 0 |
| 110 (~5 000 km liniuotė) | 11 | bendras vaizdas | 0 | 0 |

Srovės: 54 srovės, 8 535 tikrinti taškai, ant sausumos – 0.

## [1.3.4] – 2026-12-13

### Pridėta
- Šiltos ir šaltos srovės ženklai (paletė „Jūra“) ir ženkliukas kiekvienos srovės viduryje; paruošta pakeisti jūsų piešiniais (rūšys `curwarm`, `curcold`).

### Pataisyta
- Srovės nebedaro zigzagų prie krantų (sustoja grįžusios į aplankytą vietą).

## [1.3.3] – 2026-12-13

### Pataisyta
- Ženklai nebedingsta nutolinus: rodomi ne mažesni už įskaitomą dydį, bet ne didesni už sausumą, ant kurios stovi (kiekvienam ženklui apskaičiuojamas didžiausias telpantis dydis).
- Vandenynų srovės: sugeneruojamos automatiškai, jei jų dar nėra; daugiau srovių ir arčiau žemynų; storesnė linija, didelės užpildytos krypties rodyklės, užrašai „šilta“ / „šalta“.

## [1.3.2] – 2026-12-13

### Pakeista
- Gamtos ir jūros ženklai turi tikrąjį dydį kilometrais, vienodą nepriklausomai nuo priartinimo dedant (teptukas, žymeklis, generatorius); teptuko tarpai skaičiuojami pagal ženklo dydį; laukas „Dydis, km“; jau sudėti ženklai vieną kartą suvienodinami.

## [1.3.1] – 2026-12-13

### Pakeista
- Ženklų proporcijos: tikrasis dydis keičiantis masteliui, ženklas turi tilpti ant sausumos (jūros ženklai – vandenyje), seni per dideli ženklai sumažinami; miestų ir jūros ženklai mažesni.

## [1.3.0] – 2026-12-13

### Pridėta
- **Fizinis reljefas** – papildomas sluoksnis: sugeneruotas visos planetos aukščių ir gylių modelis, hipsometrinės spalvos, batimetrija, ledas, reljefo šešėlis; veikia visuose trijuose vaizduose; aukščių ir gylių skalės legendoje.
- **Vandenynų srovės**: generavimas pagal Žemės dėsningumus (pusiaujo, vakarų vėjų srovės, pakrančių šiltos ir šaltos srovės, sūkuriai), automatiniai pavadinimai, tekėjimo krypties rodyklės; šiltos ir šaltos srovės ranka.
- **Miestai**: piliulės mygtukai „Eiti į miestą“ ir „Aprašyti miestą“; sugeneruotas miesto planas iš miestų ikonų (siena ar palisada, vartai, bokštai, gatvės, aikštė, svarbūs pastatai, laukai, pakrantė ar upė pagal pasaulio žemėlapį); miesto aprašymo forma.
- SQLite: eksportas „Miestai (SQLite .sql)“ ir `tools/cities_to_sqlite.py`.

## [1.2.0] – 2026-12-13

### Pridėta
- Skaitinis mastelis (1 : …) ir projekcijos užrašas su iškraipymo paaiškinimu – žemėlapyje ir PNG.
- Kompaso rožė rodo tikrąją šiaurę ir gaublio vaizde.
- Apžvalgos įklija (visas pasaulis) su dabartinio vaizdo rėmu; spustelėjus – nuvažiuojama.
- Ženklų stilius „Standartiniai sutartiniai“: sostinė – žvaigždė, miestai – juodi taškai, kalnai – rudi ^^^.
- Sluoksnis „Gamtiniai pavadinimai“ (rudi).

### Pakeista
- Krantų, vandenynų ir ežerų ribos daug aiškesnės: tamsi kranto linija ir „vandens linijos“ palei krantą.
- Vandenų pavadinimai mėlyni, kraštų ir valstybių – juodi.

### Pataisyta
- Po žymekliais nebeatsiranda rožinis taškelis.

## [1.1.0] – 2026-12-13

### Pridėta
- **Ikonų sukimas**: du kartus spustelėjus ikoną – sukimo žiedas su ↺ / ↻ mygtukais (po 15°, su Shift po 5°) ir tempiama rankenėle; klavišai `[` ir `]`; laukas „Posūkis°“ skydelyje; posūkis išsaugomas ir eksportuojamas į GeoJSON (`rotation`).

## [1.0.0] – 2026-12-13

Pirmoji vieša versija repozitorijoje.

### Pridėta
- **Valstybės**: atskiras sluoksnis, kiekviena valstybė su savo spalva ir pavadinimu ploto centre; juoda brūkšnio–taško siena; spalva ir siena tik sausumoje; taškai prilimpa prie kranto ir kaimynų sienų.
- **Karo zonos**: zebra žymėjimas – raudona užimta, žalia atgauta, mėlyna vyksta mūšiai; būklė keičiama pažymėjus; visos būklės legendoje.
- **Miestų ikonos**: 267 piešinių ikonos (97 objektai) su vasaros, rudens ir žiemos variantais; sostinė, miestas, miestelis, kaimas, uostas, šventykla, tvirtovė, bokštas, postas, malūnas, kalvė, tiltas ir griuvėsiai piešiami šiais piešiniais; 8 paletės skyriai „Miestai: …“.
- Sostinė ir miestai piešiami stambiau už kaimus.
- Papildomi vasaros kvartalai žiemą ir rudenį rodomi artimiausio kvartalo variantu.
- Legenda susiskleidžia ir išsiskleidžia paspaudus antraštę.
- Dokumentacija: `README.md`, `CHANGELOG.md`, `ROADMAP.md`; projekto struktūra `app/`, `tools/`, `data/`, `source/`.

## [0.9.0] – 2026-12-13

### Pridėta
- **Aplinkos ikonos**: 153 piešinių ikonos (25 rūšys) iš dviejų lapų, atlasas `atlas.webp`; jos pakeičia linijinius ženklus paletėje, teptuke, generatoriuje ir legendoje; variantai parenkami atsitiktinai.
- Naujos rūšys: bangos, sūkurys, sala, uolos ir skardžiai, plokščiakalnis ir kanjonas.
- Generatorius: jūros ženklai (bangos, laivai, salelės, uolos, sūkuriai, pabaisos), dykumose plokščiakalniai ir griuvėsiai, miškuose retkarčiais paslaptingas miškas.
- Perjungiklis „Spalvotos piešinių ikonos“ – grįžti prie linijinių ženklų.
- `slice_icons.py`: lapų karpymas pagal tuščias eilutes ir stulpelius, fono nuėmimas, webp; `make_atlas.py`.

### Pakeista
- Pirmi du aplinkos lapai nenaudoti: vienas karpant suliejo kelias ikonas, kitas yra beveik jo kopija.

## [0.8.0] – 2026-12-13

### Pridėta
- **Vietos patikra**: prieš dedant tikrinama, kur jau yra ežerai, jūra, upės, keliai ir kiti ženklai; nieko nededama vienas ant kito. Žymeklis ant užimtos vietos perkeliamas į artimiausią laisvą.
- Upės ir keliai nuvalo savo vagą nuo dekoratyvinių ženklų.
- **Jūros srovės** ir **vėjai** su krypties rodyklėmis, **požeminės upės**.
- **Kelionės trukmė pagal reljefą** matuojant (kelias, lygumos, kalvos, miškas, dykuma, kalnai, ledynai, pelkė, jūra).
- **Pasaulio vaizdas** (lygiakraštė projekcija) – numatytasis; paskutinis vaizdas prisimenamas.
- Ikonų paruošimo įrankis ir ikonų įkėlimas iš `icons/manifest.json`.

## [0.7.0] – 2026-12-13

### Pridėta
- **Gamta pagal klimatą**: ledynai, tundra, taiga, mišrūs miškai, laukai, savanos, dykumos, atogrąžų miškai pagal platumą; klimato slankiklis ±20 %; kaimai ir keliai tarp jų.
- Ledyno, tundros, atogrąžų miško ir savanos ženklai.
- Patarimų langelis paslėptas po apvaliu „?“ mygtuku; veiksmų rezultatai rodomi trumpam.

### Pakeista
- Nutolinus teptuko ženklai išretinami pagal vietą ekrane – nebeužlipa vienas ant kito, bet kiekvienas masyvas išlaiko bent vieną ženklą.
- Prie ženklų nebeprirašomas jų rūšies pavadinimas (seni automatiniai užrašai nuimti).

## [0.6.0] – 2026-12-13

### Pridėta
- **Kelių tinklas**: galai prilimpa prie gyvenviečių ir kelių (sankryžos), tiltai ir brastos kertant upes; takai, jūrų maršrutai, sienos.
- 28 nauji ženklai: kelrodis, brasta, perkėla, pasienio postas, švyturys, laivas, rifai, žvejyba, jūrų pabaisa, apleista šachta, skaldykla, lentpjūvė, malūnas, kalvė, druska, rudens ir žiemos miškai, paslaptingas miškas, išdeginta žemė, krioklys, oazė, potvynis, akmenų ratas, anomalija ir kt.
- Rėmelis ir kartušas, metų laikai, „Terra incognita“, kelionės trukmė matuojant.
- Paletė suskirstyta skyriais.

## [0.5.0] – 2026-12-13

### Pridėta
- Pergamento spalvos sausumai ir jūrai, pakrantės šešėlis, jūros spalvos pasirinkimas.
- Ženklų dydis ir matomumas pagal mastelį; svarbesni lieka matomi ilgiau.
- Ženklai perpiešti senųjų žemėlapių maniera su variantais (kalnai, kalvos, miškai, pelkės, dykumos).

### Pataisyta
- Du persidengę sugeneruoti masyvai sulieti į vieną.

## [0.4.0] – 2026-12-13

### Pridėta
- **Teptukas**: masyvų barstymas (atsitiktinis tankis), upės su vingiais ir intakais, keliai.
- Kartografijos įrankiai: atstumo matavimas, laipsnių ir šešiakampių tinkleliai, legenda, kompasas, PNG.
- 29 sutartiniai ženklai ir upių bei kelių sluoksniai.

## [0.3.0] – 2026-12-12

### Pridėta
- Redagavimas ant gaublio.
- Sugeneruoti žemynai ir salos tolimojoje planetos pusėje.
- Šiaurinio žemyno nukirstas kraštas pakeistas natūraliu krantu.
- Visos planetos apskritimas plokščiame vaizde.
- Atsisiuntimas per platformos išsaugojimą.

### Pataisyta
- Žymeklių koordinatės (0–100) išdėstytos per visą lapą.

## [0.1.0] – 2026-12-12

### Pridėta
- Skenuoto žemėlapio vektorizavimas: sausuma, ežerai, sienos, upės, kalnai, 41 pavadinimas.
- Redaktorius: sluoksniai, taškų tampymas, teritorijos, linijos, užrašai, žymekliai, atšaukimas.
- Gaublys (planeta 30 % didesnė už Žemę), mastelis kilometrais.
- Eksportas: projektas, GeoJSON, Leaflet `data.json`, SVG; importas.
