# Planas (Roadmap)

Kas dar būtina padaryti, surikiuota pagal svarbą. Padaryti dalykai aprašyti `CHANGELOG.md`.

## 1. Būtina (pagrindas)

- [x] **Bendras išsaugojimas serveryje** (1.18.0): bendras žemėlapis `tools/serve.py` serveryje – raktas įrašymui, versijos ir konfliktų aptikimas, 30 atsarginių kopijų, automatinė sinchronizacija. *Dar liko:* naudotojų paskyros ir teisės, pakeitimų sujungimas vienu metu redaguojant.
- [ ] **Automatinis eksportas į repozitoriją** – projekto JSON ir GeoJSON įrašymas į `data/` vienu mygtuku arba pagal grafiką.
- [x] **Skeno turinys iš didesnės raiškos skeno** (1.12.0): upės, ežerai, kalnynai, sienos, 70 miestų. Lieka: likusi lapo dalis (už centrinio skeno) – ten ranka pieštų detalių nėra.
- [x] **Miestų vardų patikra** (1.27.0) – langas „Tikrinti vardus pagal skeną“: skeno iškarpa, taisymas, patvirtinimas, perėjimas prie miesto. *Dar liko:* kraštų ir jūrų pavadinimų patikra.
- [ ] **Pavadinimų patikra.** Dalis iš skeno perskaitytų pavadinimų gali būti netikslūs (pvz. „Azadikan“, „Neprasiovicų jūra“); vietos apytikslės.
- [x] **Caldrith klimato platuma** – lapo centrą galima perkelti (1.8.0). Lieka nuspręsti, kur Caldrith iš tikrųjų yra.
- [x] **Testai** – pytest ir Playwright (1.8.0).
- [x] **Testai Firefox ir Safari (WebKit)** naršyklėse ir automatinis paleidimas GitHub Actions (1.9.0).
- [x] **Paskelbimas per GitHub Pages** (1.9.0).
- [x] **Įrašymas į failą kompiuteryje** po kiekvieno pakeitimo (1.9.0) – pirmas žingsnis link saugojimo už naršyklės ribų.

## 2. Svarbu (žemėlapio kokybė)

- [ ] **Srovių ir vėjų tikslinimas**: srovės pagal kranto formą ir vandenynų baseinus, sezoniniai vėjai (musonai).

- [x] **Aukščio modelis** – fizinis reljefo sluoksnis (1.3.0).
- [x] **Upės pagal aukščio modelį** (1.11.0) ir skeno upės (1.12.0). Lieka: tikslesnis reljefas priartinus.
- [x] **Tapyta kartografija** su detalumo lygiais (1.12.0). Lieka: greitesnis piešimas silpnuose įrenginiuose, daugiau ženklų variantų.
- [x] **Keliai aplenkia kliūtis** (1.19.0) – A* paieška pagal dangos kainą: aplink ežerus ir jūrą, vengiant kalnų, per perėjas, tiltai upėse; ir nubrėžtiems, ir sugeneruotiems keliams. Apylinkių žemėlapyje – taip pat (1.20.0).
- [x] **Valstybių sienos pagal kranto liniją automatiškai** (1.25.0) – „🪣 Visa sala“: visa sala ar likusi laisva jos dalis vienu spustelėjimu; bendros sienos taškai tempiami, įterpiami ir trinami abiem valstybėms kartu.
- [x] **Karo zonų laiko juosta** (1.26.0) – būklių istorija (užimta → mūšiai → atgauta), peržiūra pagal datą.
- [ ] **Regioniniai metų laikai** – žiema tik šiaurėje, ruduo tik tam tikrame regione.
- [ ] **Užrašų išdėstymas be persidengimų** – automatinis pavadinimų perkėlimas, lenkti pavadinimai palei upes ir kalnų grandines.
- [x] **SVG eksportas su piešiniais** (1.8.0).
- [x] **PDF eksportas** spausdinimui (1.21.0): A4 / A3, spaudos raiška, žemėlapis, miesto planas ir apylinkės.
- [ ] **Likusios ikonos**: požemių rinkinys (`pozemiai`), pirmi du aplinkos lapai po tikslesnio karpymo, daugiau atogrąžų miškų variantų.

## 3. Miestų režimas

- [ ] **Miesto plano mastelis**: gatvių, sienų ir palisadų dalys jungiasi į ištisinę gatvę ar sieną, prilimpa tinkleliu.
- [x] **Miesto generatorius** (1.3.0).
- [x] **Miesto plano redagavimas** (1.24.0): pastatų pridėjimas, tampymas, sukimas, dydis, trynimas; medžių teptukas; gatvės, upės, ežerai, užrašai; pastatų pavadinimai su numeruota legenda; rankiniai pakeitimai saugomi su miestu.
- [x] **Miesto aprašai** su SQLite eksportu (1.3.0).
- [ ] **Bendra SQLite / serverio duomenų bazė** miestams ir įvykiams, kad aprašymus matytų visi žaidėjai.

## 4. Žaidimo ir pasakojimo įrankiai

- [x] **Kelionės planavimas** (1.22.0) – greičiausias maršrutas per kelių tinklą ir vietovę pėsčiomis, raitu, vežimu ar laivu; dienos, nakvynės; savi greičiai saugomi su projektu.
- [x] **Šešiakampių duomenys** (1.28.0) – danga (automatiškai iš žemėlapio), ištekliai, valdytojas (pagal valstybes), pastaba; dažymas tempiant, spalvinimas visuose vaizduose, valstybių suvestinė.
- [x] **Gyvas miesto planas** (1.29.0) – kalvos, upeliai, tvenkiniai, keliukai iki sodybų, kelrodžiai su kryptimi ir kitu miestu, metų laikas ir oras, keturi išsaugomi variantai.
- [x] **Požemiai** (1.30.0) – po miestais (iki 2 lygių) ir atskiri (iki 6 lygių): tuneliai, rūsiai, slapti išėjimai už sienų, tuneliai tarp miestų; lygių perjungimas ir redagavimas.
- [x] **Apylinkių žemėlapis pagal metų laiką ir orą** (1.31.0) – kaip miesto plane: sausuma, laukai, vanduo, keliai, kalnai ir miškai, sodybos, oras.
- [x] **Įvykių sluoksnis** (1.26.0) – įvykiai su tipais ir datomis, bet kurio objekto laikas (nuo–iki), laiko juosta su paleidimu, įvykių sąrašas.
- [x] **„Terra incognita“ atidengimas** (1.23.0) – žaidėjų vaizdas (?player=1, ?embed=1), atidengimas teptuku, aplink objektą ir palei kelionę, uždengimas, ištirtos sausumos procentas.

## 5. Patogumas ir našumas

- [x] Liečiamų ekranų valdymas (1.8.0).
- [ ] Didelių žemėlapių našumas (>20 000 ženklų): sluoksnių talpinimas, erdvinis indeksas piešimui.
- [ ] Prieinamumas: klaviatūros naršymas paletėje, kontrastas.
- [ ] Nustatymų skydelis (greičiai, klimato juostos, numatytieji dydžiai).
- [x] `SECURITY.md` (1.8.0).
- [ ] `app/index.html` išskaidyti į modulius (dabar ~1,4 MB vienas failas su įterptais duomenimis).
