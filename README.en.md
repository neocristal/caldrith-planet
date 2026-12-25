_Lietuviška versija: [README.md](README.md)_

# Caldrith planet — EnGarde vector map

A vector map editor and globe for the fantasy world **Caldrith** (EnGarde). A hand-drawn scanned map has been turned into vectors (coastlines, lakes, borders, rivers, mountains, names), and the editor lets you correct it, draw new territories, lay out relief, cities, roads, states and war zones, and view everything on a flat map, a world map or a spinning globe.

Current version – **1.31.0**:
- **painted medieval cartography** – watercolor land, mountain ranges and forest masses that gain detail as you zoom in;
- **rivers, mountains, borders and 70 cities** from the hand-drawn scan;
- **4K WebP** maps;
- editor and **map labels in 6 languages** (Lithuanian, English, Polish, Japanese, German, French); texts can be rewritten and your own languages added;
- **ZIP package for a Linux server** (port 31101, systemd, Docker);
- **surroundings map** around any settlement or castle;
- **ready to move to a website** (static package, view-only mode for embedding in another page);
- **shared map on the server** – everyone sees and edits the same map (with a key, versions and automatic sync);
- **roads avoid obstacles** – lakes, sea and mountains, going through passes, with bridges over rivers; both on the world map and in the surroundings map;
- **PDF for printing** – the map, town plan and surroundings on A4–A0 at print resolution;
- **journey planning** – the fastest route on foot, on horseback, by cart or by ship, with days and overnight stops;
- **terra incognita** – players see only explored places, which the game master reveals;
- **town plan editing** – buildings, castle, trees, streets, rivers, lakes, labels, numbered notable places;
- **a state for a whole island in one click** and shared borders edited for both states at once;
- **events and timeline** – battles, uprisings, floods with dates, war zone status history, the map at a chosen year;
- **city name check** – each city's name next to a clipping from the scan, to correct and confirm;
- **hex data** – terrain, resources, ruler and a note for every hex, with colouring and a summary by state;
- **backups** – backups of the shared map (JSON or SQLite) to GitHub and restore into the server ([BACKUP.md](BACKUP.md), in Lithuanian);
- **a living town plan** – hills, brooks, lanes to farmsteads, signposts with the direction and the next town, season and weather (also in the surroundings), four saved variants;
- **underground** – below towns (up to 2 levels) with secret exits and tunnels to other towns, standalone (up to 6 levels), editable.

Everything runs in the browser, in a single HTML file (`app/index.html`), with no dependencies. Icons are loaded from `app/icons/`.

---

## What the new map looks like

Painted cartography (1.12.0), created from the hand-drawn scan: mountain ranges where they are drawn, the scan's rivers and 70 named cities, watercolor land, forest masses, medieval parchment with curled corners.

| Whole sheet (far) | Medium zoom |
|---|---|
| ![Far](docs/screenshots/116_paint_far.webp) | ![Medium](docs/screenshots/117_paint_mid.webp) |
| **Close – more mountains and trees** | **World view** |
| ![Close](docs/screenshots/118_paint_near.webp) | ![World](docs/screenshots/120_paint_world.webp) |
| **Globe with moons** | **Scan recognition** (blue – rivers, brown – mountains, red – borders, green – cities) |
| ![Globe](docs/screenshots/121_paint_globe.webp) | ![Scan](docs/screenshots/119_scan_features.webp) |
| **Hand-drawn map area in 4K** ([full size](maps/4k/L3_caldrith_skenas.webp)) | **Whole world in 4K** ([full size](maps/4k/L0_pasaulis.webp)) |
| ![Scan area 4K](docs/screenshots/122_paint_scan_4k.webp) | ![World 4K](docs/screenshots/123_paint_world_4k.webp) |

More – [docs/screenshots](docs/screenshots/README.md) and [maps/4k](maps/4k/).

## Screenshots

| | |
|---|---|
| ![World view with physical relief and ocean currents](docs/screenshots/070_p1.webp) | ![Globe with the moons Aelira and Morrhūna, day and night](docs/screenshots/114_sk2.webp) |
| World view: physical relief and ocean currents | Globe: moons, day and night |
| ![Road network, borders, frame and cartouche](docs/screenshots/036_g2.webp) | ![States and war zones](docs/screenshots/060_s_1.webp) |
| Road network, borders, cartouche, legend | States and war zones (zebra) |
| ![Environment icons on a continent](docs/screenshots/054_r3.webp) | ![Nature and symbols by scale](docs/screenshots/103_fin_15.webp) |
| Environment icons | Nature by climate, symbols by scale |
| ![City icons in summer](docs/screenshots/056_m1.webp) | ![City icons in winter](docs/screenshots/057_m2.webp) |
| Cities in summer | The same cities in winter |
| ![Generated city plan](docs/screenshots/074_cv1.webp) | ![Vectorized scan](docs/screenshots/009_wd_crop.webp) |
| City plan (**“Go to city”** („Eiti į miestą“)) | Scan vectorization |

