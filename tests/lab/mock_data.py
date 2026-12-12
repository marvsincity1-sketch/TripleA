from datetime import datetime
from pathlib import Path
import re

BASE = Path(__file__).resolve().parent

def couleur(valeur):
    if valeur < 50:
        return "#28a745"
    elif valeur < 80:
        return "#fd7e14"
    return "#dc3545"

scenarios = {
    "1": (15, 35, 40),
    "2": (65, 75, 79),
    "3": (95, 98, 99),
    "4": (49.9, 50, 50.1),
    "5": (79.9, 80, 80.1),
    "6": (0, 100, 100)
}
print("===== TRIPLE A - MOCK DATA =====")
print("1 - Fonctionnement normal")
print("2 - Avertissement")
print("3 - Situation critique")
print("4 - Transition vert / orange")
print("5 - Transition orange / rouge")
print("6 - Valeurs extremes")
choix = input("Votre choix : ")
if choix not in scenarios:
    raise SystemExit("Choix invalide.")
cpu, ram, disque = scenarios[choix]
data = {
    "timestamp": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
    "hostname": "SIMULATION-TRIPLE-A",
    "os_info": "Debian - Mock Data",
    "boot_time": "12/12/2026 08:00:00",
    "uptime": "0j 10h 30m",
    "users_count": 3,
    "ip_address": "192.0.2.10",
    "cpu_cores": 4,
    "cpu_freq": 3200,
    "cpu_usage": cpu,
    "cpu_color": couleur(cpu),
    "cpu_cores_list": "".join(
        f'<div class="core-item"><span>Core {i+1}: {cpu}%</span>'
        f'<div class="core-bar"><div style="width: {cpu}%"></div></div></div>'
        for i in range(4)
    ),
    "ram_used": round(16 * ram / 100, 2),
    "ram_total": 16,
    "ram_percent": ram,
    "ram_color": couleur(ram),
    "disk_used": round(500 * disque / 100, 2),
    "disk_total": 500,
    "disk_percent": disque,
    "disk_color": couleur(disque),
    "load_1": 1.25,
    "load_5": 0.85,
    "load_15": 0.50,
    "top_processes_rows": (
        "<tr><td>simulation_cpu</td><td>45%</td><td>12%</td></tr>"
        "<tr><td>simulation_ram</td><td>25%</td><td>10%</td></tr>"
        "<tr><td>simulation_web</td><td>10%</td><td>5%</td></tr>"
    ),
    "analyzed_folder": "/simulation",
    "total_files": 1000,
    "extensions_rows": (
        "<tr><td>.py</td><td>400</td><td>40%</td><td>0.5 Go</td></tr>"
        "<tr><td>.html</td><td>350</td><td>35%</td><td>0.2 Go</td></tr>"
        "<tr><td>.css</td><td>250</td><td>25%</td><td>0.1 Go</td></tr>"
    ),
    "biggest_files_list": (
        "<li>simulation.iso - 450 Mo</li>"
        "<li>simulation.zip - 250 Mo</li>"
        "<li>simulation.db - 100 Mo</li>"
    )
}
html_content = (BASE / "template.html").read_text(encoding="utf-8")
for key, value in data.items():
    html_content = html_content.replace("{{ " + key + " }}", str(value))
if re.search(r"\{\{\s*\w+\s*\}\}", html_content):
    raise SystemExit("Variables non remplacees : verifier le modele.")
(BASE / "mock_index.html").write_text(html_content, encoding="utf-8")
print("Dashboard de simulation genere !")
