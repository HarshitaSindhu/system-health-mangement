# config.py

# Thresholds
CPU_THRESHOLD = 85
RAM_THRESHOLD = 80
DISK_THRESHOLD = 90

# Paths
DB_PATH = "data/system.db"
LOG_PATH = "logs/system.log"
REPORT_PATH = "reports/system.csv"

# Sampling & History
SAMPLE_INTERVAL = 5
MAX_HISTORY = 30

# Risk Levels
RISK_LEVELS = ["LOW", "MEDIUM", "HIGH", "CRITICAL"]

# Email alert settings (optional)
EMAIL_ALERT_ENABLED = False
ALERT_RECEPIENT = "admin@example.com"

# CSV / Visualization
PLOT_SAVE_PATH = "data/plots/"
GRAPH_CPU_COLOR = "blue"
GRAPH_RAM_COLOR = "green"
GRAPH_DISK_COLOR = "red"

DATE_FORMAT = "%Y-%m-%d %H:%M:%S"
