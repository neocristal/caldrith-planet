# Planas (Roadmap)

Kas dar būtina padaryti, surikiuota pagal svarbą. Padaryti dalykai aprašyti `CHANGELOG.md`.

## 1. Būtina (pagrindas)

- [ ] **Bendras išsaugojimas debesyje.** Dabar viskas tik naršyklės `localStorage` – išvalius naršyklę ar perėjus į kitą kompiuterį darbas dingsta. Reikia serverio pusės saugojimo (pvz. GitHub, duomenų bazė) ir kelių žmonių redagavimo.
- [ ] **Automatinis eksportas į repozitoriją** – projekto JSON ir GeoJSON įrašymas į `data/` vienu mygtuku arba pagal grafiką.
- [ ] **Vektorizavimas iš pilnos raiškos skeno** (14 736 px). Vidinės linijos (sienos, upės, kalnai) dabar trūkinėja, nes vektorizuota iš 2000 px kopijos.
- [ ] **Pavadinimų patikra.** Dalis iš skeno perskaitytų pavadinimų gali būti netikslūs (pvz. „Azadikan“, „Neprasiovicų jūra“); vietos apytikslės.
- [ ] **Caldrith klimato platuma.** Pagrindinis žemynas dabar ties pusiauju (gauna atogrąžų gamtą). Reikia leisti perkelti lapo centrą į pasirinktą platumą ir ilgumą.
- [ ] **Testai**: `pytest` įrankiams (`tools/`), Playwright – redaktoriaus pagrindiniams veiksmams (piešimas, teptukas, patikra, eksportas).

## 2. Svarbu (žemėlapio kokybė)

- [ ] **Srovių ir vėjų tikslinimas**: srovės pagal kranto formą ir vandenynų baseinus, sezoniniai vėjai (musonai).

- [x] **Aukščio modelis** – fizinis reljefo sluoksnis (1.3.0).
- [ ] **Upės pagal aukščio modelį** – upės teka žemyn nuo kalnų į jūrą; klimatas priklauso ir nuo aukščio; tikslesnis reljefas (didesnė raiška priartinus).
- [ ] **Keliai aplenkia kliūtis** – kelio paieška (A*) pagal dangos kainą: aplink ežerus ir kalnus, per perėjas, tiltai upėse.
- [ ] **Valstybių sienos pagal kranto liniją automatiškai** – vienu mygtuku apvesti visą salą ar žemyną; bendros sienos redagavimas vienu kartu abiem valstybėms.
- [ ] **Karo zonų laiko juosta** – datos, būklių istorija (užimta → mūšiai → atgauta), peržiūra pagal datą.
- [ ] **Regioniniai metų laikai** – žiema tik šiaurėje, ruduo tik tam tikrame regione.
- [ ] **Užrašų išdėstymas be persidengimų** – automatinis pavadinimų perkėlimas, lenkti pavadinimai palei upes ir kalnų grandines.
- [ ] **SVG ir PDF eksportas su piešinių ikonomis** – dabar SVG ženklai rašomi kaip taškai.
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

- [ ] Liečiamų ekranų (planšetės, telefonai) valdymas: dviejų pirštų artinimas, ilgas paspaudimas.
- [ ] Didelių žemėlapių našumas (>20 000 ženklų): sluoksnių talpinimas, erdvinis indeksas piešimui.
- [ ] Prieinamumas: klaviatūros naršymas paletėje, kontrastas.
- [ ] Nustatymų skydelis (greičiai, klimato juostos, numatytieji dydžiai).
- [ ] `SECURITY.md` užpildymas pagal projektą.
