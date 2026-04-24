import csv
import json
from datetime import datetime

def generate_dashboard(input_csv, output_html):
    devices = []
    summary = {"active": 0, "idle": 0, "offline": 0, "low_battery": 0}
    
    # 1. Read and Process CSV
    try:
        with open(input_csv, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Update Summary
                status = row['status'].lower()
                if status in summary:
                    summary[status] += 1
                
                # Calculate time since last seen
                last_seen_dt = datetime.strptime(row['last_seen'], '%Y-%m-%d %H:%M:%S')
                now = datetime.now()
                diff = now - last_seen_dt
                
                # Simple duration string
                hours = int(diff.total_seconds() // 3600)
                minutes = int((diff.total_seconds() % 3600) // 60)
                row['time_ago'] = f"{hours}h {minutes}m ago" if hours > 0 else f"{minutes}m ago"
                
                devices.append(row)
    except FileNotFoundError:
        print(f"Error: {input_csv} not found.")
        return

    # 2. HTML/JS Template (Note the double {{ }} for CSS and JS)
    html_template = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>SolidGPS Fleet Dashboard</title>
        <meta charset="utf-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
        <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
        <style>
            body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; margin: 0; display: flex; flex-direction: column; height: 100vh; }}
            header {{ background: #1a1a1a; color: white; padding: 1rem; display: flex; justify-content: space-between; align-items: center; }}
            .container {{ display: flex; flex: 1; overflow: hidden; }}
            #map {{ flex: 2; height: 100%; }}
            #sidebar {{ flex: 1; overflow-y: auto; background: #f4f4f4; border-left: 1px solid #ddd; padding: 1rem; }}
            .summary-card {{ display: flex; gap: 10px; margin-bottom: 1rem; }}
            .badge {{ padding: 5px 10px; border-radius: 4px; font-size: 0.8rem; font-weight: bold; color: white; }}
            .active {{ background: #28a745; }} .idle {{ background: #ffc107; color: black; }} 
            .offline {{ background: #6c757d; }} .low_battery {{ background: #dc3545; }}
            .device-item {{ background: white; padding: 10px; margin-bottom: 8px; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); }}
            h2 {{ margin-top: 0; }}
        </style>
    </head>
    <body>
        <header>
            <h1>Fleet Dashboard</h1>
            <div class="summary-card">
                <span class="badge active">Active: {s_active}</span>
                <span class="badge idle">Idle: {s_idle}</span>
                <span class="badge offline">Offline: {s_offline}</span>
                <span class="badge low_battery">Low Battery: {s_low}</span>
            </div>
        </header>
        <div class="container">
            <div id="map"></div>
            <div id="sidebar">
                <h2>Device List</h2>
                <div id="device-list"></div>
            </div>
        </div>

        <script>
            const devices = {device_data};
            const map = L.map('map').setView([-25.2744, 133.7751], 4);

            L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png', {{
                attribution: '&copy; OpenStreetMap contributors'
            }}).addTo(map);

            const colors = {{
                'active': '#28a745',
                'idle': '#ffc107',
                'offline': '#6c757d',
                'low_battery': '#dc3545'
            }};

            const listContainer = document.getElementById('device-list');

            devices.forEach(d => {{
                const marker = L.circleMarker([d.lat, d.lon], {{
                    color: colors[d.status] || '#000',
                    fillColor: colors[d.status] || '#000',
                    fillOpacity: 0.8,
                    radius: 8
                }}).addTo(map);
                
                marker.bindPopup(`<b>${{d.name}}</b><br>Status: ${{d.status}}<br>Battery: ${{d.battery_pct}}%`);

                const item = document.createElement('div');
                item.className = 'device-item';
                item.innerHTML = `
                    <strong>${{d.name}}</strong> <small>(${{d.device_id}})</small><br>
                    <span class="badge ${{d.status}}">${{d.status}}</span> 
                    <span>🔋 ${{d.battery_pct}}%</span><br>
                    <small>Last seen: ${{d.time_ago}} in ${{d.location}}</small>
                `;
                listContainer.appendChild(item);
            }});
        </script>
    </body>
    </html>
    """
    # 3. Inject Data and Write File
    final_html = html_template.format(
        s_active=summary['active'],
        s_idle=summary['idle'],
        s_offline=summary['offline'],
        s_low=summary['low_battery'],
        device_data=json.dumps(devices)
    )

    with open(output_html, 'w', encoding='utf-8') as f:
        f.write(final_html)
    
    print(f"Success! {output_html} generated.")

if __name__ == "__main__":
    generate_dashboard('fleet_status.csv', 'fleet_dashboard.html')