All screenshots taken during development (151) – [docs/screenshots](docs/screenshots/README.md) (descriptions in Lithuanian). The latest ones are in the section [What the new map looks like](#what-the-new-map-looks-like).

## Contents

- [What the new map looks like](#what-the-new-map-looks-like)
- [Screenshots](#screenshots)
- [Quick start](#quick-start)
- [Planet and scale](#planet-and-scale)
- [Views](#views)
- [Tools](#tools)
- [Layers](#layers)
- [Symbols and icons](#symbols-and-icons)
- [Brush: relief, rivers, roads](#brush-relief-rivers-roads)
- [Clear and regenerate](#clear-and-regenerate)
- [Painted cartography and the scan](#painted-cartography-and-hand-drawn-scan-content)
- [Nature by climate](#nature-by-climate)
- [States and war zones](#states-and-war-zones)
- [Physical map (layer)](#physical-map-layer)
- [Ocean currents](#ocean-currents)
- [Underground](#underground)
- [Hexes](#hexes)
- [Events and timeline](#events-and-timeline)
- [Journey planning](#journey-planning)
- [Terra incognita (for players)](#terra-incognita-for-players)
- [Cities: plan and description](#cities-plan-and-description)
  - [Plan surroundings, season and weather](#plan-surroundings-season-and-weather)
  - [Editing the town plan](#editing-the-town-plan)
- [Cartography](#cartography)
- [Placement check (nothing overlaps)](#placement-check-nothing-overlaps)
- [Scale and thinning](#scale-and-thinning)
- [Saving, export, import](#saving-export-import)
- [4K maps (WebP)](#4k-maps-webp)
- [Sidebar and renaming](#sidebar-and-renaming)
- [PDF for printing](#pdf-for-printing)
- [Website (move to your own site)](#website-move-to-your-own-site)
- [Linux server (ZIP)](#linux-server-zip)
  - [Shared map](#shared-map)
- [Languages and texts](#languages-and-texts)
- [Project structure](#project-structure)
- [Rebuilding from sources](#rebuilding-from-sources)
- [Tests](#tests)
- [Data format](#data-format)
- [Known limitations](#known-limitations)
- [License](#license)

---

## Quick start

Published editor: <https://neocristal.github.io/caldrith-planet/>. It is updated after every change on the `main` branch, but **works only once GitHub Pages is enabled**. Pages is not yet enabled for the repository, so the address does not work. Until it is, the “Paskelbti (GitHub Pages)” workflow skips publishing with the notice “GitHub Pages neįjungtas” (before, it failed with “Get Pages site failed … Not Found”, and *Deployments → github-pages* showed failures).

How to enable it: in the repository go to **Settings → Pages → Build and deployment → Source: GitHub Actions**. After the next change on the `main` branch, or after running *Actions → Paskelbti (GitHub Pages) → Run workflow*, the editor will appear at that address.

Until Pages is enabled, the editor can be opened as an artifact, locally (below) or on your own server (see [Linux server (ZIP)](#linux-server-zip)).

Locally: icons are loaded via `fetch`, so the page must be opened through a local server (if you open `index.html` straight from disk, there will be no icons, but the map will work with line symbols):

```bash
python3 tools/serve.py
```

Then open <http://localhost:31101/> in your browser (4K maps – <http://localhost:31101/maps/4k/>). Another port: `--port N` or `CALDRITH_PORT=N`; to make it reachable from other computers on the network – `--host 0.0.0.0`.

On your own Linux server – see [Linux server (ZIP)](#linux-server-zip): download the ZIP from the editor or GitHub and run `python3 tools/serve.py --host 0.0.0.0` or `sudo sh deploy/install.sh`.

## Planet and scale

| Parameter | Value |
|---|---|
| Radius | 8 282 km (Earth × 1.3) |
| Equator length | 52 039 km |
| Height of the original sheet | 150° of arc (≈ 21 683 km), adjustable in the **“Planet”** („Planeta“) section |
| Sheet center | 0° latitude, 0° longitude by default; can be moved in the “Planet” section (e.g. to 45° N – the temperate zone) |
| One pixel of the original (14 736 px wide) | ≈ 1.55 km |

The sheet is placed on the sphere using an azimuthal equidistant projection, with the sheet center at 0° longitude, 0° latitude. All areas and lengths are computed on the sphere (great-circle distances, spherical area).

## Views

- **World** (default) – equirectangular projection: longitude horizontally −180…180°, latitude vertically. Continents crossing the 180° meridian are shown on both edges; areas covering a pole are closed correctly.
- **Map** – view of the original sheet; a dashed frame shows the sheet, and the whole planet lies around it (a circle whose edge is the antipodal point).
- **Globe** – a spinning sphere with a graticule.

Editing works in all three views. The last selected view is remembered.

## Tools

| Tool | Key | What it does |
|---|---|---|
| Select | V | Select an object, drag points; double-click on an edge – new point, Delete – remove. Shift + drag moves the whole object (in the flat view). |
| Territory | P | Polygon: click points, Enter or double-click – finish, Esc – cancel. |
| Line | L | Polyline. |
| Label | T | Text with size and rotation. |
| Marker | M | Places the chosen symbol at the clicked spot (you can place several in a row). |
| Brush | B | Dragging scatters symbols or draws a river, road, trail, border, current, wind, underground river. Pan the map with the right mouse button. |
| Measure | R | Distance along the planet's surface and travel time based on terrain (for a route with overnight stops see [Journey planning](#journey-planning)). |

**Deleting icons**: select an icon and press the **“🗑 Delete”** („🗑 Ištrinti“) button that appears next to it, or Delete. Several icons – Shift + click; an area – Ctrl (⌘) + drag.

**Sky**: in the globe view there are two moons orbiting in opposite directions – the nearer silver Aelira and the farther reddish Morrhūna – and a sun with day, night and twilight; everything can be switched on and off and its speed changed (the **“Sky (globe)”** („Dangus (gaublys)“) section).

**Globe**: when you fling the globe it keeps spinning and slows down to a slow rotation; a click stops it.

**Rotating icons**: double-clicking an icon brings up a rotation ring – ↺ rotates counterclockwise, ↻ clockwise (15° at a time, 5° with Shift); the pink handle can be dragged freely; the keys `[` and `]` and the **“Rotation°”** („Posūkis°“) field in the panel do the same. Double-click again to leave rotation mode.

The **“Tools”** and **“Files”** groups in the top bar collapse (▸/▾) so that the bar fits on one line. On screens narrower than 1800 px, “Files” (PNG, PDF, Export, Import, Reset) starts collapsed – click **“▸ Files”**; on a phone both groups start collapsed. The choice is remembered. Undo – Ctrl+Z, redo – Ctrl+Y. Map zoom – Ctrl (⌘) and + / − (Ctrl+0 – initial view); these keys zoom the map, not the whole page. In the top-right corner of the map: **☰** collapses or expands the sidebar (key `\`, the state is remembered), **⛶** switches to full screen (key `F`). Tips are hidden behind the round “?” button.

## Layers

Each layer has a name, line and fill colors, fill opacity, line width, visibility and lock. Layers can be created, renamed, moved up and down, and removed. New objects are drawn into the selected layer.

Initial layers: Land, New lands (generated), Lakes and inland seas, Borders/rivers/mountains (from scan), States, War zones, Rivers, Roads, Trails, Sea routes, Borders and boundaries, Sea currents, Winds, Underground rivers, Fine details, Relief, Nature (generated), Terra incognita, Water names, Region names, My objects.

## Symbols and icons

**Line (vector) symbols** – 60+ symbols in the style of old maps, grouped into sections: settlements, roads and boundaries, sea, economy and resources, relief, vegetation and climate, waters, adventures and landmarks.

**Colored drawn icons** (`app/icons/`):

- **Environment** – 153 icons, 25 kinds (`atlas.webp`): waves, ships, monsters, whirlpools, islands, sea rocks, forests, conifers, rainforests, shrubland, mountains, volcanoes, glaciers, plateaus and canyons, hills, caves, deserts, oases, swamps, lakes, etc.
- **Cities** – 267 icons, 97 different objects with **summer, autumn and winter** variants (`city_atlas.webp`): quarters, houses, buildings (churches, taverns, mills, smithies…), squares, stone walls, palisades, ruins, street pieces.

Each icon is assigned to a kind, so it automatically becomes a variant of that kind – for example, “Mountains” are drawn with one of 13 mountain drawings, “Capital” as a fortified city, “Village” as a hut. The variant is chosen per object, so masses do not look uniform. Each icon can also be picked individually from the palette's drop-down sections “Environment: …” („Aplinka: …“) and “Cities: …” („Miestai: …“).

When the season changes, the city icons switch to their autumn or winter variant. In the **“Cartography”** („Kartografija“) section you can switch back to line symbols.

Symbols are **not labeled automatically** – the legend shows what they mean. A name can be entered after selecting a symbol.

## Brush: relief, rivers, roads

- **Masses** (forest, mountains, hills, swamp, desert…) – dragging scatters symbols randomly: denser in some places, sparser in others, thinning out at the edges. Width and density are set with sliders.
- **River** – drag from source to mouth; the channel meanders by itself. Up to 6 tributaries appear from nearby mountains, volcanoes, springs, hills, forests, swamps and lakes, flowing in downstream.
- **Road / trail** – the ends snap to settlements and other objects and to existing roads (forming a junction). Where it crosses a river, a road gets a bridge and a trail a ford.
- **Roads avoid obstacles (follow terrain)** – on by default, a checkbox in the “Symbols” section. A drawn road or trail runs between your points along the cheapest route (A* search by terrain cost):
  - around lakes and sea;
  - avoiding mountains: high ground from the relief model and the scan's mountain ranges;
  - through passes, where the climb is smallest;
  - over rivers – with a bridge;
  - joining existing roads instead of running next to them.

  Draw a rough route and the road finds its own way. The same search is used when generating villages with roads and by “Regenerate everything”, and on a finer grid in the surroundings map.

![A road going around the mountains](docs/screenshots/133_roads_astar.webp)
- **Sea route** snaps to ports and lighthouses; also **border (boundary)**, **sea current** and **wind** (with direction arrows), **underground river**.
- Rivers and roads clear their path: decorative symbols lying on it are removed.

## Clear and regenerate

The **“Clear and regenerate”** („Išvalyti ir perkurti“) section (in the sidebar, above **“Nature by climate”** („Gamta pagal klimatą“)):

- **“Clear selected”** („Išvalyti pažymėtus“) – removes the checked groups:
  - cities, villages, castles and ports;
  - rivers;
  - roads, trails and sea routes;
  - nature and relief symbols;
  - scan lines;
  - states, borders and war zones;
  - currents and winds;
  - names (unchecked by default);
  - “My objects” (unchecked by default).

  Land, seas and lakes always remain. It must be pressed twice (**“Really clear?”** („Tikrai išvalyti?“)). A version is saved automatically before clearing, and Ctrl+Z restores everything.
- **“↻ Regenerate everything”** („↻ Perkurti viską“) – generates and places on the map:
  - new relief;
  - **rivers based on relief**: from the mountains down to the sea or a lake, with tributaries, spread evenly over all land masses;
  - nature by climate;
  - villages, towns and cities (on the coast or on a river);
  - roads between settlements;
  - ocean currents.

  Symbols are not placed on rivers and roads, and rivers do not cross hand-placed symbols. Hand-placed objects remain.

## Painted cartography and hand-drawn scan content

**“🎨 Regenerate cartography”** („🎨 Perkurti kartografiją“) (in the “Clear and regenerate” section) paints a medieval-style map, like old illustrated maps:

- **land is painted in watercolor** by climate and elevation: green plains, yellowish dry lands and deserts, darker forest areas, whitish mountains, snow and ice;
- **mountains are drawn as ranges**, not as single icons. In the hand-drawn scan area they stand where they are drawn in the scan, elsewhere they follow the relief. A light western slope, a shaded eastern slope with hatching, the highest peaks with snow;
- **forests** form masses (deciduous, coniferous, tropical). Hills, dunes and swamps are drawn too;
- **zooming in adds detail**: smaller mountains and trees appear, and large ones give way to smaller ones. **Zooming out** makes symbols smaller and denser until they merge into continuous ranges and masses;
- symbols are not placed on rivers, roads, cities or names. Ships, monsters and islets remain at sea;
- to switch it on or off: *Cartography → Painted map*. Since 1.12.1 it is on by default. For maps saved earlier, a version is saved first and the old scattered nature symbols are removed.

**Scan content** – `tools/scan_features.py` (high-resolution center scan `source/caldrith_scan_center_hi.webp` → `data/scan_features.json`):

| In the scan | How it is recognized | On the map |
|---|---|---|
| Gray pencil | median stroke darkness ≥ 96 | **17 rivers** (“Rivers” layer), shaded **lakes** |
| Black ink peaks | density of short strokes | **mountain areas** (5 488 points) – relief and mountain ranges |
| Long black lines | outside mountain areas | **borders** (“Borders and boundaries” layer) |
| Circles ◎ / ○ | ◎ – city, ○ – town; position refined by a ring search | **70 named cities** (“Cities (from scan)” layer) |

The scan is aligned with the map automatically (SIFT + RANSAC; 1 scan pixel ≈ 5.3 km). The old fragmented lines (layers “Borders, rivers, mountains”, “Fine details”) are hidden but remain in the layer list.

The city names were read from the scan by hand and listed in the tool (`CITIES`), because automatic text recognition could not handle the small handwritten names. If a name is inaccurate, fix it there or in the editor.

Scan cities shrink at a distance and do not overlap each other, and names are shown only when zoomed in and only where they fit. Maps saved earlier receive the scan's rivers, lakes, borders, cities and mountains once.

![Painted map](docs/screenshots/117_paint_mid.webp)

## Nature by climate

The **“↻ Regenerate all flora”** („↻ Perkurti visą florą“) button deletes everything and lays it out again with new relief (mountain ranges follow the elevation model). The **“Arrange nature”** („Išdėstyti gamtą“) button fills all land masses by latitude, as on Earth:

| Zone | What is placed |
|---|---|
| polar | glaciers, tundra |
| subpolar | tundra, winter forest |
| taiga | conifers, fields, swamps |
| temperate | forests (occasionally mysterious), fields, hills |
| subtropical | savannas, fields, hills, deserts |
| desert | deserts, plateaus, oases, ruins |
| equatorial | rainforests, swamps, savannas |

The **“Climate”** („Klimatas“) slider (−20 %…+20 %) shifts the zones toward colder or warmer. Optionally, villages and towns are generated with roads between them (also to your own cities; the roads go around water and mountains, with bridges over rivers), as well as sea symbols. Placement follows the true area on the planet, so the far side is not overcrowded. Everything goes into a separate layer and can be removed with one button.

## States and war zones

- **States** – a separate layer. Click **“+ New state”** („+ Nauja valstybė“), then points around the territory. Points snap to the coast and to neighboring borders, so shared borders coincide. Each state has its own color tint and its name at the center of its area. **The state border is drawn in black** as a dash-dot line. The color and border are shown only on land.
- **“🪣 Whole island”** („🪣 Visa sala“) – click an island or continent:
  - if the island has no states yet, the new state gets the **exact coastline**;
  - if it already has some, only the **remaining free part** is filled, with no gaps or overlaps, and the border with a neighbour is taken **from the neighbour’s own border points**;
  - places that already belong to a state are not taken over.
- **A shared border is edited once:**
  - when you drag a border point, the neighbouring state’s (or war zone’s) point in the same place moves with it;
  - a new point on a shared edge (double-click) is inserted into both;
  - a deleted point (Delete) disappears from both.

![Whole island: the rest of the continent](docs/screenshots/141_states_fill.webp)
- **War zones** – a separate layer; a zone is marked with **zebra** (diagonal stripes):
  - **red** – occupied;
  - **green** – reclaimed;
  - **blue** – battles under way.

  The status can be changed after selecting the zone. The legend shows all states and war zone statuses.

## Physical map (layer)

The **“Create / recalculate physical layer”** („Sukurti / perskaičiuoti fizinį sluoksnį“) button (in the **“Physical map and currents”** („Fizinis žemėlapis ir srovės“) section) adds the layer **“Physical relief (elevations and depths)”** („Fizinis reljefas (aukščiai ir gyliai)“):

- an elevation model of the whole planet on a 0.5° grid: land rises with distance from the coast, mountain areas come from “ridged” noise and from your mountain, volcano, glacier and hill symbols;
- the sea deepens with distance from the coast (shelf → deep sea), lakes are shallow;
- hypsometric colors: green (lowlands) → yellow → brown → white (> 4 000 m); bathymetry: light → dark blue; ice at high latitudes;
- hillshading from the northwest; the legend shows elevation and depth scales.

The layer is switched on and off with the eye icon, and its intensity with **“Fill”** („Užpildas“). When it is on, land and lakes are drawn with a thin outline only. After changing coastlines or mountains, the relief must be recalculated with the same button.

## Ocean currents

- **“Generate ocean currents”** („Sugeneruoti vandenynų sroves“) – as on Earth: near the equator currents flow west, in the mid-latitudes east; a current that hits a continent turns along the coast: toward the pole it is **warm** (red), toward the equator **cold** (blue). This forms gyres.
- Each current gets a name after the nearest region or state (e.g. “Warm Aradija Current” („Šiltoji Aradijos srovė“)); if there is nothing nearby, an invented one.
- Arrows show the direction of flow; the name is written along the current.
- **“+ Warm current” / “+ Cold current”** („+ Šilta srovė“ / „+ Šalta srovė“) – draw by hand (drag in the direction of flow). After selecting a current, you can switch it between warm and cold and change its name.

## Underground

In old times cellars and tunnels were dug beneath towns, leading out beyond the walls. The editor can generate an underground and let you edit it.

**Below a town** (in the town plan – **“⛏ Underground”**) – up to **2 levels**:

- level 1 – cellars under important buildings (a crypt under the church, a vault under the castle or manor, a prison under a tower, storerooms, the inn's cellar), a cistern under the square, corridors joining them and **secret exits beyond the walls**; a faint shadow of the town plan helps with orientation;
- level 2 – catacombs, crypts, a prison, a shrine; the stairs down and up line up;
- **tunnels to other towns** – on the right, “Tunnels to other towns” → choose a town → “Connect”. The tunnel runs to the edge of the plan in that town's direction, with a label (direction, distance); the link works both ways – it also shows in the other town's underground.

**Standalone underground** (select any map symbol – ruins, a mountain, a mine, a fortress – and press **“⛏ Underground”**) – up to **6 levels**: rooms, halls, crypts; deeper down – caves with irregular edges and winding passages; in mines – shafts and mine carts; the deepest level has a treasury.

**Editing** – each level separately (the “1 2 …” buttons, “Levels” – how many):

- **Select and drag** – rooms, corridors, symbols, labels; Delete – remove; Ctrl+Z – undo;
- **Room** – drag a rectangle (a room never overlaps another); for the selected room – its kind and name (numbered in the legend);
- **Corridor** – click points, double-click or Enter to finish;
- **Symbol** – stairs, doors, secret doors, chest, coffin, well, trap, altar, statue, grate, bones, barrels, mine cart, exit;
- **Label**, **Delete**, **Another variant** (regenerate).

The legend (room kinds and symbols) is drawn on the plan – no labels next to symbols. The underground is saved with the map and exports to PNG and PDF.

![Underground below a town](docs/screenshots/148_underground_city.webp)
![Standalone underground – caves](docs/screenshots/149_dungeon_caves.webp)

## Hexes

In the **“Hexes”** („Šešiakampiai“) section, each hex of the grid (~150 km across, with Q/R numbers as shown at the bottom) can be given game data:

- **Terrain** is set **automatically from the map**: plains, forest, hills, mountains, desert, swamp, glaciers, water; on the painted map – from its climate. It can be changed, e.g. to “Farmland”.
- **Ruler** – automatically **from state borders**; you can pick another state, “No one's” or type your own (e.g. “Free city”, a tribe).
- **Resources** – 12 kinds: 🪵 timber, 🌾 grain, ⛏️ iron, 🪙 gold, 🪨 stone, 🐟 fish, 🧂 salt, 🍇 wine, 🐎 horses, 🌶️ spices, 💎 gems, 🦊 furs. When zoomed in, their symbols are shown at the hex centres.
- **Note** – free text.

How to use it:

- **“⬡ Hex”** – click a hex on the map, and its data appears in the section.
- **“Paint by dragging”** – dragging copies the selected hex's terrain, ruler and resources onto other hexes.
- **“Restore automatic values”** – discards the manual changes.
- **Colour by:** terrain, ruler, or where there are resources – in every view (map, world, globe).
- **A summary** by state: how many hexes, approximate area and resources (e.g. “Daglaga: 5340 hexes (~83.5 million km²) · ⛏️4 🪙1”).
- Only what you change by hand is saved; the automatic values are recalculated when the map changes.

![Hex data](docs/screenshots/145_hexes.webp)

## Events and timeline

In the **“Events and timeline”** („Įvykiai ir laiko juosta“) section:

- **New event:**
  - choose a type (⚔️ battle, ✊ uprising, 🌊 flood, ☠️ plague, 🔥 fire, 👑 coronation, 📜 treaty, 🏰 founding, 🧭 discovery, 🐉 monster, 🌋 earthquake, ⭐ other);
  - enter the year and name, click **“+ Place on the map”** and click the spot;
  - the event appears in the “Events” layer.
- **Time for any object:**
  - select a town, state, road or an old marker (e.g. “Battle of Britalija”) and, in the “Selected object” section, enter **from** and **to** which year it existed;
  - for a **war zone** – a **status history**: “+ Status from year” adds a row (occupied → battles under way → reclaimed).
- **“Show the map at a date”:**
  - a slider and a year field; ▶ plays the time;
  - the map shows only what existed that year: towns and states from founding to fall, war zones with that year’s status (also in the legend);
  - events (battles, floods…) stay visible for a few years after them (in the settings, 5 by default);
  - the current year is shown on the map under the cartouche; the **year label** (e.g. “AD”, “IC”, “after the Flood”) can be changed.
- **The event list** – all dated objects by year; those active in the chosen year are highlighted; clicking one shows the place on the map and selects the object.
- Works in every view; dates are saved with the project (and in the shared server map).

![Timeline](docs/screenshots/142_timeline.webp)

## Journey planning

In the **“Journey”** („Kelionė“) section choose **from** where and **to** where (named settlements) and **how**: on foot, on horseback, by cart or by ship. **“Plan the journey”**:

- finds the **fastest route** (A* search by time): roads are fastest; plains, hills, forest, desert, mountains, glaciers and swamps are progressively slower. By ship – over water between coastal places;
- shows the **distance**, the **number of days** and how much of the way goes over each terrain;
- **a list of days with overnight stops**: if the way passes a settlement in the last part of the day, the night is spent there (a shorter day), otherwise in the open;
- draws the route on the map with day markers (A – start, B – destination); markers never overlap – fewer are shown when zoomed out;
- **⇄** swaps the direction; **“Save”** adds the route as a line in the “Lines” layer; **“Clear”** removes it from the map.

**Speeds** (km per day on a road): on foot 30, on horseback 50, by cart 35, by ship 120. They can be changed and are saved with the project. If no land connects the places, the planner suggests the ship.

![A journey route](docs/screenshots/136_trip.webp)

## Terra incognita (for players)

The **“Terra incognita (for players)”** section turns on **unknown lands**: players see only explored places, and the unexplored ones are covered with hatched parchment. Neither towns nor labels show through it.

- **The game master** sees the whole map, with unexplored places only dimmed. The **“Show as players see it”** checkbox shows the real player view.
- **Reveal:**
  - **with the brush** – drag across the map;
  - **around the selected** object – a town, line or area;
  - **along the journey** – along the planned route (see [Journey planning](#journey-planning)).

  The radius is 20–2000 km. **“Cover with brush”** hides a place again; **“Reveal all”** / **“Cover all”**. Esc ends the brush, Ctrl+Z undoes.
- **In the player view:**
  - unexplored objects cannot be clicked;
  - the journey lists show only explored settlements;
  - the overview inset is hidden.

  The compass, legend and frame remain.
- The section shows how much of the land has been explored (in percent).
- **Give players a link** with `?player=1` or the view-only mode `?embed=1` (see [Website](#website-move-to-your-own-site)). What is revealed is saved with the project. With the [shared map](#shared-map), players see newly revealed places within ~15 s.
- Works in every view: map, world and globe.

| Player view | Game master view |
|---|---|
| ![Player view](docs/screenshots/137_fog_players.webp) | ![Game master view](docs/screenshots/138_fog_gm.webp) |

## Cities: plan and description

When you select a city (capital, city, town, village, port, fortress or quarter icon), two pill-shaped buttons appear below it:

- **“Go to city”** („Eiti į miestą“) – generates a city plan from the city icons: a square in the center, streets leading from it, a stone wall with towers and gates (capital, city, port, fortress) or a palisade (town), houses along and between the streets, important buildings (church, town hall, tavern, smithy, arena…), fields and farmsteads outside the wall. If the city stands by a sea or lake on the world map, the water appears on the same side in the plan (with piers and ships); a river comes with bridges and a mill. Nothing overlaps. **“Another variant”** („Kitas variantas“) – a different layout; PNG – an image, PDF – for printing (A4–A0). The plan is rebuilt from a seed, so it stays the same.
- **“Describe city”** („Aprašyti miestą“) – name, type, population, ruler, state (determined automatically from the states layer), factions and guilds, goods and resources, defense, history, notes for the game master.

Descriptions are saved together with the map (project JSON, field `cities`). **SQLite**: in the editor “Export → Cities (SQLite .sql)” („Eksportuoti → Miestai (SQLite .sql)“) or `python tools/cities_to_sqlite.py projektas.json caldrith.db`.


### Plan surroundings, season and weather

Around the town there is a landscape instead of a flat colour:

- **hills and mountains** – drawn as old-style mounds with hatched shading; where the world map has hills or mountains around the town, there are more and bigger ones;
- **brooks** – from the hills or the edge of the plan into a river, lake, pond or the sea, with footbridges across roads; a **pond** if the plan has no lake; **marshes** if there are swamps around the town;
- **woodland ground** under groups of trees;
- **lanes to every farmstead** outside the walls – from the nearest road, street or other lane, going around buildings;
- **signposts** where a road leaves the plan: a wooden post with boards, a stone milestone or a Viking rune stone. The board shows the direction (an arrow and the compass point) and where the road leads: the nearest town or village in that direction with its distance, another state, or the sea.

On the right, below the city data:

- **Season** – from the map, spring, summer, autumn or winter. The grass, fields (green, ripe, stubble, ploughed, snow-covered), water, roads, the square, trees (autumn colours, snowy firs) and roofs change.
- **Weather** – clear, cloudy, rain, fog, snowing or storm (with lightning).

Both settings are saved with the town and are included in PNG and PDF.

The same settings also apply to the **surroundings map**: land, fields, water, roads, mountains and forests (autumn colours, snow in winter), farmsteads and the weather.

![Surroundings in autumn](docs/screenshots/150_env_autumn.webp)
![Surroundings in winter](docs/screenshots/151_env_winter_snow.webp)

**Variants.** “Another variant” no longer discards the previous plan: the **first** and the **next three** variants are kept, with all manual changes (✎). The “1 2 3 4” buttons on the right switch between them.

![The town plan in autumn](docs/screenshots/146_city_autumn.webp)
![The same town in winter](docs/screenshots/147_city_winter_snow.webp)

### Editing the town plan

In the town plan window, the **“✎ Edit plan”** button (at the top, or in the “✎ You can edit the city yourself” box on the right, below the city data) opens the editor. The generated plan can be changed however you like – as in old town maps:

- **Select and drag:**
  - drag a building, label, street, river or lake;
  - **Delete** removes it, **[** and **]** rotate, **+** and **−** change the size;
  - in the panel: name, size, rotation (for a river – width).
- **Building** – a palette by group: houses, buildings (church, inn, market hall, mill…), **castle and defences** (castle gate, towers, gates, walls, palisades), squares and gardens, trees and nature, ruins. A size is suggested by type (a castle is larger).
- **Trees** – a brush: drag to plant trees or a forest.
- **Street**, **River**, **Lake** – click the points (Enter or double-click to finish). Where a street crosses a river – a bridge.
- **Label** – free text on the plan (a place name, a quarter); the size can be changed.
- **Named buildings** get a number and appear in the **“Notable places”** legend in the corner of the plan.
- **Nothing overlaps:**
  - a building is placed in the nearest free spot;
  - one dropped on another moves aside;
  - a new street, river or lake removes the houses, trees and fields under it (Ctrl+Z restores them);
  - trees are not planted on fields or water.
- **Undo** (Ctrl+Z), **“Restore generated”** (click twice).
- **Saving:** manual changes are saved with the city (in the project, versions and the shared server map). “Another variant” discards them only when clicked twice.
- The generated plan now also has **cross streets between the houses** (rings around the square), and wall towers and gates no longer sit on houses.

| Editor | Generated plan |
|---|---|
| ![Town plan editor](docs/screenshots/139_city_editor.webp) | ![Streets between houses](docs/screenshots/140_city_streets.webp) |

### Surroundings map

When you select any settlement or castle (capital, city, town, village, fortress, port), a **“Surroundings”** („Apylinkės“) button appears. In the city plan window it switches to the surroundings and back. It opens a detailed map of the area around it:

- **from the world data:**
  - the real coastline and lakes with a winding, natural shoreline;
  - rivers and roads;
  - neighboring settlements with names;
  - mountains: in the scan area – where they are drawn, elsewhere – by relief;
  - forests, deserts and swamps by climate;
- **generated:**
  - patches of fields around the settlement;
  - farmsteads and hamlets along the roads;
  - roads to the neighbors and to the edges – A* search around lakes and sea, avoiding mountains, through passes; new roads join existing ones;
  - bridges where a road crosses a river;
  - a mill by the river;
- **size by type:** capital – 60 km radius, city – 50 km, town – 38 km, fortress – 32 km, village – 26 km;
- if the settlement stands on an island that does not exist in the world data, the island is created;
- **“Another variant”** – a different layout (the seed is saved with the city); **PNG** – download (`apylinkes_<vardas>.png`); **PDF** – for printing (A4–A0).

![Surroundings of Engora](docs/screenshots/128_env_engora.webp)

![Surroundings of Kalidar: roads between the mountains](docs/screenshots/134_env_roads_kalidar.webp)

## Cartography

- Compass rose, a frame with corner ornaments and a cartouche with the map title.
- Scale bar in kilometers and a representative fraction (e.g. 1 : 15 million).
- Graticule with numbers; a hex grid (50 px, the same as in the original Leaflet map, with the Q/R number shown at the bottom).
- Automatic legend built from the symbols used and the visible layers; clicking its header collapses and expands the legend.
- Season (summer, autumn, winter) – changes the tints of land and trees and the city icons.
- Parchment palette; the sea color can be changed.
- “Terra incognita” – a hatched layer of unexplored areas (areas drawn by hand); for the fog for players see [Terra incognita (for players)](#terra-incognita-for-players).
- **Travel time**: when measuring, the route is split every ~20 km and the terrain is determined at each point (road, plain, hills, forest, desert, mountains, glaciers, swamp, sea). Speeds in km per day (on foot / on horseback): road 30/50, plains 25/40, hills 20/30, forest 18/24, desert 15/22, mountains 12/14, glaciers 10/10, swamps 8/8, sea by ship 120.

**Medieval parchment** (Cartography → Style, default): parchment texture with stains and darkened edges, a checkered old-map border, curled parchment corners and the title on a ribbon with rolled ends. **“Simple frame”** („Paprastas rėmelis“) – the previous look.

### Compliance with cartographic requirements

| Requirement | How it is implemented |
|---|---|
| Scale | Scale bar in kilometers and a numeric ratio (e.g. 1 : 24 000 000) on the map, also in the PNG image and the PDF |
| Legend | Automatic, built from the symbols and layers used; collapsible |
| Coordinate system | Longitude and latitude: graticule with numbers, cursor coordinates at the bottom; hex grid |
| North arrow | Compass rose rotated to true north (in the flat and globe views north is not always up) |
| Projection | Note at the bottom: the projection name and how it distorts |
| Title | Cartouche at the top |
| Label colors | Waters – blue, regions and states – black, natural features – brown (separate layer “Natural names” („Gamtiniai pavadinimai“)) |
| Symbols | Selectable: colored drawings, medieval line art or **standard conventional signs** (capital – star, cities – black dots, mountains – brown ^^^) |
| Inset | **“Overview · whole world”** („Apžvalga · visas pasaulis“) – a small map of the whole world with a frame for the current view; clicking it pans to that place |
| Coastlines | A dark coastline and several “water lines” along the shores of seas, oceans and lakes |
| Phones and tablets | Two-finger zoom and pan, rotating the globe with a finger, long press – add to selection; the legend starts collapsed |
| Simplicity, hierarchy | Layers can be hidden; when zoomed out, small symbols disappear first and the capital remains |

## Placement check (nothing overlaps)

Before any symbol is placed, the editor checks what is already at that spot: lakes and sea, rivers, roads and trails, other symbols.

- Land symbols are not placed in water or on a river, road or another symbol; sea symbols (ships, rocks, islands, waves, monsters) – only in water; coastal objects (port, lighthouse, bridge, ford, mill…) – next to water.
- The brush fills only free spots and reports what was skipped.
- A marker placed on an occupied spot is moved to the nearest free spot.
- The generator checks everything at once.

### Cities by geography

Every city is checked against the actual map layers (land, lakes, rivers):

- A **coastal city** (water within 25 km) is pulled to the coast so that it touches the water; in the city plan the sea or lake is shown in the direction where it is on the map.
- A **port** is always placed on the coast (searched up to 60 km away); if there is no water nearby, the port is not placed.
- A **river city** (river within 20 km) is moved onto the river, so the river divides the city in two – in the plan it flows through the city in the same direction as on the map, and roads cross it on bridges. A river that is not on the map is no longer drawn in the plan.
- This check runs when a city is placed, when it is dragged, and when villages are generated. It is switched off with the **“Snap cities to coasts and onto rivers”** („Pritraukti miestus prie kranto ir ant upių“) checkbox (in the **“Cities and geography”** („Miestai ir geografija“) section).
- **“Check cities”** („Patikrinti miestus“) lists the cities that do not match the map (click to show); **“Fix all”** („Pataisyti visus“) moves them (Ctrl+Z – undo). The selected city's section shows its geography and a **“Snap to water”** („Pritraukti prie vandens“) button.
- **“Check names against the scan”** („Tikrinti vardus pagal skeną“) – the 70 city names were read from the hand-written scan, so some may be inaccurate (e.g. the scan says “VUETRUKS”, the map “Vuetrauks”). For each city the window shows a **clipping from the scan** (the circle and its label), an editable name and **“Correct”**:
  - Enter confirms and moves to the next;
  - “Unchecked only” hides the confirmed ones, and the search finds a city;
  - ⌖ shows the city on the map;
  - the top shows how many have been checked (e.g. “12 / 70”); confirmations are saved with the project.

  ![City name check](docs/screenshots/144_name_check.webp)
- Rivers are taken from the “Rivers” layer (drawn with the brush or a line); in the scan layer “Borders, rivers, mountains” the rivers are not separated from the borders, so they are not checked.

## Scale and thinning

- **Size is always proportional to ground distance**: when zoomed in, symbols are shown at their true size (km). When zoomed out, they are generalized – fewer and fewer symbols are kept (at a ~5 000 km scale bar only a few overview ones), each representing its neighbors and covering their combined ground area, but never exceeding the land it stands on. Zooming in brings more symbols, laid out proportionally.
- **Symbol size by scale**: nature and sea symbols have a true size in kilometers (diameter), which does not depend on the zoom level at which they were placed – by brush, marker or generator. E.g. mountains ~140 km, glacier ~160 km, forest ~80 km, hills ~90 km, swamp ~80 km, lake ~50 km, ship ~35 km. When a symbol is selected, the “Size, km” („Dydis, km“) field lets you change it. If a symbol would be smaller than a few pixels at this scale, the brush asks you to zoom in. Settlements and landmarks remain conventional signs (constant size on screen), as is usual in cartography.
- **Proportions are kept**: decorative symbols (forests, mountains, swamps, sea symbols) have a true size and scale together with the map; ones that are too small are not drawn. When placing, the editor checks whether the whole area of the symbol fits on land (sea symbols – in water); if not, the symbol is shrunk or not placed. Oversized symbols placed earlier are shrunk automatically once.

- Brush and generated symbols grow more slowly than the map when zooming in, and do not shrink to dots when zooming out: only those that do not overlap each other are kept on screen, but every mass keeps at least one symbol.
- Single symbols disappear by importance: villages first, then towns, then cities; the capital is always visible. The capital and cities are drawn larger than villages.

## Saving, export, import

- **Versions** (the **“Versions”** („Versijos“) section): **“Save version”** („Išsaugoti versiją“) saves the whole map with date, time and number (v1, v2…); in the list a version can be restored, downloaded or deleted. A version is saved automatically before “Regenerate all flora”, **“Reset”** („Iš naujo“) and restoring.

- Changes are saved in the browser's `localStorage`, with a backup copy in IndexedDB. If the map is too large for `localStorage`, it is saved to and restored from IndexedDB.
- **File on your computer** (the **“File on computer”** („Failas kompiuteryje“) section): **“Save to file…”** („Išsaugoti į failą…“) – you choose a file, and every change is also written to it, so your work is not lost if the browser data is cleared. **“Open file…”** („Atidaryti failą…“) loads a project from a file and keeps writing to it. After a page reload the browser may ask for permission – click **“Continue saving”** („Tęsti įrašymą“). Automatic saving works in Chrome and Edge; in Firefox and Safari the file is downloaded and opened manually.
- **Export**: project (JSON), GeoJSON (globe longitude/latitude), Leaflet `data.json` format, cities as SQLite (.sql), SVG; **PNG** – image of the current view; **PDF** – see [PDF for printing](#pdf-for-printing); **4K WebP** – see [4K maps](#4k-maps-webp).
- **Import**: project JSON, GeoJSON, Leaflet `data.json`.

## 4K maps (WebP)

The whole world and zoom levels – each frame is **3840×2160 WebP**, in the world (equirectangular, lon/lat) projection.

| Level | Frame width | 1 px ≈ | What |
|---|---|---|---|
| L0 | 360° | 13.6 km | whole world |
| L1 | 180° | 6.8 km | four quarters (2×2) |
| L2 | 90° | 3.4 km | 4×4 frames that contain land |
| L3 | 45° | 1.7 km | a chosen place (e.g. Eruskul) |
| L4 | 22.5° | 0.85 km | even closer |
| scan | sheet projection | 2880×3840 | the hand-drawn Caldrith map (scan area) in medieval style |

**In the editor** (the **“4K maps (WebP)”** („4K žemėlapiai (WebP)“) section), with your current map:
- **“Whole world 4K”** („Visas pasaulis 4K“) – the first level.
- “2×2” next to any frame – four parts twice as close (the next level); this way you can zoom into any place as many times as needed.
- **“This place 4K”** („Ši vieta 4K“) – what you currently see on screen (in any view), with your own title.
- Frames are stored in the browser (IndexedDB); clicking a thumbnail shows the place on the map; “↓” – a single file, **“Download all (ZIP)”** („Atsisiųsti visus (ZIP)“) – all frames and `manifest.json` (center, bounds in degrees, km/px, parent frame).
- Safari cannot yet encode WebP – there the frame is saved as PNG.

**In the repository** – [`maps/4k/`](maps/4k/): frames L0–L4 and the scan area (after “Regenerate everything”: relief, rivers, nature, settlements, roads, currents), in medieval parchment style, plus `manifest.json`. To re-render:

```bash
python3 tools/serve.py &
node tools/render_4k.js http://localhost:31101/ maps/4k
```

Additional places are added to `maps/4k/plan.json` (`name`, `lon`, `lat`, `span` – frame width in degrees).

![4K world](maps/4k/L0_pasaulis.webp)

![Caldrith scan area in medieval style](maps/4k/L3_caldrith_skenas.webp)

## Sidebar and renaming

- **Every sidebar section** (Layers, Symbols, Selected object, Cartography and others) can be collapsed and expanded by clicking its header. With **Shift**, all sections are collapsed or expanded. The keyboard works too (Enter / Space). The state is remembered in the browser.
- **Names save themselves** when you finish typing – no Enter or button needed. This applies to:
  - the **“Title”** („Pavadinimas“) field in the **“Selected object”** („Pažymėtas objektas“) section;
  - the layer name;
  - the city description window (**“Cancel”** („Atšaukti“) reverts the changes);
  - the translation and map name lists.
- **The name of a city or other label can be edited directly on the map:** double-click the name and type. It is saved automatically; Enter – finish, Esc – cancel. When another language is selected, the translation for that language is saved.

## PDF for printing

The **“PDF”** button in the top bar (in the “Files” group) saves the current view as a print-ready PDF. Clicking it shows the paper sizes **A4, A3, A2, A1, A0** (the last choice is highlighted).

- **Print resolution:** the view is redrawn at a higher resolution (~280 dpi) – the long side is ~3300 px on A4, ~4700 px on A3, ~6600 px on A2, ~9300 px on A1 and ~13,200 px on A0. Before drawing, the editor checks how large an image the browser can create (Safari ~16 Mpx, Chrome more); if less, the resolution is reduced and you are told so. A0 takes about 8 s in Chrome.
- **Page:**
  - 10 mm margins;
  - landscape or portrait is chosen from the shape of the view;
  - proportions are kept.
- **What goes into the PDF:** what you see on screen: cartouche, compass, legend, scale bar and the overview inset.
- **Town plan and surroundings:** their window has its own **“PDF”** button. Only the sheet itself goes into the PDF, without the background around it. File names: `miestas_<name>_A4.pdf` and `apylinkes_<name>_A3.pdf`.
- The PDF is created in the browser itself (A4 in about 1 s); no extra software is needed.

![PDF on an A4 page](docs/screenshots/135_pdf_a4.webp)

## Website (move to your own site)

The editor is a static site, so it can be uploaded to any web hosting: cPanel or FTP, Netlify, Cloudflare Pages, GitHub Pages, or your own nginx. No server code or database is needed. Full instructions: [WEB.md](WEB.md).

- **Website package:**
  - in the editor, “Server (Linux)” → **“⬇ For website (ZIP)”**, which includes your current map;
  - on GitHub, *Actions → dist → Artifacts* → `caldrith-web-<version>.zip`;
  - locally, `python3 tools/make_dist.py --web`.

  The package has `index.html` at the root, plus `favicon.svg` and `apple-touch-icon.png` (the compass rose), `icons/`, `maps/4k/`, `.htaccess` (Apache), `_headers` (Netlify / Cloudflare), `nginx-caldrith.conf` and `embed-example.html`.
- **Upload:** put the whole content into `public_html/` or into a subfolder (all paths are relative).
- **URL parameters:**
  - `?lang=en` (`lt`, `en`, `pl`, `ja`, `de`, `fr`) – language;
  - `?view=world` (`flat`, `world`, `globe`) – view;
  - `?embed=1` – view-only mode: no sidebar and no editing tools, but views, language, PNG, PDF, town plans and surroundings still work.
- **Embed in another page:**

```html
<iframe src="https://your-domain.com/map/index.html?embed=1&lang=en" style="width:100%;height:80vh;border:0" title="Caldrith map" loading="lazy" allowfullscreen></iframe>
```

![The map embedded in another page](docs/screenshots/131_embed.webp)

Each visitor's edits stay in their own browser; everyone starts from the map built into `index.html`. For a shared map that everyone sees and edits, use the server package (see [Shared map](#shared-map)).

## Linux server (ZIP)

The editor can be run on your own Linux server. All you need is **Python 3**; the port is **31101**. Detailed instructions – [SERVER.md](SERVER.md).

**Where to get the ZIP:**
- **From the editor** – the **“Server (Linux)”** („Serveris (Linux)“) section → **⬇ Server package (ZIP)** („⬇ Serverio paketas (ZIP)“). The package contains the editor with **your current map** as the initial one, the icons, the server and the installation files. If you check **“Include 4K maps from this browser”** („Įdėti 4K žemėlapius iš šios naršyklės“), your 4K frames are added too.
- **From GitHub** – after every change on the `main` branch, GitHub Actions (“dist”) builds `caldrith-planet-<versija>.zip` (with `maps/4k`, ~17 MB) and `-lite.zip` (without them, ~3 MB). Both are under *Actions → dist →* the latest run *→ Artifacts → caldrith-planet-server*. GitHub keeps them for 90 days. When a Release is created, the ZIPs are attached to it automatically – this is a permanent download link.
- **A release in one click:** *Actions → “Sukurti laidą” → Run workflow*. The version and notes come from the top section of `CHANGELOG.md`; it creates the tag `vX.Y.Z` on `main`, the release and three ZIPs (server, lite, website). If that version already exists, the workflow stops – bump the version in `CHANGELOG.md` first.
- **Locally:** `python3 tools/make_dist.py` (or `--no-maps`) → `dist/`.

**Run:**

```bash
unzip caldrith-planet-*.zip && cd caldrith-planet
```

```bash
python3 tools/serve.py --host 0.0.0.0
```

**Always-on service (systemd, `/opt/caldrith`):**

```bash
sudo sh deploy/install.sh
```

**Updating to a new version:** unpack the new package over the old one; Docker – `docker build -t caldrith .`, then `docker stop caldrith && docker rm caldrith` and the same `docker run …` (the shared map in the volume is kept); systemd – run `sudo sh deploy/install.sh` again. Until you do, the server keeps running the old version. Details (in Lithuanian): [SERVER.md](SERVER.md#4-atnaujinti-į-naują-versiją).

**Backups and restore.** In the editor – “⭳ Download a backup” (the whole map as one file that you can load into your own server). `python3 tools/backup.py` backs up the shared map to `backups/` (JSON) or `--sqlite backups/caldrith.db` (SQLite); with `--git` it goes straight to GitHub. `sudo sh deploy/install-backup.sh` installs a daily backup (systemd timer); if the server is reachable from the internet, the GitHub workflow “Atsarginė kopija” can also back it up into `backups/` (set `CALDRITH_URL`). To restore into the server database use `tools/restore.py` (through the API with the key, or straight into the data folder / Docker volume). Details (in Lithuanian): [BACKUP.md](BACKUP.md).

**Docker:**

```bash
docker build -t caldrith . && docker run -d --restart unless-stopped -p 31101:31101 -v caldrith-data:/data -e CALDRITH_TOKEN=your-key caldrith
```

### Shared map

The server keeps **one shared map** that everyone who opens the editor sees and edits. Section **“Shared map (server)”** („Bendras žemėlapis (serveris)“):

- **“⭳ Load from server”** – get the shared map (your current map is saved as a version first);
- **“⭱ Save to server”** – save yours; needs the **key**;
- **“Sync automatically”** – your edits are saved after a 2.5 s pause, others’ edits arrive every 15 s;
- if someone saved a newer version, nothing is overwritten: **“Load newer”** or **“Overwrite with mine”**;
- in a new browser and in view-only mode (`?embed=1`) the shared map loads automatically;
- the server keeps the last 30 versions (`history/`).

`install.sh` creates the key itself (`/etc/caldrith.env`) and shows it after installing. With Docker or by hand, use `CALDRITH_TOKEN=your-key`. Without a key the shared map is read-only. Data: `/var/lib/caldrith` (systemd), `/data` (Docker) or `data_shared/`. Details (in Lithuanian): [SERVER.md](SERVER.md#bendras-žemėlapis).

![Shared map](docs/screenshots/132_shared.webp)

Static hosting (website package, GitHub Pages, the artifact) has no shared map – there each visitor's edits stay in their own browser. For a public address with HTTPS, put the server behind nginx or Caddy: the key is sent with every save.

## Languages and texts

The editor is available in **Lithuanian, English, Polish, Japanese, German and French**. Choose the language in the top bar; the default is Lithuanian.

In the **“Languages and texts”** („Kalbos ir tekstai“) section you can:
- **rewrite any text** in any language, including Lithuanian: in the **“Interface texts”** („Sąsajos tekstai“) list the Lithuanian source is shown on the left and the current text in the field. Search helps you find the one you need;
- **map labels change together with the language**:
  - descriptive names are translated („Paslėptas lobis“ → “Hidden Treasure”);
  - seas and bays are translated in full („MILTOS JŪRA“ → “MILTA SEA”, “ミルタ海”);
  - region and city names are written in katakana in Japanese;
  - current names are composed according to the language (“Warm Britalija Current”);
  - ready-made translations – `i18n/names.json` (126 names);
  - you can enter your own translation in the **“Map names”** („Žemėlapio pavadinimai“) section, or simply rename the object while another language is selected – the Lithuanian original is kept;
- **add a new language**: enter a code (e.g. `es`) and a name, choose which language to copy from, and translate in the list;
- **export and import** a language file (JSON: `code`, `name`, `dict`, `names`), so that you can move a translation or give it to someone else.

Changes are saved in this browser (`localStorage`, key `engarde_i18n`), separately from the map, so they survive editor updates.

Translations in the repository – `i18n/<kalba>.json`. The key is the Lithuanian text; `i18n/keys.json` is the list of all texts (961), `i18n/names.json` – the map names. `build.py` embeds the translations into `app/index.html`. What is drawn on the map is translated too: the legend, the projection description, the coordinate letters (Š/P/R/V → N/S/E/W, etc.).

| English | Japanese |
|---|---|
| ![English](docs/screenshots/126_names_en.webp) | ![日本語](docs/screenshots/127_names_ja.webp) |

## Project structure

```
app/
  index.html            compiled editor (single file)
  app_template.html     editor source (data is inserted into it)
  favicon.svg           browser icon (compass rose), also embedded in index.html
  apple-touch-icon.png  icon for a phone home screen
  icons/
    atlas.webp          environment icon atlas
    city_atlas.webp     city icon atlas
    manifest.json       icon list: kind, season, position in the atlas
    aplinka/*.webp      153 individual environment icons
    miestai/*.webp      267 individual city icons (_v summer, _r autumn, _z winter)
tools/
  vectorize.py          scan -> vectors (coastlines, lakes, lines)
  build.py              vectors + names + data.json -> app/index.html
  slice_icons.py        icon sheet slicing, background removal, webp
  make_atlas.py         assigns environment icons to kinds and builds the atlas
  make_city_atlas.py    links city icon seasons and builds the atlas
  map_gen.py            original Leaflet map generator (original)
  px_to_osm.py          pixels -> GeoJSON / OSM (original)
  cities_to_sqlite.py   city descriptions from project JSON -> SQLite database
  render_4k.js          4K WebP frames of the world and zoom levels (Playwright)
  scan_features.py      scan -> rivers, lakes, mountains, borders, cities (data/scan_features.json)
  name_crops.py         clippings of the scan's cities for the name check (app/icons/scan_names.webp, data/scan_names.json)
  serve.py              server: editor, /maps/ and the shared map API (/api/map), port 31101
  make_dist.py          ZIP packages: Linux server (dist/), --web for a website
data/
  world_data.json       vectorized world (coastlines, lakes, lines)
  data.json             initial points and zones (Leaflet export)
  scan_features.json    from the scan: rivers, lakes, mountain density, borders, 70 cities
  engarde_world.geojson whole world as GeoJSON (globe coordinates)
  engarde_world.svg     whole world as SVG
  engarde_points.*      initial points as GeoJSON / OSM (originals)
deploy/
  install.sh            installs into /opt/caldrith as a systemd service
  caldrith.service      systemd service (port 31101; shared map in /var/lib/caldrith)
  web/                  for a website: .htaccess, _headers, nginx-caldrith.conf, embed-example.html
Dockerfile              Docker image (shared map in the /data volume)
SERVER.md               running on a Linux server, shared map
WEB.md                  moving to a website (FTP, Netlify, Cloudflare, nginx), embedding in another page
i18n/
  <kalba>.json          translations (en, pl, ja, de, fr); key = Lithuanian text
  keys.json             list of all interface texts
maps/
  4k/                   4K WebP maps: world and zoom levels L0–L4, manifest.json, plan.json
docs/
  screenshots/          all screenshots taken during development (webp) with descriptions
source/
  caldrith_scan_2000px.jpg   copy of the scanned map (2000 px)
  caldrith_scan_center_hi.webp hand-drawn central part at higher resolution (1429×2000)
  icon_sheets/*.webp         original icon sheets
  leaflet_index_original.html original Leaflet map
```

## Rebuilding from sources

You need Python 3 with `numpy`, `scipy`, `opencv-python-headless`, `scikit-image`, `Pillow`, `shapely`.

```bash
pip install numpy scipy opencv-python-headless scikit-image pillow shapely
```

1. Vectorize the scan (the higher the resolution, the better):

```bash
python3 tools/vectorize.py source/caldrith_scan_2000px.jpg data/world_data.json
```

2. Slice the icon sheets and assemble the atlases:

```bash
python3 tools/slice_icons.py source/icon_sheets/aplinka_1.webp source/icon_sheets/aplinka_2.webp --out /tmp/aplinka
```

```bash
python3 tools/make_atlas.py /tmp/aplinka/manifest.json app/icons
```

For the city sheets, `make_city_atlas.py` uses four sliced folders (summer, autumn, winter, summer 2). Automatic slicing blurred the winter sheet together, so it was sliced along the row boundaries – see `CHANGELOG.md` (in Lithuanian).

3. Extract the content of the hand-drawn scan: rivers, lakes, mountains, borders and cities. The city names are listed in the tool (`CITIES`):

```bash
python3 tools/scan_features.py source/caldrith_scan_center_hi.webp data/scan_features.json
```

4. Build the editor. `build.py` also takes `data/scan_features.json` and the translations from `i18n/*.json`:

```bash
cd app && python3 ../tools/build.py ../data/world_data.json ../data/data.json
```

5. Optionally, re-render the 4K maps (with `tools/serve.py` running):

```bash
node tools/render_4k.js http://localhost:31101/ maps/4k
```

## Tests

Tools (Python; 13 tests, including the server API, backup and restore):

```bash
python3 -m pytest tests
```

Editor in the browser (Playwright; 122 checks: the three views, phone and two-finger zoom, import and export, old saves, versions, 20 000 symbols, saving when `localStorage` is full, states across the 180° meridian and the pole, SVG with drawings, moving the sheet center, saving to and opening from a file, cities on the coast and on a river, 4K WebP world, 2×2 zoom and ZIP, “Regenerate everything” and “Clear”, rivers based on relief, medieval parchment, scan rivers, cities and mountains, painted cartography and levels of detail, symbol sizes, proportions and label collisions at all scales, languages, rewriting texts and a new language, server package (ZIP), map labels in other languages, collapsible sections, saving while typing and renaming on the map, surroundings map, website package and URL parameters, shared map on the server, road search around obstacles, PDF for printing, journey planning, Ctrl+ zoom, sidebar and full screen, terra incognita, town plan editing, state borders along the coast, events and timeline, favicon, city name check, hex data, the prompt to edit the town plan, plan surroundings, season and weather, variants):

```bash
python3 tools/serve.py
```

```bash
node tests/e2e/check.js http://localhost:31101/
```

In another browser: `BROWSER=firefox` or `BROWSER=webkit` before the command. GitHub Actions runs all three browsers and also checks that `app/index.html` matches `app_template.html` (rebuilt with `build.py`).

**Security.** CodeQL (`.github/workflows/codeql.yml`, the extended security suite) scans the JavaScript, Python and GitHub Actions code after every change and weekly (*Security → Code scanning*); the workflows' `GITHUB_TOKEN` permissions are limited to what is needed. Pull requests are also checked by GitHub AI Scan; the alerts it found (XSS, a race condition and resource limits in the server) were fixed in 1.30.1. The editor writes all outside data (imported or from the shared map) as text or escaped, and the server handles up to 32 requests at a time with a 30 s timeout. How to report a vulnerability and what the server protects – [SECURITY.md](SECURITY.md) (in Lithuanian).

## Data format

Editor state (project JSON):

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

- Coordinates are pixels of the original image, 14 736 px wide, with `y` pointing down.
- `t`: `poly`, `line`, `pt` (symbol), `text` (label).
- Symbol: `ic` = `sym:<rūšis>` (kind) or `sym:img_<ikona>` (icon); `u` – brush symbol size in map units, `r` – thinning rank, `v` – drawing variant, `g` – stroke group (`auto` – generated, `scan` – from the scan).
- `tr` – custom name translations per language, e.g. `{"en": "MILTA SEA"}`; if missing, taken from `i18n/names.json`.
- `carto.paint` – painted cartography; `carto.fstyle` – `med` (medieval parchment) or `plain`; `carto.pseed` – relief seed.
- `mtns` – scan mountain density points `[x, y, tankis]` (density); `scanbox` – bounds of the hand-drawn scan in sheet coordinates.
- Language changes are stored separately from the map (`localStorage`, key `engarde_i18n`): `{ "lang": "en", "over": { "en": { "Pasaulis": "Planet" } }, "custom": { "es": { "name": "Español", "dict": { … } } } }`.

## Known limitations

- The scan content was recognized automatically. Some rivers break off at lettering, and Lake Avorov could not be recognized. The old fragmented lines are hidden but remain in the layer list.
- The names and the 70 city names were read from the scan by hand (`tools/scan_features.py`, `CITIES`), so some may be inaccurate.
- The translations were made by AI and have not been reviewed by a human. Some sentences are assembled from parts, so the word order is unnatural in places; this can be fixed in the “Languages and texts” section.
- The painted map renders more slowly than icons (~0.1 s per frame on a server without a GPU).
- Data is stored in the browser and (optionally) in a file on your computer; a shared map that everyone sees and edits works only with the server (`tools/serve.py`), not on static hosting. Simultaneous edits are not merged – a later save detects the conflict.
- The season applies to the whole map.

What is planned – `ROADMAP.md` (in Lithuanian); what has been done – `CHANGELOG.md` (in Lithuanian).

## License

Code – MIT (see `LICENSE`). The map, names and icon sheets belong to the project author.
