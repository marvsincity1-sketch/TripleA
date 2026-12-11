import psutil
import platform
import socket
import os
import html
from datetime import datetime

#general information
timestamp = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
print(timestamp)


#system information
hostname = socket.gethostname()
print(hostname)

os_info = platform.system() + " " + platform.release()

print(os_info)

boot_time = psutil.boot_time()
boot_time = datetime.fromtimestamp(boot_time)

print(boot_time)

uptime_delta = datetime.now() - boot_time

uptime_seconds = int(uptime_delta.total_seconds())

days = uptime_seconds // 86400
hours = (uptime_seconds % 86400) // 3600
minutes = (uptime_seconds % 3600) // 60

uptime = f"{days}j {hours}h {minutes}m"

print(uptime)

users_count = len(psutil.users())
print(users_count)

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

s.connect(("8.8.8.8", 80))

ip_address = s.getsockname()[0]

s.close()
print(ip_address)


#cpu information
cpu_cores = psutil.cpu_count(logical=True)
print(f"{cpu_cores} cores")

cpu_freq_info = psutil.cpu_freq()
cpu_freq = round(cpu_freq_info.current) if cpu_freq_info else 0
print(f"{cpu_freq} MHz")

cpu_usage = psutil.cpu_percent(interval=1)
print(f"{cpu_usage}%")


#cpu bonus information - cpu color
cpu_color = (
    "#28a745" if cpu_usage < 50
    else "#fd7e14" if cpu_usage < 80
    else "#dc3545"
)


#cpu cores usage
cpu_cores_usage = psutil.cpu_percent(percpu=True, interval=1)

cpu_cores_list = ""

for index, usage in enumerate(cpu_cores_usage):
    cpu_cores_list += (
        f'<div class="core-item">'
        f'<span>Core {index + 1}: {usage:.1f}%</span>'
        f'<div class="core-bar">'
        f'<div style="width: {usage:.1f}%"></div>'
        f'</div>'
        f'</div>'
    )


#memory information
ram = psutil.virtual_memory()

ram_used = ram.used / (1024 ** 3)
print(f"{ram_used:.2f} GB")

ram_total = ram.total / (1024 ** 3)
print(f"{ram_total:.2f} GB")

ram_percent = ram.percent
print(f"{ram_percent}%")

#ram color
ram_color = (
    "#28a745" if ram_percent < 50
    else "#fd7e14" if ram_percent < 80
    else "#dc3545"
)


#disk information
disk = psutil.disk_usage(os.path.abspath(os.sep))

disk_used = disk.used / (1024 ** 3)
print(f"{disk_used:.2f} GB")

disk_total = disk.total / (1024 ** 3)
print(f"{disk_total:.2f} GB")

disk_percent = disk.percent
print(f"{disk_percent}%")


#disk color
disk_color = (
    "#28a745" if disk_percent < 50
    else "#fd7e14" if disk_percent < 80
    else "#dc3545"
)


#load average
load_1, load_5, load_15 = psutil.getloadavg()

load_1 = round(load_1, 2)
load_5 = round(load_5, 2)
load_15 = round(load_15, 2)

print(f"Load Average: {load_1} / {load_5} / {load_15}")


#process information
processes = []

for process in psutil.process_iter(
    ['pid', 'name', 'cpu_percent', 'memory_percent']
):
    try:
        info = process.info

        cpu = info['cpu_percent']
        memory = info['memory_percent']

        processes.append({
            'pid': info['pid'],
            'name': info['name'] or "Unknown",
            'cpu': cpu if cpu is not None else 0,
            'memory': memory if memory is not None else 0
        })

    except (psutil.NoSuchProcess, psutil.AccessDenied):
        continue


# Select the 3 processes using the most memory
top_processes = sorted(
    processes,
    key=lambda process: process['memory'],
    reverse=True
)[:3]


# Generate HTML rows
top_processes_rows = ""

