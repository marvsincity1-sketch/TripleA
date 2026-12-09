import psutil
import platform
import socket
import os
from datetime import datetime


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
cpu_cores = f"{psutil.cpu_count(logical=True)} cores"
print(cpu_cores)

cpu_freq = f"{psutil.cpu_freq().current:.0f} MHz"
print(cpu_freq)

cpu_usage = psutil.cpu_percent(interval=1)
print(f"{cpu_usage}%")


#memory information
ram = psutil.virtual_memory()

ram_used = ram.used / (1024 ** 3)
print(f"{ram_used:.2f} GB")

ram_total = ram.total / (1024 ** 3)
print(f"{ram_total:.2f} GB")

ram_percent = ram.percent
print(f"{ram_percent}%")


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


#general information
timestamp = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
print(timestamp)