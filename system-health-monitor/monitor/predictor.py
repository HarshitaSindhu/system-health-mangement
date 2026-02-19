# monitor/predictor.py

from config import MAX_HISTORY, CPU_THRESHOLD, RAM_THRESHOLD, DISK_THRESHOLD, RISK_LEVELS
from monitor import metrics
from utils.logger import log_warning

THRESHOLDS = {"CPU": CPU_THRESHOLD, "RAM": RAM_THRESHOLD, "Disk": DISK_THRESHOLD}

history = {"CPU": [], "RAM": [], "Disk": []}

def update_history():
    cpu = metrics.get_cpu_usage()
    ram = metrics.get_ram_usage()
    disk = metrics.get_disk_usage()

    history["CPU"].append(cpu)
    history["RAM"].append(ram)
    history["Disk"].append(disk)

    for key in history:
        if len(history[key]) > MAX_HISTORY:
            history[key].pop(0)

    return cpu, ram, disk

def predict_risk():
    predictions = {}
    for key in history:
        if not history[key]:
            predictions[key] = {"average": "No Data", "predicted_risk": "No Data"}
            continue
        avg = sum(history[key]) / len(history[key])
        threshold = THRESHOLDS[key]

        if avg <= 0.5 * threshold:
            risk = RISK_LEVELS[0]
        elif avg <= 0.8 * threshold:
            risk = RISK_LEVELS[1]
        elif avg <= threshold:
            risk = RISK_LEVELS[2]
        else:
            risk = RISK_LEVELS[3]

        predictions[key] = {"average": avg, "predicted_risk": risk}

        if risk in ["High", "Critical"]:
            log_warning(f"Predicted {key} risk: {risk} (avg={avg:.2f}%)")
    return predictions

# Test
if __name__ == "__main__":
    for _ in range(5):
        update_history()
    print(predict_risk())