for process in top_processes:
    top_processes_rows += (
        f"<tr>"
        f"<td>{process['name']}</td>"
        f"<td>{process['cpu']:.1f}%</td>"
        f"<td>{process['memory']:.2f}%</td>"
        f"</tr>\n"
    )
print("TOP PROCESSES HTML:")
print(top_processes_rows)


#file information
analyzed_folder = os.path.expanduser("~")

total_files = 0

extensions = {}
biggest_files = []

for root, directories, files in os.walk(analyzed_folder):

    for filename in files:

        file_path = os.path.join(root, filename)

        try:
            file_size = os.path.getsize(file_path)
        except OSError:
            continue

        total_files += 1

        #get file extension

        extension = os.path.splitext(filename)[1].lower()

        if not extension:
            extension = "No extension"

        #count extensions

        if extension not in extensions:
            extensions[extension] = {
                'count': 0,
                'size': 0
            }

        extensions[extension]['count'] += 1
        extensions[extension]['size'] += file_size

        #store file sizes

        biggest_files.append((filename, file_size))


#generate extension table rows
extensions_rows = ""

top_extensions = sorted(
    extensions.items(),
    key=lambda item: item[1]['count'],
    reverse=True
)[:12]

for extension, info in top_extensions:

    percentage = (
        info['count'] / total_files * 100
        if total_files > 0 else 0
    )

    size_gb = info['size'] / (1024 ** 3)

    extensions_rows += (
        f"<tr>"
        f"<td>{html.escape(extension)}</td>"
        f"<td>{info['count']}</td>"
        f"<td>{percentage:.1f}%</td>"
        f"<td>{size_gb:.2f} Go</td>"
        f"</tr>\n"
    )


#generate biggest files list

biggest_files_list = ""

top_biggest_files = sorted(
    biggest_files,
    key=lambda file: file[1],
    reverse=True
)[:3]

for filename, file_size in top_biggest_files:

    size_mb = file_size / (1024 ** 2)

    biggest_files_list += (
        f"<li>{html.escape(filename)} — {size_mb:.2f} Mo</li>\n"
    )


print("Analyzed folder:", analyzed_folder)
print("Total files:", total_files)
print("FILE EXTENSIONS:")
print(extensions_rows)
print("BIGGEST FILES:")
print(biggest_files_list)


#HTML GENERATION
data = {
    "timestamp": timestamp,

    # System information
    "hostname": hostname,
    "os_info": os_info,
    "boot_time": boot_time,
    "uptime": uptime,
    "users_count": users_count,
    "ip_address": ip_address,

    # CPU information
    "cpu_cores": cpu_cores,
    "cpu_freq": cpu_freq,
    "cpu_usage": cpu_usage,
    "cpu_color": cpu_color,
    "cpu_cores_list": cpu_cores_list,

    # Memory information
    "ram_used": round(ram_used, 2),
    "ram_total": round(ram_total, 2),
    "ram_percent": ram_percent,
    "ram_color": ram_color,

    # Disk information
    "disk_used": round(disk_used, 2),
    "disk_total": round(disk_total, 2),
    "disk_percent": disk_percent,
    "disk_color": disk_color,

    # Load average
    "load_1": load_1,
    "load_5": load_5,
    "load_15": load_15,

    # Process information
    "top_processes_rows": top_processes_rows,

    # File information
    "analyzed_folder": html.escape(analyzed_folder),
    "total_files": total_files,
    "extensions_rows": extensions_rows,
    "biggest_files_list": biggest_files_list
}


# Read HTML template
with open("template.html", "r", encoding="utf-8") as file:
    html_content = file.read()


# Replace HTML placeholders
for key, value in data.items():
    placeholder = "{{ " + key + " }}"
    html_content = html_content.replace(placeholder, str(value))


# Generate index.html
with open("index.html", "w", encoding="utf-8") as file:
    file.write(html_content)

print("Dashboard generated successfully!")
