# main.py

from monitor import predictor, reporter

# Collect 5 samples first (simulate monitoring)
for _ in range(5):
    predictor.update_history()

# Generate final CSV report
report = reporter.generate_report_csv()
print("System Health Monitoring Report generated successfully!")
