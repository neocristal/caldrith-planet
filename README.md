# Caldrith planet — EnGarde vektorinis žemėlapis

_English version: [README.en.md](README.en.md)_

Fantastinio pasaulio **Caldrith** (EnGarde) vektorinis žemėlapio redaktorius ir gaublys. Ranka pieštas skenuotas žemėlapis paverstas vektoriais (krantai, ežerai, sienos, upės, kalnai, pavadinimai), o redaktorius leidžia jį taisyti, piešti naujas teritorijas, dėlioti reljefą, miestus, kelius, valstybes ir karo zonas ir peržiūrėti viską plokščiame žemėlapyje, pasaulio žemėlapyje ar ant sukamo gaublio.

Dabartinė versija – **1.31.0**:
- **tapyta viduramžių kartografija** – akvarelės sausuma, kalnų grandinės ir miškų masyvai, kurių artinant daugėja;
- ranka piešto skeno **upės, kalnai, sienos ir 70 miestų**;
- **4K WebP** žemėlapiai;
- redaktorius ir **žemėlapio užrašai 6 kalbomis** (lietuvių, anglų, lenkų, japonų, vokiečių, prancūzų), tekstus galima perrašyti ir pridėti savo kalbų;
- **ZIP paketas Linux serveriui** (prievadas 31101, systemd, Docker);
- **apylinkių žemėlapis** aplink bet kurią gyvenvietę ar pilį;
- **paruošta perkelti į svetainę** (statinis paketas, peržiūros režimas įdėti į kitą puslapį);
- **bendras žemėlapis serveryje** – visi mato ir redaguoja tą patį (su raktu, versijomis ir automatine sinchronizacija);
- **keliai aplenkia kliūtis** – ežerus, jūrą ir kalnus, eina per perėjas, per upes – tiltai; ir pasaulyje, ir apylinkių žemėlapyje;
- **PDF spausdinimui** – žemėlapis, miesto planas ir apylinkės A4–A0 lape spaudos raiška;
- **kelionės planavimas** – greičiausias maršrutas pėsčiomis, raitu, vežimu ar laivu, dienos ir nakvynės;
- **terra incognita** – žaidėjai mato tik ištirtas vietas, žaidimo vedėjas jas atidengia;
- **miesto plano redagavimas** – pastatai, pilis, medžiai, gatvės, upės, ežerai, užrašai, numeruotos svarbios vietos;
- **valstybė visai salai vienu spustelėjimu** ir bendros sienos, redaguojamos abiem valstybėms kartu;
- **įvykiai ir laiko juosta** – mūšiai, sukilimai, potvyniai su datomis, karo zonų būklių istorija, žemėlapis pagal pasirinktus metus;
- **miestų vardų patikra** – kiekvieno miesto vardas šalia skeno iškarpos, taisymas ir patvirtinimas;
- **šešiakampių duomenys** – danga, ištekliai, valdytojas ir pastaba kiekvienam šešiakampiui, spalvinimas ir valstybių suvestinė;
- **atsarginės kopijos** – bendro žemėlapio kopijos (JSON arba SQLite) į GitHub ir atkūrimas į serverį ([BACKUP.md](BACKUP.md));
- **gyvas miesto planas** – kalvos, upeliai, keliukai iki sodybų, kelrodžiai su kryptimi ir kitu miestu, metų laikas ir oras (ir apylinkėse), keturi išsaugomi variantai;
- **požemiai** – po miestais (iki 2 lygių) su slaptais išėjimais ir tuneliais į kitus miestus, atskiri (iki 6 lygių), redaguojami.

Viskas veikia naršyklėje, viename HTML faile (`app/index.html`) be jokių priklausomybių. Ikonos įkeliamos iš `app/icons/`.

> **English:** full documentation in [README.en.md](README.en.md). Caldrith is a browser-based fantasy world-map editor: a hand-drawn scan turned into an editable vector map with a painted medieval style, a world view and a globe, 4K WebP export, and a UI in Lithuanian, English, Polish, Japanese, German and French (switch in the top bar; any text can be rewritten and new languages added). Start it with `python3 tools/serve.py` and open <http://localhost:31101/>. To run it on a Linux server, use the editor's “Server package (ZIP)” button or the GitHub Actions *dist* artifact; see [SERVER.md](SERVER.md).

---

## Kaip atrodo naujas žemėlapis

Tapyta kartografija (1.12.0), sukurta iš ranka piešto skeno: kalnų grandinės ten, kur jos nupieštos, skeno upės ir 70 miestų su vardais, akvarelės sausuma, miškų masyvai, viduramžių pergamentas su užsirietusiais kampais.

| Visas lapas (toli) | Vidutinis priartinimas |
|---|---|
| ![Toli](docs/screenshots/116_paint_far.webp) | ![Vidutiniškai](docs/screenshots/117_paint_mid.webp) |
| **Arti – daugiau kalnų ir medžių** | **Pasaulio vaizdas** |
| ![Arti](docs/screenshots/118_paint_near.webp) | ![Pasaulis](docs/screenshots/120_paint_world.webp) |
| **Gaublys su mėnuliais** | **Skeno atpažinimas** (mėlyna – upės, ruda – kalnai, raudona – sienos, žalia – miestai) |
| ![Gaublys](docs/screenshots/121_paint_globe.webp) | ![Skenas](docs/screenshots/119_scan_features.webp) |
| **Ranka piešto žemėlapio sritis 4K** ([visas dydis](maps/4k/L3_caldrith_skenas.webp)) | **Visas pasaulis 4K** ([visas dydis](maps/4k/L0_pasaulis.webp)) |
| ![Skeno sritis 4K](docs/screenshots/122_paint_scan_4k.webp) | ![Pasaulis 4K](docs/screenshots/123_paint_world_4k.webp) |

Daugiau – [docs/screenshots](docs/screenshots/README.md) ir [maps/4k](maps/4k/).

## Ekrano vaizdai

| | |
|---|---|
| ![Pasaulio vaizdas su fiziniu reljefu ir vandenynų srovėmis](docs/screenshots/070_p1.webp) | ![Gaublys su mėnuliais Aelira ir Morrhūna, diena ir naktis](docs/screenshots/114_sk2.webp) |
| Pasaulio vaizdas: fizinis reljefas ir vandenynų srovės | Gaublys: mėnuliai, diena ir naktis |
| ![Kelių tinklas, sienos, rėmelis ir kartušas](docs/screenshots/036_g2.webp) | ![Valstybės ir karo zonos](docs/screenshots/060_s_1.webp) |
| Kelių tinklas, sienos, kartušas, legenda | Valstybės ir karo zonos (zebra) |
| ![Aplinkos ikonos žemyne](docs/screenshots/054_r3.webp) | ![Gamta ir ženklai pagal mastelį](docs/screenshots/103_fin_15.webp) |
| Aplinkos ikonos | Gamta pagal klimatą, ženklai pagal mastelį |
| ![Miestų ikonos vasarą](docs/screenshots/056_m1.webp) | ![Miestų ikonos žiemą](docs/screenshots/057_m2.webp) |
| Miestai vasarą | Tie patys miestai žiemą |
| ![Sugeneruotas miesto planas](docs/screenshots/074_cv1.webp) | ![Vektorizuotas skenas](docs/screenshots/009_wd_crop.webp) |
| Miesto planas („Eiti į miestą“) | Skeno vektorizavimas |

