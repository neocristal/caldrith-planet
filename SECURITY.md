# Saugumo politika

## Palaikomos versijos

| Versija | Palaikoma |
|---|---|
| 1.8.x | ✅ |
| < 1.8 | ❌ (atnaujinkite į naujausią) |

## Kaip pranešti apie spragą

Prašome **nepranešti apie saugumo spragas viešuose „Issues“**. Naudokite GitHub privatų pranešimą:
repozitorijos skirtukas **Security → Report a vulnerability**.

Nurodykite: kas pažeidžiama, kaip atkartoti, kokį poveikį tai turi ir, jei žinote, kaip ištaisyti.
Atsakome per 7 dienas; patvirtintą spragą stengiamės ištaisyti per 30 dienų ir apie tai pranešame `CHANGELOG.md`.

## Ką verta žinoti apie šį projektą

- Redaktorius (`app/index.html`) veikia tik naršyklėje, be serverio ir be paskyrų. Duomenys saugomi naršyklės `localStorage` ir IndexedDB – kiti naudotojai jų nemato.
- **Importas** (projekto JSON, GeoJSON, Leaflet `data.json`) skaito tik duomenis; pavadinimai ir aprašymai į puslapį įrašomi kaip tekstas, ne HTML. Neįkelkite failų iš nepatikimų šaltinių, jei nesate tikri dėl jų turinio.
- **SQLite eksportas** (`caldrith_miestai.sql`) – tekstinės reikšmės ekranuojamos; `tools/cities_to_sqlite.py` naudoja parametrizuotas užklausas.
- Įrankiai `tools/*.py` skirti vietiniam naudojimui su jūsų pačių failais.
