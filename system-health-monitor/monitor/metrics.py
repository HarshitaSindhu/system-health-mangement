# monitor/metrics.py

import psutil
from utils.logger import log_info

def get_cpu_usage():
    cpu = psutil.cpu_percent(interval=1)
    log_info(f"CPU Usage: {cpu}%")
    return cpu

def get_ram_usage():
    ram = psutil.virtual_memory().percent
    log_info(f"RAM Usage: {ram}%")
    return ram

def get_disk_usage():
    # Use C: drive for Windows
    disk = psutil.disk_usage('C:\\').percent
    log_info(f"Disk Usage: {disk}%")
    return disk

def get_network_usage():
    net_io = psutil.net_io_counters()
    sent = net_io.bytes_sent
    recv = net_io.bytes_recv
    log_info(f"Network Sent: {sent}, Received: {recv}")
    return sent, recv

# Test
if __name__ == "__main__":
    print("CPU:", get_cpu_usage())
    print("RAM:", get_ram_usage())
    print("Disk:", get_disk_usage())
    sent, recv = get_network_usage()
    print(f"Network - Sent: {sent}, Received: {recv}")