Visi kūrimo metu padaryti ekrano vaizdai (151) – [docs/screenshots](docs/screenshots/README.md). Naujausi – skyriuje [Kaip atrodo naujas žemėlapis](#kaip-atrodo-naujas-žemėlapis).

## Turinys

- [Kaip atrodo naujas žemėlapis](#kaip-atrodo-naujas-žemėlapis)
- [Ekrano vaizdai](#ekrano-vaizdai)
- [Greitas paleidimas](#greitas-paleidimas)
- [Planeta ir mastelis](#planeta-ir-mastelis)
- [Vaizdai](#vaizdai)
- [Įrankiai](#įrankiai)
- [Sluoksniai](#sluoksniai)
- [Ženklai ir ikonos](#ženklai-ir-ikonos)
- [Teptukas: reljefas, upės, keliai](#teptukas-reljefas-upės-keliai)
- [Išvalyti ir perkurti](#išvalyti-ir-perkurti)
- [Tapyta kartografija ir skenas](#tapyta-kartografija-ir-ranka-piešto-skeno-turinys)
- [Gamta pagal klimatą](#gamta-pagal-klimatą)
- [Valstybės ir karo zonos](#valstybės-ir-karo-zonos)
- [Fizinis žemėlapis (sluoksnis)](#fizinis-žemėlapis-sluoksnis)
- [Vandenynų srovės](#vandenynų-srovės)
- [Požemiai](#požemiai)
- [Šešiakampiai](#šešiakampiai)
- [Įvykiai ir laiko juosta](#įvykiai-ir-laiko-juosta)
- [Kelionės planavimas](#kelionės-planavimas)
- [Terra incognita (žaidėjams)](#terra-incognita-žaidėjams)
- [Miestai: planas ir aprašymas](#miestai-planas-ir-aprašymas)
  - [Plano aplinka, metų laikas ir oras](#plano-aplinka-metų-laikas-ir-oras)
  - [Miesto plano redagavimas](#miesto-plano-redagavimas)
- [Kartografija](#kartografija)
- [Vietos patikra (niekas neužlipa ant kito)](#vietos-patikra-niekas-neužlipa-ant-kito)
- [Mastelis ir retinimas](#mastelis-ir-retinimas)
- [Išsaugojimas, eksportas, importas](#išsaugojimas-eksportas-importas)
- [4K žemėlapiai (WebP)](#4k-žemėlapiai-webp)
- [Šoninė juosta ir pavadinimų keitimas](#šoninė-juosta-ir-pavadinimų-keitimas)
- [PDF spausdinimui](#pdf-spausdinimui)
- [Svetainė (perkelti į savo svetainę)](#svetainė-perkelti-į-savo-svetainę)
- [Linux serveris (ZIP)](#linux-serveris-zip)
  - [Bendras žemėlapis](#bendras-žemėlapis)
- [Kalbos ir tekstai](#kalbos-ir-tekstai)
- [Projekto struktūra](#projekto-struktūra)
- [Kaip perstatyti iš šaltinių](#kaip-perstatyti-iš-šaltinių)
- [Testai](#testai)
- [Duomenų formatas](#duomenų-formatas)
- [Žinomi apribojimai](#žinomi-apribojimai)
- [Licencija](#licencija)

---

## Greitas paleidimas

Paskelbtas redaktorius: <https://neocristal.github.io/caldrith-planet/>. Jis atnaujinamas po kiekvieno pakeitimo `main` šakoje, bet **veikia tik įjungus GitHub Pages**. Kol kas Pages saugykloje neįjungtas, todėl adresas neveikia.

Kaip įjungti: saugyklos **Settings → Pages → Build and deployment → Source: GitHub Actions**. Kol Pages neįjungtas, darbo eiga „Paskelbti (GitHub Pages)“ paskelbimą praleidžia ir parašo pastabą „GitHub Pages neįjungtas“ (anksčiau baigdavosi klaida „Get Pages site failed … Not Found“, o *Deployments → github-pages* rodė nesėkmes). Po kito pakeitimo `main` šakoje, arba paleidus *Actions → Paskelbti (GitHub Pages) → Run workflow*, redaktorius atsiras tuo adresu.

Kol Pages neįjungtas, redaktorių galima atidaryti artefakte, vietoje (žemiau), savo svetainėje (žr. [Svetainė](#svetainė-perkelti-į-savo-svetainę)) arba serveryje (žr. [Linux serveris (ZIP)](#linux-serveris-zip)).

Vietoje: ikonos įkeliamos per `fetch`, todėl puslapį reikia atidaryti per vietinį serverį (atidarius `index.html` tiesiai iš disko, ikonų nebus, bet žemėlapis veiks su linijiniais ženklais):

```bash
python3 tools/serve.py
```

Tada naršyklėje atidarykite <http://localhost:31101/> (4K žemėlapiai – <http://localhost:31101/maps/4k/>). Kitas prievadas: `--port N` arba `CALDRITH_PORT=N`; kad būtų pasiekiamas iš kitų tinklo kompiuterių – `--host 0.0.0.0`.

Savo Linux serveryje – žr. [Linux serveris (ZIP)](#linux-serveris-zip): atsisiųskite ZIP iš redaktoriaus arba GitHub ir paleiskite `python3 tools/serve.py --host 0.0.0.0` arba `sudo sh deploy/install.sh`.

## Planeta ir mastelis

| Parametras | Reikšmė |
|---|---|
| Spindulys | 8 282 km (Žemė × 1,3) |
| Pusiaujo ilgis | 52 039 km |
| Originalaus lapo aukštis | 150° lanko (≈ 21 683 km), keičiama skiltyje „Planeta“ |
| Lapo centras | numatytai 0° platumos, 0° ilgumos; skiltyje „Planeta“ galima perkelti (pvz. į 45° Š – vidutinio klimato juostą) |
| Vienas originalo pikselis (14 736 px plotis) | ≈ 1,55 km |

Lapas uždedamas ant rutulio azimutine vienodų atstumų projekcija, lapo centras – 0° ilgumos, 0° platumos. Visi plotai ir ilgiai skaičiuojami ant rutulio (didžiųjų apskritimų atstumai, sferinis plotas).

## Vaizdai

- **Pasaulis** (numatytasis) – lygiakraštė projekcija: ilguma horizontaliai −180…180°, platuma vertikaliai. Žemynai, kertantys 180° dienovidinį, rodomi abiejuose kraštuose; ašigalį dengiantys plotai užbaigiami teisingai.
- **Žemėlapis** – originalaus lapo vaizdas; brūkšninis rėmas rodo lapą, aplink jį – visa planeta (apskritimas, kurio kraštas – priešingas taškas).
- **Gaublys** – sukamas rutulys su laipsnių tinkleliu.

Visuose trijuose vaizduose galima redaguoti. Paskutinis pasirinktas vaizdas prisimenamas.

## Įrankiai

| Įrankis | Klavišas | Ką daro |
|---|---|---|
| Žymėti | V | Pažymėti objektą, tampyti taškus, dvigubas spustelėjimas ant kraštinės – naujas taškas, Delete – šalinti. Shift + tempimas perkelia visą objektą (plokščiame vaizde). |
| Teritorija | P | Daugiakampis: spustelėkite taškus, Enter arba dvigubas spustelėjimas – baigti, Esc – atšaukti. |
| Linija | L | Laužtė. |
| Užrašas | T | Tekstas su dydžiu ir posūkiu. |
| Žymeklis | M | Pasirinktas ženklas į spustelėtą vietą (galima dėti kelis iš eilės). |
| Teptukas | B | Tempiant išbarsto ženklus arba nutiesia upę, kelią, taką, sieną, srovę, vėją, požeminę upę. Žemėlapį stumti – dešiniu pelės klavišu. |
| Matuoti | R | Atstumas planetos paviršiumi ir kelionės trukmė pagal reljefą (maršrutą su nakvynėmis – žr. [Kelionės planavimas](#kelionės-planavimas)). |

**Ikonų trynimas**: pažymėkite ikoną ir spauskite prie jos atsiradusį „🗑 Ištrinti“ arba Delete. Kelias – Shift + spustelėjimas, plotą – Ctrl (⌘) + tempimas.

**Dangus**: gaublio vaizde – du mėnuliai, besisukantys priešingomis kryptimis – artimesnė sidabrinė Aelira ir tolimesnė rusva Morrhūna, ir saulė su diena, naktimi ir prieblanda; viską galima įjungti ir išjungti, keisti greitį (skiltis „Dangus (gaublys)“).

**Gaublys**: metus gaublį jis sukasi toliau ir lėtėja iki lėto sukimosi; spustelėjus – sustoja.

**Ikonų sukimas**: du kartus spustelėjus ikoną atsiranda sukimo žiedas – ↺ pasuka prieš laikrodžio rodyklę, ↻ pagal ją (po 15°, su Shift po 5°), rožinę rankenėlę galima tempti laisvai; tą patį daro klavišai `[` ir `]` bei laukas „Posūkis°“ skydelyje. Dar kartą du kartus spustelėjus – sukimo režimas baigiamas.

Grupės **„Įrankiai“** ir **„Failai“** viršutinėje juostoje suskleidžiamos (▸/▾), kad juosta tilptų į vieną eilutę. Ekrane, siauresniame nei 1800 px, „Failai“ (PNG, PDF, Eksportuoti, Importuoti, Iš naujo) iš pradžių suskleista – spauskite **„▸ Failai“**; telefone suskleistos abi grupės. Pasirinkimas įsimenamas. Atšaukti – Ctrl+Z, grąžinti – Ctrl+Y. Žemėlapio mastelis – Ctrl (⌘) ir + / − (Ctrl+0 – pradinis vaizdas); šie klavišai keičia žemėlapio, o ne viso puslapio mastelį. Dešiniajame žemėlapio kampe: **☰** – suskleisti ar išskleisti šoninę juostą (klavišas `\`, būsena įsimenama), **⛶** – visas ekranas (klavišas `F`). Patarimai slepiasi po apvaliu „?“ mygtuku.

## Sluoksniai

Kiekvienas sluoksnis turi pavadinimą, linijos ir užpildo spalvas, užpildo permatomumą, linijos storį, matomumą ir užraktą. Juos galima kurti, pervadinti, perstumti aukštyn ir žemyn, šalinti. Nauji objektai piešiami į pažymėtą sluoksnį.

Pradiniai sluoksniai: Sausuma, Naujos žemės (sugeneruotos), Ežerai ir vidaus jūros, Sienos/upės/kalnai (iš skeno), Valstybės, Karo zonos, Upės, Keliai, Takai, Jūrų maršrutai, Sienos ir ribos, Jūros srovės, Vėjai, Požeminės upės, Smulkios detalės, Reljefas, Gamta (sugeneruota), Terra incognita, Vandenų pavadinimai, Kraštų pavadinimai, Mano objektai.

## Ženklai ir ikonos

**Linijiniai (vektoriniai) ženklai** – 60+ senųjų žemėlapių stiliaus ženklų, suskirstytų skyriais: gyvenvietės, keliai ir ribos, jūra, ūkis ir ištekliai, reljefas, augalija ir klimatas, vandenys, nuotykiai ir orientyrai.

**Spalvotos piešinių ikonos** (`app/icons/`):

- **Aplinka** – 153 ikonos, 25 rūšys (`atlas.webp`): bangos, laivai, pabaisos, sūkuriai, salos, uolos jūroje, miškai, spygliuočiai, atogrąžų miškai, krūmynai, kalnai, ugnikalniai, ledynai, plokščiakalniai ir kanjonai, kalvos, urvai, dykumos, oazės, pelkės, ežerai ir kt.
- **Miestai** – 267 ikonos, 97 skirtingi objektai su **vasaros, rudens ir žiemos** variantais (`city_atlas.webp`): kvartalai, namai, pastatai (bažnyčios, karčemos, malūnai, kalvės…), aikštės, mūro sienos, palisados, griuvėsiai, gatvių dalys.

Kiekviena ikona priskirta rūšiai, todėl ji automatiškai tampa tos rūšies variantu – pavyzdžiui, „Kalnai“ piešiami vienu iš 13 kalnų piešinių, „Sostinė“ – įtvirtintu miestu, „Kaimas“ – trobele. Variantas parenkamas pagal objektą, todėl masyvai neatrodo vienodi. Kiekvieną ikoną galima pasirinkti ir atskirai iš išskleidžiamų paletės skyrių „Aplinka: …“ ir „Miestai: …“.

Pakeitus metų laiką, miestų ikonos persijungia į rudens arba žiemos variantą. Skiltyje „Kartografija“ galima grįžti prie linijinių ženklų.

Ženklai **nepasirašomi automatiškai** – ką jie reiškia, rodo legenda. Pavadinimą galima įrašyti pažymėjus ženklą.

## Teptukas: reljefas, upės, keliai

- **Masyvai** (miškas, kalnai, kalvos, pelkė, dykuma…) – tempiant ženklai išsibarsto atsitiktinai: kur tankiau, kur rečiau, pakraščiuose retėja. Plotis ir tankis keičiami slankikliais.
- **Upė** – tempiama nuo ištakų iki žiočių, vaga išsivingiuoja pati. Nuo šalia esančių kalnų, ugnikalnių, šaltinių, kalvų, miškų, pelkių ir ežerų atsiranda iki 6 intakų, įtekančių pasroviui.
- **Kelias / takas** – galai prilimpa prie gyvenviečių ir kitų objektų bei prie jau nutiestų kelių (susidaro sankryža). Kertant upę kelias gauna tiltą, takas – brastą.
- **Keliai aplenkia kliūtis (pagal reljefą)** – įjungta pagal nutylėjimą, žymimasis langelis skiltyje „Ženklai“. Nubrėžtas kelias ar takas veda tarp jūsų taškų pigiausiu keliu (A* paieška pagal dangos kainą):
  - aplink ežerus ir jūrą;
  - vengia kalnų: aukštumų pagal reljefo modelį ir skeno kalnynų;
  - pro perėjas, kur pakilimas mažiausias;
  - per upę – su tiltu;
  - prisijungia prie jau esančių kelių, o ne eina greta.
  
  Nubrėžkite apytikslį maršrutą – kelias pats suras, kaip praeiti. Ta pati paieška naudojama ir generuojant kaimus su keliais bei „Perkurti viską“, o apylinkių žemėlapyje – smulkesniu tinkleliu.

![Kelias aplenkia kalnus](docs/screenshots/133_roads_astar.webp)
- **Jūrų maršrutas** prilimpa prie uostų ir švyturių; **siena (riba)**, **jūros srovė** ir **vėjas** (su krypties rodyklėmis), **požeminė upė**.
- Upės ir keliai nuvalo savo vagą: ant jos užlipę dekoratyviniai ženklai nuimami.

## Išvalyti ir perkurti

Skiltis „Išvalyti ir perkurti“ (šoninėje juostoje, virš „Gamta pagal klimatą“):

- **Išvalyti pažymėtus** – pašalina pažymėtas grupes:
  - miestus, kaimus, pilis ir uostus;
  - upes;
  - kelius, takus ir jūrų maršrutus;
  - gamtos ir reljefo ženklus;
  - skeno linijas;
  - valstybes, sienas ir karo zonas;
  - sroves ir vėjus;
  - pavadinimus (iš pradžių nepažymėta);
  - „Mano objektus“ (iš pradžių nepažymėta).

  Sausuma, jūros ir ežerai lieka visada. Spaudžiama du kartus („Tikrai išvalyti?“). Prieš valant automatiškai išsaugoma versija, o Ctrl+Z viską grąžina.
- **↻ Perkurti viską** – sugeneruoja ir sudeda ant žemėlapio:
  - naują reljefą;
  - **upes pagal reljefą**: nuo kalnų žemyn į jūrą ar ežerą, su intakais, tolygiai po visas sausumas;
  - gamtą pagal klimatą;
  - kaimus, miestelius ir miestus (prie kranto ar ant upės);
  - kelius tarp gyvenviečių;
  - vandenynų sroves.

  Ženklai nededami ant upių ir kelių, o upės nekerta ranka sudėtų ženklų. Ranka sudėti objektai lieka.

## Tapyta kartografija ir ranka piešto skeno turinys

**🎨 Perkurti kartografiją** (skiltis „Išvalyti ir perkurti“) nupiešia viduramžių stiliaus tapytą žemėlapį, kaip senuose iliustruotuose žemėlapiuose:

- **sausuma nudažoma akvarele** pagal klimatą ir aukštį: žalios lygumos, gelsvos sausos žemės ir dykumos, tamsesni miškų plotai, balsvi kalnai, sniegas ir ledas;
- **kalnai piešiami grandinėmis**, o ne pavienėmis ikonomis. Ranka piešto skeno srityje jie stovi ten, kur nupiešti skene, kitur – pagal reljefą. Šviesus vakarinis šlaitas, šešėlinis rytinis su brūkšniais, aukščiausi su sniegu;
- **miškai** sudaro masyvus (lapuočių, spygliuočių, atogrąžų). Dar piešiamos kalvos, kopos ir pelkės;
- **artinant detalių daugėja**: atsiranda smulkesnių kalnų ir medžių, didieji užleidžia vietą smulkesniems. **Tolinant** ženklai mažėja, tankėja ir susilieja į vientisas grandines ir masyvus;
- ženklai nededami ant upių, kelių, miestų ir pavadinimų. Jūroje lieka laivai, pabaisos ir salelės;
- įjungti ar išjungti: *Kartografija → Tapytas žemėlapis*. Nuo 1.12.1 jis įjungtas savaime. Seniau išsaugotame žemėlapyje prieš tai išsaugoma versija, o seni išmėtyti gamtos ženklai išimami.

**Skeno turinys** – `tools/scan_features.py` (didelės raiškos centro skenas `source/caldrith_scan_center_hi.webp` → `data/scan_features.json`):

| Skene | Kaip atpažįstama | Žemėlapyje |
|---|---|---|
| Pilkas pieštukas | brūkšnio tamsumo mediana ≥ 96 | **17 upių** (sluoksnis „Upės“), užtušuoti **ežerai** |
| Juodo rašalo smailės | trumpų brūkšnių tankis | **kalnynai** (5 488 taškai) – reljefas ir kalnų grandinės |
| Ilgos juodos linijos | ne kalnynuose | **sienos** (sluoksnis „Sienos ir ribos“) |
| Apskritimai ◎ / ○ | ◎ – miestas, ○ – miestelis; vietą patikslina žiedo paieška | **70 miestų su vardais** (sluoksnis „Miestai (iš skeno)“) |

Skenas su žemėlapiu sutapdinamas automatiškai (SIFT + RANSAC; 1 skeno taškas ≈ 5,3 km). Senos sutrupėjusios linijos (sluoksniai „Sienos, upės, kalnai“, „Smulkios detalės“) paslėptos, bet liko sluoksnių sąraše.

Miestų vardai perskaityti iš skeno rankiniu būdu ir surašyti įrankyje (`CITIES`), nes automatinis teksto atpažinimas ranka rašytų smulkių vardų neįveikė. Jei kuris vardas netikslus, pataisykite jį ten arba redaktoriuje.

Skeno miestai tolumoje sumažėja ir neužlipa vienas ant kito, o vardai rodomi tik priartinus ir tik ten, kur telpa. Seniau išsaugoti žemėlapiai vieną kartą gauna skeno upes, ežerus, sienas, miestus ir kalnus.

![Tapytas žemėlapis](docs/screenshots/117_paint_mid.webp)

## Gamta pagal klimatą

Mygtukas **„↻ Perkurti visą florą“** viską ištrina ir sudėlioja iš naujo su nauju reljefu (kalnų grandinės pagal aukščių modelį). Mygtukas „Išdėstyti gamtą“ užpildo visas sausumas pagal platumą, kaip Žemėje:

| Juosta | Kas dedama |
|---|---|
| prie ašigalių | ledynai, tundra |
| subpoliarinė | tundra, žiemos miškas |
| taiga | spygliuočiai, laukai, pelkės |
| vidutinė | miškai (retkarčiais paslaptingi), laukai, kalvos |
| subtropikai | savanos, laukai, kalvos, dykumos |
| dykumų | dykumos, plokščiakalniai, oazės, griuvėsiai |
| pusiaujas | atogrąžų miškai, pelkės, savanos |

Slankiklis „Klimatas“ (−20 %…+20 %) pastumia juostas į šaltesnę arba šiltesnę pusę. Pasirinktinai sugeneruojami kaimai ir miesteliai su keliais tarp jų (taip pat ir iki jūsų miestų; keliai aplenkia vandenį ir kalnus, per upes – tiltai) bei jūros ženklai. Išdėstoma pagal tikrąjį plotą planetoje, todėl tolimoji pusė neperkraunama. Viskas dedama į atskirą sluoksnį ir pašalinama vienu mygtuku.

## Valstybės ir karo zonos

- **Valstybės** – atskiras sluoksnis. Mygtukas „+ Nauja valstybė“, tada taškai aplink teritoriją. Taškai prilimpa prie kranto ir kaimyninių sienų, todėl bendros sienos sutampa. Kiekviena valstybė turi savo spalvos atspalvį ir pavadinimą ploto centre. **Valstybės siena žymima juoda** brūkšnio–taško linija. Spalva ir siena rodomos tik sausumoje.
- **„🪣 Visa sala“** – spustelėkite salą ar žemyną:
  - jei saloje dar nėra valstybių, nauja valstybė gauna **tikslią kranto liniją**;
  - jei jau yra, užpildoma tik **likusi laisva dalis** be tarpų ir persidengimų, o siena su kaimynu imama **iš jo sienos taškų**;
  - jau užimtos vietos nebeperimamos.
- **Bendra siena redaguojama vienu kartu:**
  - tempiant sienos tašką, toje pačioje vietoje esantis kaimyninės valstybės ar karo zonos taškas juda kartu;
  - naujas taškas ant bendros kraštinės (dvigubas spustelėjimas) įterpiamas abiem;
  - ištrintas taškas (Delete) dingsta abiem.

![Visa sala: likusi žemyno dalis](docs/screenshots/141_states_fill.webp)
- **Karo zonos** – atskiras sluoksnis, zona žymima **zebra** (įstrižomis juostomis):
  - **raudona** – užimta;
  - **žalia** – atgauta;
  - **mėlyna** – vyksta mūšiai.

  Būklę galima keisti pažymėjus zoną. Legendoje rodomos visos valstybės ir karo zonų būklės.

## Fizinis žemėlapis (sluoksnis)

Mygtukas „Sukurti / perskaičiuoti fizinį sluoksnį“ (skiltis „Fizinis žemėlapis ir srovės“) prideda sluoksnį **„Fizinis reljefas (aukščiai ir gyliai)“**:

- visos planetos aukščių modelis 0,5° tinklelyje: sausuma kyla tolstant nuo kranto, kalnynai – iš „gūbrinio“ triukšmo ir iš jūsų kalnų, ugnikalnių, ledynų, kalvų ženklų;
- jūra gilėja tolstant nuo kranto (šelfas → gelmė), ežerai – seklūs;
- hipsometrinės spalvos: žalia (žemumos) → geltona → ruda → balta (> 4 000 m); batimetrija: šviesiai → tamsiai mėlyna; ledas aukštose platumose;
- reljefo šešėlis iš šiaurės vakarų; legendoje – aukščių ir gylių skalės.

Sluoksnis įjungiamas ir išjungiamas akute, ryškumas – „Užpildas“. Kai jis įjungtas, sausuma ir ežerai piešiami tik plonu kontūru. Pakeitus krantus ar kalnus, reljefą reikia perskaičiuoti tuo pačiu mygtuku.

## Vandenynų srovės

- **„Sugeneruoti vandenynų sroves“** – kaip Žemėje: prie pusiaujo srovės teka į vakarus, vidutinėse platumose – į rytus; atsitrenkusi į žemyną srovė pasuka palei krantą: į ašigalio pusę – **šilta** (raudona), į pusiaujo pusę – **šalta** (mėlyna). Taip susidaro sūkuriai.
- Kiekviena srovė gauna pavadinimą pagal artimiausią kraštą ar valstybę (pvz. „Šiltoji Aradijos srovė“); jei arti nieko nėra – sugalvotą.
- Rodyklės rodo tekėjimo kryptį; pavadinimas rašomas palei srovę.
- **„+ Šilta srovė“ / „+ Šalta srovė“** – nubrėžti ranka (tempiama ta kryptimi, kuria teka). Pažymėjus srovę galima pakeisti šiltą ir šaltą, pavadinimą.

## Požemiai

Senovėje po miestais kasdavo rūsius ir tunelius, kurie išeidavo už miesto sienų. Redaktoriuje požemius galima sugeneruoti ir pakoreguoti.

**Po miestu** (miesto plane – **„⛏ Požemiai“**) – iki **2 lygių**:

- 1 lygis – rūsiai po svarbiais pastatais (kripta po bažnyčia, slėptuvė po pilimi ar dvaru, kalėjimas po bokštu, sandėliai, karčemos rūsys), cisterna po aikšte, juos jungiantys koridoriai ir **slapti išėjimai už sienų**; blankus miesto plano šešėlis padeda orientuotis;
- 2 lygis – katakombos, kriptos, kalėjimas, šventykla; laiptai žemyn ir aukštyn sutampa;
- **tuneliai į kitus miestus** – dešinėje „Tuneliai į kitus miestus“ → pasirinkite miestą → „Sujungti“. Tunelis veda iki plano krašto to miesto kryptimi, su užrašu (kryptis, atstumas); ryšys abipusis – jis matyti ir kito miesto požemiuose.

**Atskiri požemiai** (pažymėkite bet kurį žemėlapio ženklą – griuvėsius, kalną, kasyklą, tvirtovę – ir spauskite **„⛏ Požemiai“**) – iki **6 lygių**: kambariai, salės, kriptos; giliau – urvai su netaisyklingais kraštais ir vingiuotomis perėjomis; kasyklose – šachtos ir vagonėliai; giliausiame lygyje – lobynas.

**Redagavimas** – kiekvienas lygis atskirai (mygtukai „1 2 …“, „Lygių“ – kiek jų):

- **Žymėti ir tampyti** – kambarius, koridorius, ženklus, užrašus; Delete – ištrinti; Ctrl+Z – atšaukti;
- **Kambarys** – tempkite stačiakampį (kambarys neužlipa ant kito); pažymėtam – rūšis ir pavadinimas (numeruojamas legendoje);
- **Koridorius** – spaudinėkite taškus, dukart spustelėkite ar Enter – baigti;
- **Ženklas** – laiptai, durys, slaptos durys, skrynia, karstas, šulinys, spąstai, aukuras, statula, grotos, kaulai, statinės, vagonėlis, išėjimas;
- **Užrašas**, **Trinti**, **Kitas variantas** (sugeneruoti iš naujo).

Legenda (kambarių rūšys ir ženklai) piešiama plane – prie ženklų užrašų nėra. Požemiai saugomi su žemėlapiu, eksportuojami į PNG ir PDF.

![Požemiai po miestu](docs/screenshots/148_underground_city.webp)
![Atskiri požemiai – urvai](docs/screenshots/149_dungeon_caves.webp)

## Šešiakampiai

Skiltyje **„Šešiakampiai“** kiekvienam tinklelio šešiakampiui (~150 km pločio, Q/R numeriai kaip apačioje) galima priskirti duomenis žaidimui:

- **Danga** nustatoma **automatiškai pagal žemėlapį**: lygumos, miškas, kalvos, kalnai, dykuma, pelkė, ledynai, vanduo; tapytame žemėlapyje – pagal jo klimatą. Ją galima pakeisti, pvz. į „Dirbamos žemės“.
- **Valdytojas** – automatiškai **pagal valstybės ribas**; galima nurodyti kitą valstybę, „Niekieno“ arba įrašyti savo (pvz. „Laisvasis miestas“, gentis).
- **Ištekliai** – 12 rūšių: 🪵 mediena, 🌾 grūdai, ⛏️ geležis, 🪙 auksas, 🪨 akmuo, 🐟 žuvis, 🧂 druska, 🍇 vynas, 🐎 arkliai, 🌶️ prieskoniai, 💎 brangakmeniai, 🦊 kailiai. Priartinus jų ženklai rodomi šešiakampių centruose.
- **Pastaba** – laisvas tekstas.

Kaip naudotis:

- **„⬡ Šešiakampis“** – spustelėkite šešiakampį žemėlapyje, ir jo duomenys atsiras skiltyje.
- **„Dažyti tempiant“** – pažymėto šešiakampio danga, valdytojas ir ištekliai tempiant perkeliami ant kitų.
- **„Grąžinti automatines reikšmes“** – išmeta rankinius pakeitimus.
- **Spalvinti:** pagal dangą, pagal valdytoją arba kur yra išteklių – visuose vaizduose (žemėlapyje, pasaulyje, gaublyje).
- **Suvestinė** pagal valstybes: kiek šešiakampių, apytikslis plotas ir ištekliai (pvz. „Daglaga: 5340 šešiak. (~83,5 mln. km²) · ⛏️4 🪙1“).
- Saugoma tik tai, ką pakeitėte ranka; automatinės reikšmės persiskaičiuoja, kai keičiasi žemėlapis.

![Šešiakampių duomenys](docs/screenshots/145_hexes.webp)

## Įvykiai ir laiko juosta

Skiltyje **„Įvykiai ir laiko juosta“**:

- **Naujas įvykis:**
  - pasirinkite tipą (⚔️ mūšis, ✊ sukilimas, 🌊 potvynis, ☠️ maras, 🔥 gaisras, 👑 karūnavimas, 📜 sutartis, 🏰 įkūrimas, 🧭 atradimas, 🐉 pabaisa, 🌋 žemės drebėjimas, ⭐ kita);
  - įrašykite metus ir pavadinimą, paspauskite **„+ Padėti žemėlapyje“** ir spustelėkite vietą;
  - įvykis atsiranda sluoksnyje „Įvykiai“.
- **Laikas bet kuriam objektui:**
  - pažymėję miestą, valstybę, kelią ar seną ženklą (pvz. „Mūšis prie Britalijos“), skiltyje „Pažymėtas objektas“ įrašykite **nuo** ir **iki** kokių metų jis buvo;
  - **karo zonai** – **būklių istorija**: „+ Būklė nuo metų“ prideda eilutę (užimta → vyksta mūšiai → atgauta).
- **„Rodyti žemėlapį pagal datą“:**
  - slankiklis ir metų laukelis; ▶ leidžia laiką;
  - žemėlapyje rodoma tik tai, kas tais metais buvo: miestai ir valstybės – nuo įkūrimo iki žlugimo, karo zonos – su tų metų būkle (ir legendoje);
  - įvykiai (mūšiai, potvyniai…) rodomi kelerius metus po jų (nustatymuose, numatyta 5);
  - dabartiniai metai rodomi žemėlapyje po kartušu; **metų žymė** (pvz. „m.“, „IC“, „po Užtvindymo“) keičiama.
- **Įvykių sąrašas** – visi objektai su datomis pagal metus; pasirinktais metais vykstantys paryškinti; spustelėjus – žemėlapis parodo vietą ir objektą pažymi.
- Veikia visuose vaizduose; datos saugomos su projektu (ir bendrame serverio žemėlapyje).

![Laiko juosta](docs/screenshots/142_timeline.webp)

## Kelionės planavimas

Skiltyje **„Kelionė“** pasirinkite, **iš** kur ir **į** kur keliauti (pavadintos gyvenvietės) ir **kaip**: pėsčiomis, raitu, vežimu ar laivu. Paspaudus **„Planuoti kelionę“**:

- surandamas **greičiausias maršrutas** (A* paieška pagal laiką): keliais greičiausiai; lygumomis, kalvomis, mišku, dykuma, kalnais, ledynais ir pelkėmis – vis lėčiau. Laivu – vandeniu tarp pakrantės vietų;
- parodoma: **atstumas**, **dienų skaičius** ir kiek kelio tenka kokiai dangai;
- **dienų sąrašas su nakvynėmis**: jei paskutinėje dienos dalyje kelias eina pro gyvenvietę, nakvojama joje (diena trumpesnė), kitaip – lauke;
- maršrutas nupiešiamas žemėlapyje su dienų žymomis (A – pradžia, B – tikslas); žymos nepersidengia – tolinant rodoma mažiau;
- **⇄** – sukeisti kryptį; **„Išsaugoti“** – maršrutas įrašomas kaip linija sluoksnyje „Linijos“; **„Išvalyti“** – nuimti nuo žemėlapio.

**Greičiai** (km per dieną keliu): pėsčiomis 30, raitu 50, vežimu 35, laivu 120. Juos galima keisti; jie saugomi su projektu. Jei sausuma vietų nesujungia, siūloma rinktis laivą.

![Kelionės maršrutas](docs/screenshots/136_trip.webp)

## Terra incognita (žaidėjams)

Skiltyje **„Terra incognita (žaidėjams)“** įjungiamos **nežinomos žemės**: žaidėjai mato tik ištirtas vietas, o neištirtas dengia pergamentas su štrichais. Po juo nematyti nei miestų, nei užrašų.

- **Žaidimo vedėjas** mato visą žemėlapį, tik neištirtos vietos pritemdytos. Langelis **„Rodyti kaip žaidėjams“** parodo tikrą žaidėjų vaizdą.
- **Atidengti:**
  - **teptuku** – tempiant per žemėlapį;
  - **aplink pažymėtą** objektą – miestą, liniją ar plotą;
  - **palei kelionę** – palei suplanuotą maršrutą (žr. [Kelionės planavimas](#kelionės-planavimas)).
  
  Spindulys – 20–2000 km. **„Uždengti teptuku“** vietą vėl paslepia; **„Atidengti viską“** / **„Uždengti viską“**. Esc baigia teptuką, Ctrl+Z atšaukia.
- **Žaidėjų vaizde:**
  - neištirti objektai nespaudžiami;
  - kelionės sąrašuose – tik ištirtos gyvenvietės;
  - apžvalgos langelis paslėptas.
  
  Kompasas, legenda ir rėmas lieka.
- Skiltis rodo, kiek sausumos ištirta (procentais).
- **Žaidėjams duokite nuorodą** su `?player=1` arba peržiūros režimą `?embed=1` (žr. [Svetainė](#svetainė-perkelti-į-savo-svetainę)). Atidengimas saugomas su projektu. Su [bendru žemėlapiu](#bendras-žemėlapis) žaidėjai pamato naujai atidengtas vietas per ~15 s.
- Veikia visuose vaizduose: žemėlapyje, pasaulyje ir gaublyje.

| Žaidėjų vaizdas | Žaidimo vedėjo vaizdas |
|---|---|
| ![Žaidėjų vaizdas](docs/screenshots/137_fog_players.webp) | ![Žaidimo vedėjo vaizdas](docs/screenshots/138_fog_gm.webp) |

## Miestai: planas ir aprašymas

Pažymėjus miestą (sostinę, miestą, miestelį, kaimą, uostą, tvirtovę ar kvartalo ikoną), po juo atsiranda du piliulės formos mygtukai:

- **„Eiti į miestą“** – sugeneruojamas miesto planas iš miestų ikonų: aikštė centre, gatvės iš jos, mūro siena su bokštais ir vartais (sostinė, miestas, uostas, tvirtovė) arba palisada (miestelis), namai palei gatves ir tarp jų, svarbūs pastatai (bažnyčia, rotušė, karčema, kalvė, arena…), laukai ir sodybos už sienos. Jei miestas pasaulio žemėlapyje stovi prie jūros ar ežero, plane vanduo atsiranda toje pačioje pusėje (su prieplaukomis ir laivais); upė – su tiltais ir malūnu. Niekas neužlipa ant kito. „Kitas variantas“ – kitas išdėstymas; PNG – paveikslas, PDF – spausdinimui (A4–A0). Planas atkuriamas iš sėklos, todėl išlieka tas pats.
- **„Aprašyti miestą“** – pavadinimas, tipas, gyventojai, valdovas, valstybė (nustatoma automatiškai pagal valstybių sluoksnį), frakcijos ir gildijos, prekės ir ištekliai, gynyba, istorija, pastabos žaidimo vedėjui.

Aprašymai saugomi kartu su žemėlapiu (projekto JSON, laukas `cities`). **SQLite**: redaktoriuje „Eksportuoti → Miestai (SQLite .sql)“ arba `python tools/cities_to_sqlite.py projektas.json caldrith.db`.


### Plano aplinka, metų laikas ir oras

Aplink miestą – ne vienoda spalva, o kraštovaizdis:

- **kalvos ir kalnai** – senoviškais kauburiais su šešėlio brūkšneliais; ten, kur pasaulio žemėlapyje aplink miestą kalvos ar kalnai, jų daugiau ir jie didesni;
- **upeliai** – nuo kalvų ar plano krašto į upę, ežerą, tvenkinį ar jūrą, su lieptais per kelius; **tvenkinys**, jei plane nėra ežero; **pelkės**, jei jos yra aplink miestą;
- **miško žemė** po medžių grupėmis;
- **keliukai iki kiekvienos sodybos** už sienų – nuo artimiausio kelio, gatvės ar kito keliuko, aplenkiant pastatus;
- **kelrodžiai** ten, kur kelias išeina už plano: medinis stulpas su lentelėmis, akmeninis riboženklis arba vikingų runų akmuo. Ant lentelės – kryptis (rodyklė ir pasaulio šalis) ir kur kelias veda: artimiausias miestas ar kaimas ta kryptimi su atstumu, kita valstybė arba jūra.

Dešinėje, po miesto duomenimis:

- **Metų laikas** – pagal žemėlapį, pavasaris, vasara, ruduo arba žiema. Keičiasi žolė, laukai (žali, prinokę, ražienos, arimai, apsnigti), vanduo, keliai, aikštė, medžiai (rudenį – rudeniniai, žiemą – apsnigti) ir namų stogai.
- **Oras** – giedra, debesuota, lietus, rūkas, sninga arba audra (su žaibu).

Abu nustatymai saugomi su miestu ir patenka į PNG ir PDF.

Tie patys nustatymai galioja ir **apylinkių žemėlapiui**: sausuma, laukai, vanduo, keliai, kalnai ir miškai (rudenį – rudeniniai, žiemą – apsnigti), sodybos ir oras.

![Apylinkės rudenį](docs/screenshots/150_env_autumn.webp)
![Apylinkės žiemą](docs/screenshots/151_env_winter_snow.webp)

**Variantai.** „Kitas variantas“ nebeištrina ankstesnio plano: saugomas **pirmasis** ir **trys paskesni** variantai su visais rankiniais pakeitimais (✎). Dešinėje – mygtukai „1 2 3 4“ perjungti tarp jų.

![Miesto planas rudenį](docs/screenshots/146_city_autumn.webp)
![Tas pats miestas žiemą](docs/screenshots/147_city_winter_snow.webp)

### Miesto plano redagavimas

Miesto plano lange mygtukas **„✎ Redaguoti planą“** (viršuje arba langelyje „✎ Miestą galite koreguoti patys“ dešinėje, po miesto duomenimis) atveria redaktorių. Sugeneruotą planą galima keisti, kaip norite – kaip senuose miestų planuose:

- **Žymėti ir tampyti:**
  - pastatą, užrašą, gatvę, upę ar ežerą galima pertempti;
  - **Delete** – ištrinti, **[** ir **]** – pasukti, **+** ir **−** – dydis;
  - skydelyje: pavadinimas, dydis, posūkis (upei – plotis).
- **Pastatas** – paletė pagal grupes: namai, pastatai (bažnyčia, užeiga, turgaus halė, malūnas…), **pilis ir gynyba** (pilies vartai, bokštai, vartai, sienos, palisados), aikštės ir sodai, medžiai ir gamta, griuvėsiai. Siūlomas dydis pagal tipą (pilis didesnė).
- **Medžiai** – teptukas: tempiant pasodinami medžiai ar miškas.
- **Gatvė**, **Upė**, **Ežeras** – spaudžiant taškus (Enter arba dvigubas spustelėjimas – baigti). Kur gatvė kerta upę – tiltas.
- **Užrašas** – laisvas tekstas plane (vietovardis, kvartalas); dydis keičiamas.
- **Pavadinti pastatai** gauna numerį ir patenka į legendą **„Svarbios vietos“** plano kampe.
- **Niekas nepersidengia:**
  - pastatas dedamas į artimiausią laisvą vietą;
  - numestas ant kito – pasislenka;
  - nauja gatvė, upė ar ežeras nuima po jais buvusius namus, medžius ir laukus (Ctrl+Z – grąžinti);
  - medžiai nesodinami ant laukų ir vandens.
- **Atšaukti** (Ctrl+Z), **„Atkurti sugeneruotą“** (paspaudus du kartus).
- **Saugojimas:** rankiniai pakeitimai saugomi su miestu (projekte, versijose, bendrame serverio žemėlapyje). „Kitas variantas“ juos išmeta tik paspaudus du kartus.
- Sugeneruotame plane dabar yra ir **skersinės gatvės tarp namų** (žiedai aplink aikštę), o sienų bokštai ir vartai neužlipa ant namų.

| Redaktorius | Sugeneruotas planas |
|---|---|
| ![Miesto plano redaktorius](docs/screenshots/139_city_editor.webp) | ![Gatvės tarp namų](docs/screenshots/140_city_streets.webp) |

### Apylinkių žemėlapis

Pažymėjus bet kurią gyvenvietę ar pilį (sostinę, miestą, miestelį, kaimą, tvirtovę, uostą), atsiranda mygtukas **„Apylinkės“**. Miesto plano lange jis perjungia į apylinkes ir atgal. Atsidaro išsamus vietovės aplink ją žemėlapis:

- **iš pasaulio duomenų:**
  - tikras krantas ir ežerai su vingiuota, gamtiška pakrante;
  - upės ir keliai;
  - kaimyninės gyvenvietės su vardais;
  - kalnai: skeno srityje – kur nupiešti, kitur – pagal reljefą;
  - miškai, dykumos ir pelkės pagal klimatą;
- **sukuriama:**
  - laukų lopinėliai aplink gyvenvietę;
  - sodybos ir kaimeliai palei kelius;
  - keliai į kaimynus ir į kraštus – A* paieška aplink ežerus ir jūrą, vengiant kalnų, per perėjas; nauji keliai jungiasi su esamais;
  - tiltai, kur kelias kerta upę;
  - malūnas prie upės;
- **dydis pagal tipą:** sostinė – 60 km spinduliu, miestas – 50 km, miestelis – 38 km, tvirtovė – 32 km, kaimas – 26 km;
- jei gyvenvietė stovi saloje, kurios pasaulio duomenyse nėra, sala sukuriama;
- **„Kitas variantas“** – kitas išdėstymas (sėkla saugoma su miestu); **PNG** – atsisiųsti (`apylinkes_<vardas>.png`); **PDF** – spausdinimui (A4–A0).

![Engoros apylinkės](docs/screenshots/128_env_engora.webp)

![Kalidaro apylinkės: keliai tarp kalnų](docs/screenshots/134_env_roads_kalidar.webp)

## Kartografija

- Kompaso rožė, rėmelis su kampų ornamentais ir kartušas su žemėlapio pavadinimu.
- Mastelio liniuotė kilometrais ir santykinis mastelis (pvz. 1 : 15 mln.).
- Laipsnių tinklelis su skaičiais; šešiakampių tinklelis (50 px, toks pat kaip pradiniame Leaflet žemėlapyje, apačioje rodomas Q/R numeris).
- Automatinė legenda iš panaudotų ženklų ir matomų sluoksnių; paspaudus jos antraštę, legenda susiskleidžia ir išsiskleidžia.
- Metų laikas (vasara, ruduo, žiema) – keičiasi sausumos ir medžių atspalviai bei miestų ikonos.
- Pergamento paletė; jūros spalva keičiama.
- „Terra incognita“ – štrichuotas neištirtų plotų sluoksnis (rankomis piešiami plotai); žaidėjams skirtas rūkas – žr. [Terra incognita (žaidėjams)](#terra-incognita-žaidėjams).
- **Kelionės trukmė**: matuojant maršrutas skaidomas kas ~20 km ir kiekvienoje vietoje nustatoma danga (kelias, lyguma, kalvos, miškas, dykuma, kalnai, ledynai, pelkė, jūra). Greičiai km per dieną (pėsčiomis / raitomis): keliu 30/50, lygumomis 25/40, kalvomis 20/30, mišku 18/24, dykuma 15/22, kalnais 12/14, ledynais 10/10, pelkėmis 8/8, jūra laivu 120.

**Viduramžių pergamentas** (Kartografija → Stilius, numatytasis): pergamento tekstūra su dėmėmis ir patamsėjusiais kraštais, languota senųjų žemėlapių kraštinė, užsirietę pergamento kampai ir pavadinimas ant juostos su susuktais galais. „Paprastas rėmelis“ – ankstesnis vaizdas.

### Atitiktis kartografijos reikalavimams

| Reikalavimas | Kaip įgyvendinta |
|---|---|
| Mastelis | Liniuotė kilometrais ir skaitinis santykis (pvz. 1 : 24 000 000) žemėlapyje, taip pat ir PNG paveiksle bei PDF |
| Legenda | Automatinė, iš panaudotų ženklų ir sluoksnių; susiskleidžia |
| Koordinačių sistema | Ilguma ir platuma: laipsnių tinklelis su skaičiais, žymeklio koordinatės apačioje; šešiakampių tinklelis |
| Krypties rodyklė | Kompaso rožė, pasukta į tikrąją šiaurę (plokščiame ir gaublio vaizde šiaurė ne visada į viršų) |
| Projekcija | Užrašas apačioje: projekcijos pavadinimas ir kaip ji iškraipo |
| Pavadinimas | Kartušas viršuje |
| Užrašų spalvos | Vandenys – mėlyni, kraštai ir valstybės – juodi, gamtiniai objektai – rudi (atskiras sluoksnis „Gamtiniai pavadinimai“) |
| Ženklai | Galima rinktis: spalvoti piešiniai, viduramžių linijiniai arba **standartiniai sutartiniai** (sostinė – žvaigždė, miestai – juodi taškai, kalnai – rudi ^^^) |
| Įklija | „Apžvalga · visas pasaulis“ – mažas viso pasaulio žemėlapis su dabartinio vaizdo rėmu; spustelėjus nuvažiuojama į tą vietą |
| Krantai | Tamsi kranto linija ir kelios „vandens linijos“ palei jūrų, vandenynų ir ežerų krantus |
| Telefonai ir planšetės | Dviejų pirštų artinimas ir stumdymas, gaublio sukimas pirštu, ilgas paspaudimas – pridėti prie pažymėtų; legenda iš pradžių suskleista |
| Paprastumas, hierarchija | Sluoksnius galima slėpti; nutolinus smulkūs ženklai dingsta pirmi, sostinė lieka |

## Vietos patikra (niekas neužlipa ant kito)

Prieš dedant bet kokį ženklą tikrinama, kas toje vietoje jau yra: ežerai ir jūra, upės, keliai ir takai, kiti ženklai.

- Sausumos ženklai nededami į vandenį, ant upės, kelio ar kito ženklo; jūros ženklai (laivai, uolos, salos, bangos, pabaisos) – tik vandenyje; pakrantės objektai (uostas, švyturys, tiltas, brasta, malūnas…) – prie vandens.
- Teptukas užpildo tik laisvas vietas ir praneša, kas buvo praleista.
- Žymeklis, padėtas ant užimtos vietos, perkeliamas į artimiausią laisvą vietą.
- Generatorius tikrina viską iš karto.

### Miestai pagal geografiją

Kiekvienas miestas tikrinamas pagal tikrus žemėlapio sluoksnius (sausuma, ežerai, upės):

- **Pakrantės miestas** (vanduo iki 25 km) pritraukiamas prie kranto, kad liestų vandenį; miesto plane jūra ar ežeras rodomi ta kryptimi, kur jie yra žemėlapyje.
- **Uostas** visada statomas ant kranto (ieškoma iki 60 km); jei arti vandens nėra, uostas nededamas.
- **Upės miestas** (upė iki 20 km) perkeliamas ant upės, todėl upė dalija miestą pusiau – plane ji teka per miestą ta pačia kryptimi kaip žemėlapyje, keliai ją kerta tiltais. Upės, kurios žemėlapyje nėra, plane nebepiešiama.
- Taip tikrinama dedant miestą, perkeliant jį tempiant ir generuojant kaimus. Išjungiama varnele „Pritraukti miestus prie kranto ir ant upių“ (skiltis „Miestai ir geografija“).
- **Patikrinti miestus** išvardija miestus, kurie neatitinka žemėlapio (spustelėjus – parodo); **Pataisyti visus** juos perkelia (Ctrl+Z – atšaukti). Pažymėto miesto skiltyje rodoma jo geografija ir mygtukas „Pritraukti prie vandens“.
- **Tikrinti vardus pagal skeną** – 70 miestų vardų buvo perskaityti iš ranka rašyto skeno, todėl kai kurie gali būti netikslūs (pvz. skene „VUETRUKS“, žemėlapyje „Vuetrauks“). Lange kiekvienam miestui rodoma **iškarpa iš skeno** (apskritimas ir užrašas), vardas, kurį galima taisyti, ir **„Teisingai“**:
  - Enter patvirtina ir pereina prie kito;
  - „Tik nepatikrinti“ paslepia jau patvirtintus, o paieška randa miestą;
  - ⌖ parodo miestą žemėlapyje;
  - viršuje rodoma, kiek patikrinta (pvz. „12 / 70“); patvirtinimai saugomi su projektu.

  ![Miestų vardų patikra](docs/screenshots/144_name_check.webp)
- Upės imamos iš sluoksnio „Upės“ (nupieštos teptuku ar linija); skeno sluoksnyje „Sienos, upės, kalnai“ upės neatskirtos nuo sienų, todėl jos netikrinamos.

## Mastelis ir retinimas

- **Dydis visada proporcingas žemės atstumui**: priartinus ženklai rodomi tikru dydžiu (km). Nutolinus jie apibendrinami – paliekama vis mažiau ženklų (ties ~5 000 km liniuote – tik keli bendro vaizdo), kiekvienas atstovauja šalia esantiems ir užima jų bendrą žemės plotą, bet neviršija sausumos, ant kurios stovi. Artinant ženklų daugėja ir jie išsidėsto proporcingai.
- **Ženklų dydis pagal mastelį**: gamtos ir jūros ženklai turi tikrąjį dydį kilometrais (skersmuo), kuris nepriklauso nuo to, kiek buvo priartinta dedant – teptuku, žymekliu ar generatoriumi. Pvz. kalnai ~140 km, ledynas ~160 km, miškas ~80 km, kalvos ~90 km, pelkė ~80 km, ežeras ~50 km, laivas ~35 km. Pažymėjus ženklą, laukas „Dydis, km“ leidžia jį pakeisti. Jei ženklas šiame mastelyje būtų mažesnis nei keli pikseliai, teptukas paprašo priartinti. Gyvenvietės ir orientyrai lieka sutartiniais ženklais (pastovaus dydžio ekrane), kaip įprasta kartografijoje.
- **Proporcijos išlaikomos**: dekoratyviniai ženklai (miškai, kalnai, pelkės, jūros ženklai) turi tikrąjį dydį ir keičiasi kartu su žemėlapiu; per smulkūs nepiešiami. Dedant tikrinama, ar visas ženklo plotas telpa ant sausumos (jūros ženklai – vandenyje); jei ne, ženklas sumažinamas arba nededamas. Seniau sudėti per dideli ženklai vieną kartą automatiškai sumažinami.

- Teptuko ir sugeneruoti ženklai priartinus didėja lėčiau nei žemėlapis, o nutolinus nemažėja iki taškelių: ekrane paliekami tik neužlipantys vienas ant kito, bet kiekvienas masyvas išlaiko bent vieną ženklą.
- Pavieniai ženklai dingsta pagal svarbą: pirmiausia kaimai, paskui miesteliai, tada miestai; sostinė matoma visada. Sostinė ir miestai piešiami stambiau už kaimus.

## Išsaugojimas, eksportas, importas

- **Versijos** (skiltis „Versijos“): „Išsaugoti versiją“ įrašo visą žemėlapį su data, laiku ir numeriu (v1, v2…); sąraše galima atkurti, atsisiųsti ar ištrinti versiją. Prieš „Perkurti visą florą“, „Iš naujo“ ir atkūrimą versija išsaugoma automatiškai.

- Pakeitimai saugomi naršyklės `localStorage`, o atsarginė kopija – IndexedDB. Jei žemėlapis per didelis `localStorage`, jis saugomas ir atkuriamas iš IndexedDB.
- **Failas kompiuteryje** (skiltis „Failas kompiuteryje“): „Išsaugoti į failą…“ – pasirenkamas failas, ir kiekvienas pakeitimas įrašomas ir į jį, todėl išvalius naršyklę darbas nedingsta. „Atidaryti failą…“ įkelia projektą iš failo ir toliau rašo į jį. Perkrovus puslapį naršyklė gali paprašyti leidimo – spauskite „Tęsti įrašymą“. Automatinis įrašymas veikia Chrome ir Edge; Firefox ir Safari failas atsisiunčiamas ir atidaromas rankiniu būdu.
- **Eksportas**: projektas (JSON), GeoJSON (gaublio ilguma/platuma), Leaflet `data.json` formatas, miestai SQLite (.sql), SVG; **PNG** – dabartinio vaizdo paveikslas; **PDF** – žr. [PDF spausdinimui](#pdf-spausdinimui); **4K WebP** – žr. [4K žemėlapiai](#4k-žemėlapiai-webp).
- **Importas**: projekto JSON, GeoJSON, Leaflet `data.json`.

## 4K žemėlapiai (WebP)

Visas pasaulis ir artinami etapai – kiekvienas kadras **3840×2160 WebP**, pasaulio (lygiakraštė, lon/lat) projekcija.

| Etapas | Kadro plotis | 1 px ≈ | Kas |
|---|---|---|---|
| L0 | 360° | 13,6 km | visas pasaulis |
| L1 | 180° | 6,8 km | keturi ketvirčiai (2×2) |
| L2 | 90° | 3,4 km | 4×4 kadrai, kuriuose yra sausumos |
| L3 | 45° | 1,7 km | pasirinkta vieta (pvz. Eruskul) |
| L4 | 22,5° | 0,85 km | dar artimiau |
| skenas | lapo projekcija | 2880×3840 | ranka pieštas Caldrith žemėlapis (skeno sritis) viduramžių stiliumi |

**Redaktoriuje** (skiltis „4K žemėlapiai (WebP)“), su jūsų dabartiniu žemėlapiu:
- „Visas pasaulis 4K“ – pirmas etapas.
- „2×2“ prie bet kurio kadro – keturios dvigubai artimesnės dalys (kitas etapas); taip galima artinti bet kurią vietą tiek kartų, kiek reikia.
- „Ši vieta 4K“ – tai, ką dabar matote ekrane (bet kuriame vaizde), su jūsų pavadinimu.
- Kadrai saugomi naršyklėje (IndexedDB); paspaudus miniatiūrą – vieta parodoma žemėlapyje; „↓“ – vienas failas, „Atsisiųsti visus (ZIP)“ – visi kadrai ir `manifest.json` (centras, ribos laipsniais, km/px, tėvinis kadras).
- Safari kol kas nemoka įrašyti WebP – ten kadras įrašomas PNG.

**Saugykloje** – [`maps/4k/`](maps/4k/): kadrai L0–L4 ir skeno sritis (po „Perkurti viską“: reljefas, upės, gamta, gyvenvietės, keliai, srovės), viduramžių pergamento stiliumi ir `manifest.json`. Perpiešti:

```bash
python3 tools/serve.py &
node tools/render_4k.js http://localhost:31101/ maps/4k
```

Papildomos vietos įrašomos į `maps/4k/plan.json` (`name`, `lon`, `lat`, `span` – kadro plotis laipsniais).

![4K pasaulis](maps/4k/L0_pasaulis.webp)

![Caldrith skeno sritis viduramžių stiliumi](maps/4k/L3_caldrith_skenas.webp)

## Šoninė juosta ir pavadinimų keitimas

- **Kiekvieną šoninės juostos skiltį** (Sluoksniai, Ženklai, Pažymėtas objektas, Kartografija ir kitas) galima suskleisti ir išskleisti paspaudus jos antraštę. Su **Shift** suskleidžiamos arba išskleidžiamos visos skiltys. Veikia ir klaviatūra (Enter / tarpas). Būsena įsimenama naršyklėje.
- **Pavadinimai išsaugomi patys**, kai baigiate rašyti – be Enter ar mygtuko. Taip veikia:
  - laukelis „Pavadinimas“ skiltyje „Pažymėtas objektas“;
  - sluoksnio pavadinimas;
  - miesto aprašymo langas („Atšaukti“ grąžina pakeitimus);
  - vertimų ir žemėlapio pavadinimų sąrašai.
- **Miesto ar kito užrašo pavadinimą galima keisti tiesiai žemėlapyje:** dukart spustelėkite vardą ir rašykite. Išsaugoma automatiškai; Enter – baigti, Esc – atšaukti. Kai pasirinkta kita kalba, įrašomas tos kalbos vertimas.

## PDF spausdinimui

Mygtukas **„PDF“** viršutinėje juostoje (grupėje „Failai“) išsaugo dabartinį vaizdą kaip PDF, paruoštą spausdinti. Paspaudus atsiranda popieriaus dydžiai **A4, A3, A2, A1, A0** (paskutinis pasirinkimas pažymimas).

- **Spaudos raiška:** vaizdas iš naujo nupiešiamas didesne raiška (~280 dpi) – ilgoji kraštinė A4 ~3300 px, A3 ~4700 px, A2 ~6600 px, A1 ~9300 px, A0 ~13 200 px. Prieš piešiant patikrinama, kokio dydžio vaizdą naršyklė gali sukurti (Safari ~16 Mpx, Chrome daugiau); jei mažiau, raiška sumažinama ir apie tai parašoma. A0 Chrome naršyklėje sukuriamas per ~8 s.
- **Lapas:**
  - 10 mm paraštės;
  - lapo padėtis (gulsčias ar stačias) parenkama pagal vaizdo formą;
  - proporcijos nekeičiamos.
- **Kas patenka į PDF:** tai, kas matoma ekrane: kartušas, kompasas, legenda, mastelio juosta ir apžvalgos langelis.
- **Miesto planas ir apylinkės:** jų lange yra savas mygtukas **„PDF“**. Į PDF patenka tik pats lapas, be fono aplink. Failų vardai: `miestas_<vardas>_A4.pdf` ir `apylinkes_<vardas>_A3.pdf`.
- PDF sukuriamas pačioje naršyklėje (A4 – per ~1 s); jokių papildomų programų nereikia.

![PDF A4 lape](docs/screenshots/135_pdf_a4.webp)

## Svetainė (perkelti į savo svetainę)

Redaktorius yra statinė svetainė, todėl jį galima įkelti į bet kokį svetainių talpinimą: cPanel ar FTP, Netlify, Cloudflare Pages, GitHub Pages arba savo nginx. Serverio programų ir duomenų bazės nereikia. Išsami instrukcija – [WEB.md](WEB.md).

- **Svetainės paketas:**
  - redaktoriuje – skiltis „Serveris (Linux)“ → **„⬇ Svetainei (ZIP)“**, su jūsų dabartiniu žemėlapiu;
  - GitHub – *Actions → dist → Artifacts* → `caldrith-web-<versija>.zip`;
  - vietoje – `python3 tools/make_dist.py --web`.
  
  Pakete `index.html` yra šaknyje, kartu `favicon.svg` ir `apple-touch-icon.png` (kompaso rožė), `icons/`, `maps/4k/`, `.htaccess` (Apache), `_headers` (Netlify / Cloudflare), `nginx-caldrith.conf` ir `embed-example.html`.
- **Įkelti:** visą turinį įkelkite į `public_html/` arba į poaplankį (keliai santykiniai).
- **Nuorodos parametrai:**
  - `?lang=en` (`lt`, `en`, `pl`, `ja`, `de`, `fr`) – kalba;
  - `?view=world` (`flat`, `world`, `globe`) – vaizdas;
  - `?embed=1` – tik peržiūra: be šoninės juostos ir redagavimo įrankių, bet su vaizdais, kalba, PNG, PDF, miestų planais ir apylinkėmis.
- **Įdėti į kitą puslapį:**

```html
<iframe src="https://jusu-domenas.lt/zemelapis/index.html?embed=1&lang=lt" style="width:100%;height:80vh;border:0" title="Caldrith žemėlapis" loading="lazy" allowfullscreen></iframe>
```

![Žemėlapis kitame puslapyje](docs/screenshots/131_embed.webp)

Kiekvieno lankytojo pakeitimai lieka jo naršyklėje. Visi pradeda nuo žemėlapio, įdėto į `index.html`. Bendram žemėlapiui, kurį visi mato ir redaguoja, reikia serverio paketo (žr. [Bendras žemėlapis](#bendras-žemėlapis)).

## Linux serveris (ZIP)

Redaktorių galima paleisti savo Linux serveryje. Reikia tik **Python 3**, prievadas **31101**. Išsami instrukcija – [SERVER.md](SERVER.md).

**Kur gauti ZIP:**
- **Iš redaktoriaus** – skiltis „Serveris (Linux)“ → **⬇ Serverio paketas (ZIP)**. Pakete yra redaktorius su **jūsų dabartiniu žemėlapiu** kaip pradiniu, ikonos, serveris ir diegimo failai. Pažymėjus „Įdėti 4K žemėlapius iš šios naršyklės“, pridedami ir jūsų 4K kadrai.
- **Iš GitHub** – po kiekvieno pakeitimo `main` šakoje GitHub Actions („dist“) sukuria `caldrith-planet-<versija>.zip` (su `maps/4k`, ~17 MB) ir `-lite.zip` (be jų, ~3 MB). Abu yra *Actions → dist →* paskutinis paleidimas *→ Artifacts → caldrith-planet-server*. GitHub juos laiko 90 dienų. Sukūrus laidą (Release), ZIP prisegami prie jos automatiškai – tai pastovi atsisiuntimo nuoroda.
- **Laida vienu paspaudimu:** *Actions → „Sukurti laidą“ → Run workflow*. Versija ir aprašas imami iš viršutinio `CHANGELOG.md` skyriaus; sukuriama žyma `vX.Y.Z` ant `main`, laida ir trys ZIP (serveris, lite, svetainė). Jei tokia versija jau yra, darbo eiga sustoja – pirma padidinkite versiją `CHANGELOG.md`.
- **Vietoje:** `python3 tools/make_dist.py` (arba `--no-maps`) → `dist/`.

**Paleisti:**

```bash
unzip caldrith-planet-*.zip && cd caldrith-planet
```

```bash
python3 tools/serve.py --host 0.0.0.0
```

**Nuolat veikianti paslauga (systemd, `/opt/caldrith`):**

```bash
sudo sh deploy/install.sh
```

**Atnaujinti į naują versiją:** išpakuokite naują paketą vietoj senojo; Docker – `docker build -t caldrith .`, tada `docker stop caldrith && docker rm caldrith` ir tas pats `docker run …` (bendras žemėlapis tome išlieka); systemd – dar kartą `sudo sh deploy/install.sh`. Kol neatnaujinsite, serveryje veiks senoji versija. Išsamiau – [SERVER.md](SERVER.md#4-atnaujinti-į-naują-versiją).

**Atsarginės kopijos ir atkūrimas.** Redaktoriuje – „⭳ Atsisiųsti atsarginę kopiją“ (visas žemėlapis vienu failu, kurį galima įkelti į savo serverį). `python3 tools/backup.py` padaro bendro žemėlapio kopiją į `backups/` (JSON) arba `--sqlite backups/caldrith.db` (SQLite); su `--git` – iškart į GitHub. `sudo sh deploy/install-backup.sh` įdiegia kasdienę kopiją (systemd laikmatis); jei serveris pasiekiamas iš interneto, kopijas į `backups/` gali daryti ir GitHub darbo eiga „Atsarginė kopija“ (nurodykite `CALDRITH_URL`). Atkurti į serverio duomenų bazę – `tools/restore.py` (per API su raktu arba tiesiai į aplanką / Docker tomą). Viskas – [BACKUP.md](BACKUP.md).

**Docker:**

```bash
docker build -t caldrith . && docker run -d --restart unless-stopped -p 31101:31101 -v caldrith-data:/data -e CALDRITH_TOKEN=jusu-raktas caldrith
```

### Bendras žemėlapis

Serveris saugo **vieną bendrą žemėlapį**, kurį mato ir redaguoja visi, kas atidaro redaktorių. Skiltis **„Bendras žemėlapis (serveris)“**:

- **„⭳ Įkelti iš serverio“** – gauti bendrą žemėlapį (prieš tai jūsų dabartinis išsaugomas kaip versija);
- **„⭱ Išsaugoti į serverį“** – įrašyti savąjį; reikia **rakto**;
- **„Sinchronizuoti automatiškai“** – jūsų pakeitimai įrašomi po 2,5 s pauzės, kitų gaunami kas 15 s;
- jei kažkas įrašė naujesnę versiją, niekas neperrašoma: **„Įkelti naujesnę“** arba **„Perrašyti savąja“**;
- naujoje naršyklėje ir peržiūros režime (`?embed=1`) bendras žemėlapis įkeliamas automatiškai;
- serveris laiko 30 paskutinių versijų (`history/`).

Raktą `install.sh` sukuria pats (`/etc/caldrith.env`) ir parodo įdiegus. Docker ar rankiniu būdu – `CALDRITH_TOKEN=jusu-raktas`. Be rakto bendrą žemėlapį galima tik skaityti. Duomenys – `/var/lib/caldrith` (systemd), `/data` (Docker) arba `data_shared/`. Išsamiau – [SERVER.md](SERVER.md#bendras-žemėlapis).

![Bendras žemėlapis](docs/screenshots/132_shared.webp)

Statiniame talpinime (svetainės pakete, GitHub Pages, artefakte) bendro žemėlapio nėra – ten kiekvieno lankytojo pakeitimai lieka jo naršyklėje. Viešam adresui su HTTPS serverį dėkite už nginx ar Caddy: raktas siunčiamas su kiekvienu įrašymu.

## Kalbos ir tekstai

Redaktorius veikia **lietuvių, anglų, lenkų, japonų, vokiečių ir prancūzų** kalbomis. Kalbą pasirinkite viršutinėje juostoje; numatytoji – lietuvių.

Skiltyje **„Kalbos ir tekstai“** galima:
- **perrašyti bet kurį tekstą** bet kuria kalba, ir lietuvišką: sąraše „Sąsajos tekstai“ kairėje matyti lietuviškas šaltinis, o laukelyje – dabartinis tekstas. Paieška padeda rasti reikiamą;
- **žemėlapio užrašai keičiasi kartu su kalba**:
  - aprašomieji pavadinimai verčiami („Paslėptas lobis“ → „Hidden Treasure“);
  - jūros ir įlankos verčiamos pilnai („MILTOS JŪRA“ → „MILTA SEA“, „ミルタ海“);
  - kraštų ir miestų vardai japoniškai rašomi katakana;
  - srovių pavadinimai sudaromi pagal kalbą („Warm Britalija Current“);
  - paruošti vertimai – `i18n/names.json` (126 pavadinimai);
  - savo vertimą galima įrašyti skiltyje „Žemėlapio pavadinimai“ arba tiesiog pervadinus objektą, kai pasirinkta kita kalba – lietuviškas originalas lieka;
- **pridėti naują kalbą**: įveskite kodą (pvz. `es`) ir pavadinimą, pasirinkite, iš kurios kalbos nukopijuoti, ir verskite sąraše;
- **eksportuoti ir importuoti** kalbos failą (JSON: `code`, `name`, `dict`, `names`), kad vertimą galėtumėte perkelti ar duoti kitam.

Pakeitimai saugomi šioje naršyklėje (`localStorage`, raktas `engarde_i18n`), atskirai nuo žemėlapio, todėl atnaujinus redaktorių jie išlieka.

Vertimai saugykloje – `i18n/<kalba>.json`. Raktas yra lietuviškas tekstas, `i18n/keys.json` – visų tekstų sąrašas (961), `i18n/names.json` – žemėlapio pavadinimai. `build.py` vertimus įdeda į `app/index.html`. Verčiama ir tai, kas piešiama ant žemėlapio: legenda, projekcijos aprašas, koordinačių raidės (Š/P/R/V → N/S/E/W ir kt.).

| Anglų | Japonų |
|---|---|
| ![English](docs/screenshots/126_names_en.webp) | ![日本語](docs/screenshots/127_names_ja.webp) |

## Projekto struktūra

```
app/
  index.html            sukompiliuotas redaktorius (vienas failas)
  app_template.html     redaktoriaus šaltinis (į jį įstatomi duomenys)
  favicon.svg           naršyklės piktograma (kompaso rožė), įdėta ir į index.html
  apple-touch-icon.png  piktograma telefono pradžios ekranui
  icons/
    atlas.webp          aplinkos ikonų atlasas
    city_atlas.webp     miestų ikonų atlasas
    manifest.json       ikonų sąrašas: rūšis, metų laikas, vieta atlase
    aplinka/*.webp      153 atskiros aplinkos ikonos
    miestai/*.webp      267 atskiros miestų ikonos (_v vasara, _r ruduo, _z žiema)
tools/
  vectorize.py          skenas -> vektoriai (krantai, ežerai, linijos)
  build.py              vektoriai + pavadinimai + data.json -> app/index.html
  slice_icons.py        ikonų lapų karpymas, fono šalinimas, webp
  make_atlas.py         aplinkos ikonų priskyrimas rūšims ir atlasas
  make_city_atlas.py    miestų ikonų sezonų susiejimas ir atlasas
  map_gen.py            pradinis Leaflet žemėlapio generatorius (originalas)
  px_to_osm.py          pikseliai -> GeoJSON / OSM (originalas)
  cities_to_sqlite.py   miestų aprašymai iš projekto JSON -> SQLite duomenų bazė
  render_4k.js          4K WebP pasaulio ir artinimo etapų kadrai (Playwright)
  scan_features.py      skenas -> upės, ežerai, kalnai, sienos, miestai (data/scan_features.json)
  name_crops.py         skeno miestų iškarpos vardų patikrai (app/icons/scan_names.webp, data/scan_names.json)
  serve.py              serveris: redaktorius, /maps/ ir bendro žemėlapio API (/api/map), prievadas 31101
  make_dist.py          ZIP paketas Linux serveriui (dist/)
data/
  world_data.json       vektorizuotas pasaulis (krantai, ežerai, linijos)
  data.json             pradiniai taškai ir zonos (Leaflet eksportas)
  scan_features.json    iš skeno: upės, ežerai, kalnų tankis, sienos, 70 miestų
  engarde_world.geojson visas pasaulis GeoJSON (gaublio koordinatės)
  engarde_world.svg     visas pasaulis SVG
  engarde_points.*      pradinių taškų GeoJSON / OSM (originalai)
deploy/
  install.sh            įdiegimas į /opt/caldrith kaip systemd paslauga
  caldrith.service      systemd paslauga (prievadas 31101; bendras žemėlapis – /var/lib/caldrith)
  web/                  svetainei: .htaccess, _headers, nginx-caldrith.conf, embed-example.html
Dockerfile              Docker atvaizdas (bendras žemėlapis – tome /data)
SERVER.md               paleidimas Linux serveryje, bendras žemėlapis
WEB.md                  perkėlimas į svetainę (FTP, Netlify, Cloudflare, nginx), įdėjimas į kitą puslapį
i18n/
  <kalba>.json          vertimai (en, pl, ja, de, fr); raktas – lietuviškas tekstas
  keys.json             visų sąsajos tekstų sąrašas
maps/
  4k/                   4K WebP žemėlapiai: pasaulis ir artinimo etapai L0–L4, manifest.json, plan.json
docs/
  screenshots/          visi kūrimo metu padaryti ekrano vaizdai (webp) su aprašymais
source/
  caldrith_scan_2000px.jpg   skenuoto žemėlapio kopija (2000 px)
  caldrith_scan_center_hi.webp ranka piešta centrinė dalis didesne raiška (1429×2000)
  icon_sheets/*.webp         originalūs ikonų lapai
  leaflet_index_original.html pradinis Leaflet žemėlapis
```

## Kaip perstatyti iš šaltinių

Reikia Python 3 su `numpy`, `scipy`, `opencv-python-headless`, `scikit-image`, `Pillow`, `shapely`.

```bash
pip install numpy scipy opencv-python-headless scikit-image pillow shapely
```

1. Vektorizuoti skeną (kuo didesnė raiška, tuo geriau):

```bash
python3 tools/vectorize.py source/caldrith_scan_2000px.jpg data/world_data.json
```

2. Sukarpyti ikonų lapus ir sudėti atlasus:

```bash
python3 tools/slice_icons.py source/icon_sheets/aplinka_1.webp source/icon_sheets/aplinka_2.webp --out /tmp/aplinka
```

```bash
python3 tools/make_atlas.py /tmp/aplinka/manifest.json app/icons
```

Miestų lapams `make_city_atlas.py` naudoja keturis sukarpytus aplankus (vasara, ruduo, žiema, vasara 2). Žiemos lapą automatinis karpymas suliejo, jis karpytas pagal eilučių ribas – žr. `CHANGELOG.md`.

3. Ištraukti ranka piešto skeno turinį: upes, ežerus, kalnus, sienas ir miestus. Miestų vardai surašyti įrankyje (`CITIES`):

```bash
python3 tools/scan_features.py source/caldrith_scan_center_hi.webp data/scan_features.json
```

4. Surinkti redaktorių. `build.py` paima ir `data/scan_features.json`, ir vertimus iš `i18n/*.json`:

```bash
cd app && python3 ../tools/build.py ../data/world_data.json ../data/data.json
```

5. Jei norite, perpiešti 4K žemėlapius (veikiant `tools/serve.py`):

```bash
node tools/render_4k.js http://localhost:31101/ maps/4k
```

## Testai

Įrankiai (Python; 13 testų, tarp jų – serverio API, atsarginė kopija ir atkūrimas):

```bash
python3 -m pytest tests
```

Redaktorius naršyklėje (Playwright; 122 patikrinimai: trys vaizdai, telefonas ir dviejų pirštų artinimas, importas ir eksportas, seni išsaugojimai, versijos, 20 000 ženklų, saugojimas kai `localStorage` pilnas, valstybės per 180° dienovidinį ir ašigalį, SVG su piešiniais, lapo centro perkėlimas, įrašymas į failą ir atidarymas iš jo, miestai prie kranto ir ant upės, 4K WebP pasaulis, 2×2 artinimas ir ZIP, „Perkurti viską“ ir „Išvalyti“, upės pagal reljefą, viduramžių pergamentas, skeno upės, miestai ir kalnai, tapyta kartografija ir detalumo lygiai, ženklų dydžiai, proporcijos ir užrašų susidūrimai visuose masteliuose, kalbos, tekstų perrašymas ir nauja kalba, serverio paketas (ZIP), žemėlapio užrašai kitomis kalbomis, suskleidžiamos skiltys, išsaugojimas rašant ir pavadinimo keitimas žemėlapyje, apylinkių žemėlapis, svetainės paketas ir nuorodos parametrai, bendras žemėlapis serveryje, kelių paieška aplink kliūtis, PDF spausdinimui, kelionės planavimas, Ctrl+ mastelis, šoninė juosta ir visas ekranas, terra incognita, miesto plano redagavimas, valstybių sienos pagal krantą, įvykiai ir laiko juosta, favicon, miestų vardų patikra, šešiakampių duomenys, kvietimas redaguoti miesto planą, plano aplinka, metų laikas ir oras, variantai):

```bash
python3 tools/serve.py
```

```bash
node tests/e2e/check.js http://localhost:31101/
```

Kitoje naršyklėje: `BROWSER=firefox` arba `BROWSER=webkit` prieš komandą. GitHub Actions paleidžia visas tris naršykles ir dar patikrina, ar `app/index.html` sutampa su `app_template.html` (perstatytas per `build.py`).

**Saugumas.** CodeQL (`.github/workflows/codeql.yml`, išplėstinis saugumo rinkinys) po kiekvieno pakeitimo ir kas savaitę skenuoja JavaScript, Python ir GitHub Actions kodą (*Security → Code scanning*); darbo eigų `GITHUB_TOKEN` teisės apribotos iki būtinų. Pull request'us dar tikrina GitHub AI Scan; jo rasti įspėjimai (XSS, serverio lenktynių sąlyga ir išteklių ribos) ištaisyti 1.30.1. Redaktorius visus svetimus duomenis (importuotus ar iš bendro žemėlapio) įrašo kaip tekstą arba pabėgtus, serveris vienu metu aptarnauja iki 32 užklausų su 30 s laiko riba. Kaip pranešti apie spragą ir ką saugo serveris – [SECURITY.md](SECURITY.md).

## Duomenų formatas

Redaktoriaus būsena (projekto JSON):

```json
{
  "W": 14736, "H": 13977, "ext": 150, "nid": 1700,
  "carto": { "title": "Caldrith", "season": "", "grat": true, "hex": false, "leg": true, "rose": true, "frame": true, "art": true },
  "layers": [ { "id": "land", "name": "Sausuma", "vis": true, "lock": false, "stroke": "#5a4630", "fill": "#f0e3bf", "fo": 1, "w": 1.2 } ],
  "feats": [
    { "id": 1, "l": "land", "t": "poly", "p": [[x, y], ...], "n": "" },
    { "id": 2, "l": "user", "t": "pt", "p": [[x, y]], "n": "Vilnius", "ic": "sym:city" },
    { "id": 3, "l": "states", "t": "poly", "p": [...], "n": "Valstybė 1", "c": "#c0563b" },
    { "id": 4, "l": "war", "t": "poly", "p": [...], "st": "battle" }
  ]
}
```

- Koordinatės – originalaus 14 736 px pločio paveikslo pikseliai, `y` žemyn.
- `t`: `poly`, `line`, `pt` (ženklas), `text` (užrašas).
- Ženklas: `ic` = `sym:<rūšis>` arba `sym:img_<ikona>`; `u` – teptuko ženklo dydis žemėlapio vienetais, `r` – retinimo rangas, `v` – piešinio variantas, `g` – brūkšnio grupė (`auto` – sugeneruota, `scan` – iš skeno).
- `tr` – savi pavadinimo vertimai pagal kalbą, pvz. `{"en": "MILTA SEA"}`; jei nėra – imama iš `i18n/names.json`.
- `carto.paint` – tapyta kartografija; `carto.fstyle` – `med` (viduramžių pergamentas) arba `plain`; `carto.pseed` – reljefo sėkla.
- `mtns` – skeno kalnų tankio taškai `[x, y, tankis]`; `scanbox` – ranka piešto skeno ribos lapo koordinatėmis.
- Kalbų pakeitimai saugomi atskirai nuo žemėlapio (`localStorage`, raktas `engarde_i18n`): `{ "lang": "en", "over": { "en": { "Pasaulis": "Planet" } }, "custom": { "es": { "name": "Español", "dict": { … } } } }`.

## Žinomi apribojimai

- Skeno turinys atpažintas automatiškai. Kai kurios upės nutrūksta ties raidėmis, o Avorovo ežero nepavyko atpažinti. Senos sutrupėjusios linijos paslėptos, bet liko sluoksnių sąraše.
- Pavadinimai ir 70 miestų vardų perskaityti iš skeno rankiniu būdu (`tools/scan_features.py`, `CITIES`), todėl kai kurie gali būti netikslūs.
- Vertimus atliko AI, žmogus jų netikrino. Kai kurie sakiniai sudaryti iš dalių, todėl vietomis žodžių tvarka nenatūrali; pataisyti galima skiltyje „Kalbos ir tekstai“.
- Tapytas žemėlapis piešiamas lėčiau nei ikonos (serveryje be vaizdo plokštės ~0,1 s kadrui).
- Duomenys saugomi naršyklėje ir (pasirinktinai) faile kompiuteryje; bendras žemėlapis, kurį visi mato ir redaguoja, veikia tik paleidus serverį (`tools/serve.py`), ne statiniame talpinime. Vienu metu redaguojant, pakeitimai nesujungiami – vėlesnis įrašymas aptinka konfliktą.
- Metų laikas keičiamas visam žemėlapiui.

Kas planuojama – `ROADMAP.md`, kas padaryta – `CHANGELOG.md`.

## Licencija

Kodas – MIT (žr. `LICENSE`). Žemėlapis, pavadinimai ir ikonų lapai priklauso projekto autoriui.
