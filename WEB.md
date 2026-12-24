# Caldrith žemėlapis svetainėje

Redaktorius yra statinė svetainė: `index.html`, `icons/` ir, jei norite, `maps/4k/`. Serverio programų ir duomenų bazės nereikia, todėl tinka bet koks svetainių talpinimas.

## 1. Gauti svetainės paketą

- **Iš redaktoriaus** – skiltis „Serveris (Linux)“ → **„⬇ Svetainei (ZIP)“**. Pakete bus jūsų dabartinis žemėlapis.
- **Iš GitHub** – *Actions → dist → Artifacts → caldrith-planet-server* → `caldrith-web-<versija>.zip`.
- **Vietoje:** paleiskite `python3 tools/make_dist.py --web`, paketas atsiras `dist/` aplanke.

Paketo turinys: `index.html`, `favicon.svg`, `apple-touch-icon.png`, `icons/`, `maps/4k/`, `.htaccess`, `_headers`, `nginx-caldrith.conf`, `embed-example.html`, `WEB.md`.

## 2. Įkelti

- **Įprastas talpinimas (cPanel, FTP):** išpakuokite ir įkelkite *visą turinį* į `public_html/` (arba į poaplankį, pvz. `public_html/zemelapis/`). `.htaccess` nustato failų tipus ir podėlį. Atidarykite `https://jusu-domenas.lt/` (arba `/zemelapis/`).
- **Netlify / Cloudflare Pages:** nutempkite išpakuotą aplanką į „Deploy“ (Netlify Drop) arba sukurkite projektą be kūrimo komandos. `_headers` pritaikomas automatiškai.
- **GitHub Pages:** saugykloje įjunkite *Settings → Pages → Source: GitHub Actions*. Darbo eiga „Paskelbti (GitHub Pages)“ jau paruošta.
- **Savas nginx serveris:** išpakuokite į `/var/www/caldrith`, naudokite `nginx-caldrith.conf`. HTTPS įjungsite su `certbot --nginx`.

Visi keliai santykiniai, todėl svetainė veikia ir domeno šaknyje, ir poaplankyje.

## 3. Nuorodos parametrai

| Parametras | Ką daro | Pavyzdys |
|---|---|---|
| `lang` | kalba: `lt`, `en`, `pl`, `ja`, `de`, `fr` | `index.html?lang=en` |
| `view` | vaizdas: `flat` (žemėlapis), `world` (pasaulis), `globe` (gaublys) | `index.html?view=globe` |
| `embed=1` | tik peržiūra: be šoninės juostos ir redagavimo įrankių; lieka vaizdai, kalba, PNG, artinimas, miestų planai ir apylinkės | `index.html?embed=1&lang=en` |

## 4. Įdėti į kitą puslapį

```html
<iframe src="https://jusu-domenas.lt/zemelapis/index.html?embed=1&lang=lt"
        style="width:100%;height:80vh;border:0" title="Caldrith žemėlapis" loading="lazy" allowfullscreen></iframe>
```

Pavyzdys – `embed-example.html`.

## Svarbu

- **Kiekvieno lankytojo pakeitimai lieka jo naršyklėje** (`localStorage`). Svetainė nieko neįrašo, todėl visi mato tą patį pradinį žemėlapį. Pradinis yra tas, kuris įdėtas į `index.html`, o redaktoriaus mygtukas „Svetainei (ZIP)“ įdeda jūsų dabartinį. Jei norite, kad visi matytų ir redaguotų tą patį žemėlapį, naudokite serverio paketą – žr. [SERVER.md](SERVER.md#bendras-žemėlapis).
- **Atnaujinti:** įkelkite naują `index.html` (ikonų dažniausiai keisti nereikia).
- **HTTPS** reikalingas funkcijai „Išsaugoti į failą“. Kitkam jis nebūtinas, bet rekomenduojamas.

---

# Caldrith map on a website (English)

The editor is a static site (`index.html`, `icons/`, optional `maps/4k/`), so any web hosting works; no server code or database is needed.

- **Get the package:** use the editor's **“⬇ For website (ZIP)”** button (it includes your current map), the GitHub *Actions → dist* artifact (`caldrith-web-<version>.zip`), or run `python3 tools/make_dist.py --web`.
- **Upload:** put the whole content into `public_html/` or into a subfolder (cPanel/FTP; `.htaccess` included), drop it on Netlify or Cloudflare Pages (`_headers` included), enable GitHub Pages, or use `nginx-caldrith.conf`. All paths are relative.
- **URL parameters:** `lang=lt|en|pl|ja|de|fr`, `view=flat|world|globe`, and `embed=1` for a view-only mode without the sidebar and editing tools.
- **Embed:** use `<iframe src="…/index.html?embed=1&lang=en" style="width:100%;height:80vh;border:0">` (see `embed-example.html`).
- Visitors' edits stay in their own browser; everyone starts from the map built into `index.html`. For one shared map that everyone sees and edits, use the server package (SERVER.md, “Bendras žemėlapis”).
