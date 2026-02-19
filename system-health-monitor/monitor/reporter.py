# monitor/reporter.py

import csv
import os
from config import REPORT_PATH, RISK_LEVELS
from monitor import anomaly, predictor
from utils.logger import log_info, log_warning

os.makedirs(os.path.dirname(REPORT_PATH), exist_ok=True)

def generate_report_csv():
    system_status = anomaly.check_system()
    predicted_status = predictor.predict_risk()

    headers = ["Metric", "Current Value", "Current Risk", "Predicted Average", "Predicted Risk"]
    rows = []
    for key in system_status:
        row = [
            key,
            system_status[key]["value"],
            system_status[key]["risk"],
            predicted_status.get(key, {}).get("average", "No Data"),
            predicted_status.get(key, {}).get("predicted_risk", "No Data")
        ]
        rows.append(row)

    with open(REPORT_PATH, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)

    log_info("System health report generated in CSV format.")

    for key, row in zip(system_status.keys(), rows):
        if row[2] in ["High", "Critical"]:
            log_warning(f"{key} current risk: {row[2]} ({row[1]}%)")
        if row[4] in ["High", "Critical"]:
            log_warning(f"{key} predicted risk: {row[4]} (avg={row[3]}%)")

    return rows

# Test
if __name__ == "__main__":
    report = generate_report_csv()
    for r in report:
        print(r)
