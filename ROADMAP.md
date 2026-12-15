# Planas (Roadmap)

Kas dar būtina padaryti, surikiuota pagal svarbą. Padaryti dalykai aprašyti `CHANGELOG.md`.

## 1. Būtina (pagrindas)

- [ ] **Bendras išsaugojimas debesyje.** Dabar viskas tik naršyklės `localStorage` – išvalius naršyklę ar perėjus į kitą kompiuterį darbas dingsta. Reikia serverio pusės saugojimo (pvz. GitHub, duomenų bazė) ir kelių žmonių redagavimo.
- [ ] **Automatinis eksportas į repozitoriją** – projekto JSON ir GeoJSON įrašymas į `data/` vienu mygtuku arba pagal grafiką.
- [ ] **Vektorizavimas iš pilnos raiškos skeno** (14 736 px). Vidinės linijos (sienos, upės, kalnai) dabar trūkinėja, nes vektorizuota iš 2000 px kopijos.
- [ ] **Pavadinimų patikra.** Dalis iš skeno perskaitytų pavadinimų gali būti netikslūs (pvz. „Azadikan“, „Neprasiovicų jūra“); vietos apytikslės.
- [x] **Caldrith klimato platuma** – lapo centrą galima perkelti (1.8.0). Lieka nuspręsti, kur Caldrith iš tikrųjų yra.
- [x] **Testai** – pytest ir Playwright (1.8.0).
- [x] **Testai Firefox ir Safari (WebKit)** naršyklėse ir automatinis paleidimas GitHub Actions (1.9.0).
- [x] **Paskelbimas per GitHub Pages** (1.9.0).
- [x] **Įrašymas į failą kompiuteryje** po kiekvieno pakeitimo (1.9.0) – pirmas žingsnis link saugojimo už naršyklės ribų.

## 2. Svarbu (žemėlapio kokybė)

- [ ] **Srovių ir vėjų tikslinimas**: srovės pagal kranto formą ir vandenynų baseinus, sezoniniai vėjai (musonai).

- [x] **Aukščio modelis** – fizinis reljefo sluoksnis (1.3.0).
- [ ] **Upės pagal aukščio modelį** – upės teka žemyn nuo kalnų į jūrą; klimatas priklauso ir nuo aukščio; tikslesnis reljefas (didesnė raiška priartinus).
- [ ] **Keliai aplenkia kliūtis** – kelio paieška (A*) pagal dangos kainą: aplink ežerus ir kalnus, per perėjas, tiltai upėse.
- [ ] **Valstybių sienos pagal kranto liniją automatiškai** – vienu mygtuku apvesti visą salą ar žemyną; bendros sienos redagavimas vienu kartu abiem valstybėms.
- [ ] **Karo zonų laiko juosta** – datos, būklių istorija (užimta → mūšiai → atgauta), peržiūra pagal datą.
- [ ] **Regioniniai metų laikai** – žiema tik šiaurėje, ruduo tik tam tikrame regione.
- [ ] **Užrašų išdėstymas be persidengimų** – automatinis pavadinimų perkėlimas, lenkti pavadinimai palei upes ir kalnų grandines.
- [x] **SVG eksportas su piešiniais** (1.8.0).
- [ ] **PDF eksportas** spausdinimui.
- [ ] **Likusios ikonos**: požemių rinkinys (`pozemiai`), pirmi du aplinkos lapai po tikslesnio karpymo, daugiau atogrąžų miškų variantų.

## 3. Miestų režimas

- [ ] **Miesto plano mastelis**: gatvių, sienų ir palisadų dalys jungiasi į ištisinę gatvę ar sieną, prilimpa tinkleliu.
- [x] **Miesto generatorius** (1.3.0).
- [ ] **Miesto plano redagavimas**: pastatų tampymas, pavadinimai gatvėms ir pastatams, išsaugomi rankiniai pakeitimai.
- [x] **Miesto aprašai** su SQLite eksportu (1.3.0).
- [ ] **Bendra SQLite / serverio duomenų bazė** miestams ir įvykiams, kad aprašymus matytų visi žaidėjai.

## 4. Žaidimo ir pasakojimo įrankiai

- [ ] **Kelionės planavimas** – maršrutas per kelių tinklą su dienų ir nakvynės vietų skaičiavimu; savi greičiai (nustatymuose).
- [ ] **Šešiakampių duomenys** – dangos tipas, ištekliai, valdytojas kiekvienam šešiakampiui; šešiakampiai ir pasaulio bei gaublio vaizduose.
- [ ] **Įvykių sluoksnis** su datomis (mūšiai, sukilimai, potvyniai) ir filtravimu pagal laiką.
- [ ] **„Terra incognita“ atidengimas** – žaidėjams rodomas tik ištirtas plotas.

## 5. Patogumas ir našumas

- [x] Liečiamų ekranų valdymas (1.8.0).
- [ ] Didelių žemėlapių našumas (>20 000 ženklų): sluoksnių talpinimas, erdvinis indeksas piešimui.
- [ ] Prieinamumas: klaviatūros naršymas paletėje, kontrastas.
- [ ] Nustatymų skydelis (greičiai, klimato juostos, numatytieji dydžiai).
- [x] `SECURITY.md` (1.8.0).
- [ ] `app/index.html` išskaidyti į modulius (dabar ~470 KB vienas failas).
