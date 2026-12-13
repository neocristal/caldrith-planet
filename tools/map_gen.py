import os
import json
from PIL import Image

Image.MAX_IMAGE_PIXELS = None 

def generate_complete_system(image_path):
    if not os.path.exists(image_path):
        print(f"Klaida: {image_path} nerastas!")
        return
    
    with Image.open(image_path) as img:
        width, height = img.size

    if os.path.exists("data.json"):
        with open("data.json", "r", encoding="utf-8") as f:
            json_content = f.read()
    else:
        json_content = '{"locations": []}'

    html_template = '''
<!DOCTYPE html>
<html lang="lt">
<head>
    <title>EnGarde Master Tactical Map</title>
    <meta charset="utf-8">
    <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
    <style>
        body { margin: 0; padding: 0; background: #121212; color: #ccc; font-family: 'Segoe UI', sans-serif; }
        #map { height: 100vh; width: 100%; background: #1a1a1a; }
        
        .ui-panel {
            position: absolute; top: 10px; left: 10px; z-index: 1000;
            background: rgba(0,0,0,0.9); padding: 15px; border-radius: 8px; border: 1px solid #444; width: 280px;
            max-height: 90vh; overflow-y: auto;
        }
        
        h3 { margin: 0 0 10px 0; color: #f1c40f; text-transform: uppercase; font-size: 14px; }
        input, select, button { width: 100%; padding: 8px; margin-top: 5px; background: #333; border: 1px solid #555; color: white; border-radius: 4px; }
        button { cursor: pointer; font-weight: bold; }
        button:hover { background: #444; border-color: #f1c40f; }

        .coords-display { margin-top: 10px; font-family: monospace; color: #0f0; background: #000; padding: 5px; border-radius: 4px; text-align: center; }
        
        /* Hexagonų stilius */
        .hex-cell { stroke: rgba(0, 150, 255, 0.15); fill: none; pointer-events: visiblePainted; }
        .hex-cell:hover { stroke: rgba(255, 255, 0, 0.6); fill: rgba(255, 255, 0, 0.05); }

        /* Ašių koordinačių stilius */
        .axis-marker { color: #555; font-size: 10px; font-weight: bold; pointer-events: none; }
        
        .emoji-icon { font-size: 24px; filter: drop-shadow(0 0 2px black); }
    </style>
</head>
<body>
    <div class="ui-panel">
        <h3>Caldrith Master Map</h3>
        <input type="text" id="search" placeholder="Ieškoti..." onkeyup="searchMap()">
        
        <div id="coords" class="coords-display">X: 0 | Y: 0</div>
        <div id="hex-id" style="font-size:11px; text-align:center; color:#888; margin-top:2px;">Hex: - | -</div>

        <hr style="border:0; border-top:1px solid #444; margin:15px 0;">
        
        <button onclick="startDrawing()" id="drawBtn" style="background:#8e44ad;">🖊️ Piešti naują teritoriją</button>
        <input type="text" id="areaName" placeholder="Teritorijos pavadinimas">
        <select id="areaType">
            <option value="empire">Valstybė (Raudona)</option>
            <option value="wilds">Laukinė žemė (Žalia)</option>
            <option value="danger">Grėsmė (Oranžinė)</option>
        </select>
        <button onclick="saveArea()" style="background:#27ae60; margin-top:10px;">💾 Išsaugoti zoną</button>
        
        <button onclick="exportJSON()" style="background:#2980b9; margin-top:20px;">📥 Eksportuoti viską į JSON</button>
        <p style="font-size:9px; color:#666; margin-top:5px;">Zonos saugomos naršyklėje. Eksportuokite, kad neprarastumėte.</p>
    </div>

    <div id="map"></div>

    <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
    <script>
        const mapW = {{MAP_WIDTH}}, mapH = {{MAP_HEIGHT}};
        const mapData = {{MAP_DATA}};
        const hexSize = 50; 
        
        const map = L.map('map', {
            crs: L.CRS.Simple,
            minZoom: -3,
            maxZoom: 2,
            zoomControl: false
        });

        const bounds = [[0, 0], [mapH, mapW]];
        L.imageOverlay('{{IMAGE_PATH}}', bounds).addTo(map);
        map.fitBounds(bounds);

        // --- 1. KOORDINATĖS ŠONUOSE IR TINKLELIS ---
        function drawGridAndAxes() {
            const gridLayer = L.layerGroup().addTo(map);
            
            // Vertikalios linijos ir X skaičiai (apačioje)
            for (let x = 0; x <= mapW; x += 100) {
                L.polyline([[0, x], [mapH, x]], {color: 'rgba(255,255,255,0.05)', weight: 1}).addTo(gridLayer);
                L.marker([0, x], {
                    icon: L.divIcon({className: 'axis-marker', html: x, iconSize:[30,10]})
                }).addTo(gridLayer);
            }
            
            // Horizontalios linijos ir Y skaičiai (kairėje)
            for (let y = 0; y <= mapH; y += 100) {
                L.polyline([[y, 0], [y, mapW]], {color: 'rgba(255,255,255,0.05)', weight: 1}).addTo(gridLayer);
                L.marker([y, 0], {
                    icon: L.divIcon({className: 'axis-marker', html: y, iconSize:[30,10]})
                }).addTo(gridLayer);
            }
        }

        // --- 2. HEXAGONŲ TINKLAS ---
        function createHexGrid() {
            const hexLayer = L.layerGroup().addTo(map);
            const sqrt3 = Math.sqrt(3);
            const hexH = sqrt3 * hexSize;
            
            for (let r = 0; r < Math.ceil(mapH/hexH)+1; r++) {
                for (let q = 0; q < Math.ceil(mapW/(hexSize*1.5))+1; q++) {
                    let x = hexSize * 1.5 * q;
                    let y = hexH * (r + 0.5 * (q % 2));
                    
                    const pts = [];
                    for (let i=0; i<6; i++) {
                        let a = (Math.PI/3)*i;
                        pts.push([y + hexSize*Math.sin(a), x + hexSize*Math.cos(a)]);
                    }
                    
                    L.polygon(pts, {className: 'hex-cell'})
                        .addTo(hexLayer)
                        .on('click', function(e) {
                            document.getElementById('hex-id').innerHTML = `Hex: Q=${q} | R=${r}`;
                            L.DomEvent.stopPropagation(e);
                        });
                }
            }
        }

        // --- 3. TERITORIJŲ PIEŠIMAS ---
        let isDrawing = false, currentPoints = [];
        let tempLine = L.polyline([], {color: 'yellow', dashArray: '5, 5'}).addTo(map);
        let savedAreas = JSON.parse(localStorage.getItem('engarde_areas')) || [];

        function startDrawing() {
            isDrawing = true; currentPoints = [];
            tempLine.setLatLngs([]);
            document.getElementById('drawBtn').innerText = "📍 Dėkite taškus žemėlapyje...";
        }

        map.on('click', function(e) {
            if (isDrawing) {
                currentPoints.push([e.latlng.lat, e.latlng.lng]);
                tempLine.setLatLngs(currentPoints);
            }
            document.getElementById('coords').innerHTML = `X: ${Math.round(e.latlng.lng)} | Y: ${Math.round(e.latlng.lat)}`;
        });

        function saveArea() {
            if (currentPoints.length < 3) return;
            const name = document.getElementById('areaName').value || "Zona";
            const type = document.getElementById('areaType').value;
            const area = { name, type, points: currentPoints };
            savedAreas.push(area);
            localStorage.setItem('engarde_areas', JSON.stringify(savedAreas));
            renderArea(area);
            isDrawing = false; tempLine.setLatLngs([]);
            document.getElementById('drawBtn').innerText = "🖊️ Piešti naują teritoriją";
        }

        function renderArea(area) {
            const colors = { empire: '#e74c3c', wilds: '#2ecc71', danger: '#e67e22' };
            L.polygon(area.points, {color: colors[area.type], fillOpacity: 0.2}).addTo(map)
             .bindPopup(`<b>${area.name}</b>`);
        }

        // --- 4. PRADINIS UŽKROVIMAS ---
        drawGridAndAxes();
        createHexGrid();
        savedAreas.forEach(renderArea);
        
        let markers = [];
        mapData.locations.forEach(loc => {
            let m;
            if (loc.icon) {
                const icon = L.divIcon({ className: '', html: `<div class="emoji-icon">${loc.icon}</div>`, iconSize:[30,30] });
                m = L.marker([loc.y, loc.x], {icon: icon}).addTo(map);
            } else {
                m = L.circleMarker([loc.y, loc.x], {radius:7, color:loc.color, fillOpacity:1}).addTo(map);
            }
            m.bindPopup(`<b>${loc.name}</b><br>X: ${loc.x} Y: ${loc.y}`);
            m.searchName = loc.name.toLowerCase();
            markers.push(m);
        });

        function searchMap() {
            const v = document.getElementById('search').value.toLowerCase();
            markers.forEach(m => {
                if (v && m.searchName.includes(v)) { map.setView(m.getLatLng(), 0); m.openPopup(); }
            });
        }

        function exportJSON() {
            const exportData = { base_locations: mapData.locations, user_areas: savedAreas };
            const blob = new Blob([JSON.stringify(exportData, null, 2)], {type : 'application/json'});
            const url = URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url; a.download = 'world_data_export.json';
            a.click();
        }

    </script>
</body>
</html>
'''
    final_html = html_template.replace('{{MAP_WIDTH}}', str(width))
    final_html = final_html.replace('{{MAP_HEIGHT}}', str(height))
    final_html = final_html.replace('{{IMAGE_PATH}}', image_path)
    final_html = final_html.replace('{{MAP_DATA}}', json_content)

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(final_html)
    print("\n--- VISKAS ATSTATYTA IR ATNAUJINTA ---")
    print("1. Hex tinklas aktyvuotas.")
    print("2. Koordinatės X/Y matomos šonuose (kas 100 vnt).")
    print("3. Teritorijų piešimas veikia kartu su tinklu.")

generate_complete_system("en garde map_full_world.jpg")