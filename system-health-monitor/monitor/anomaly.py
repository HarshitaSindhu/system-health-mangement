# monitor/anomaly.py

from config import CPU_THRESHOLD, RAM_THRESHOLD, DISK_THRESHOLD, RISK_LEVELS
from monitor import metrics
from utils.logger import log_warning


def classify_risk(value, threshold):
    if value <= threshold * 0.5:
        return RISK_LEVELS[0]  # Low
    elif value <= threshold * 0.8:
        return RISK_LEVELS[1]  # Medium
    elif value <= threshold:
        return RISK_LEVELS[2]  # High
    else:
        return RISK_LEVELS[3]  # Critical


def check_system():
    cpu = metrics.get_cpu_usage()
    ram = metrics.get_ram_usage()
    disk = metrics.get_disk_usage()

    cpu_risk = classify_risk(cpu, CPU_THRESHOLD)
    ram_risk = classify_risk(ram, RAM_THRESHOLD)
    disk_risk = classify_risk(disk, DISK_THRESHOLD)

    if cpu_risk in ["High", "Critical"]:
        log_warning(f"CPU Risk: {cpu_risk} ({cpu}%)")
    if ram_risk in ["High", "Critical"]:
        log_warning(f"RAM Risk: {ram_risk} ({ram}%)")
    if disk_risk in ["High", "Critical"]:
        log_warning(f"Disk Risk: {disk_risk} ({disk}%)")

    return {
        "CPU": {"value": cpu, "risk": cpu_risk},
        "RAM": {"value": ram, "risk": ram_risk},
        "Disk": {"value": disk, "risk": disk_risk}
    }


# Test
if __name__ == "__main__":
    status = check_system()
    print(status)
