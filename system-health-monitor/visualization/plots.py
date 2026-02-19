# visualization/plots.py

import matplotlib.pyplot as plt
from config import PLOT_SAVE_PATH, GRAPH_CPU_COLOR, GRAPH_RAM_COLOR, GRAPH_DISK_COLOR
import os

os.makedirs(PLOT_SAVE_PATH, exist_ok=True)

def plot_metrics(history):
    plt.figure(figsize=(10,5))
    if "CPU" in history:
        plt.plot(history["CPU"], color=GRAPH_CPU_COLOR, label="CPU")
    if "RAM" in history:
        plt.plot(history["RAM"], color=GRAPH_RAM_COLOR, label="RAM")
    if "Disk" in history:
        plt.plot(history["Disk"], color=GRAPH_DISK_COLOR, label="Disk")
    plt.xlabel("Sample")
    plt.ylabel("Usage (%)")
    plt.title("System Metrics History")
    plt.legend()
    plt.grid(True)
    plt.savefig(PLOT_SAVE_PATH + "metrics_plot.png")
    plt.close()
    print("Plot saved at", PLOT_SAVE_PATH + "metrics_plot.png")

# Test
if __name__ == "__main__":
    sample_history = {
        "CPU": [60, 65, 70, 75, 80],
        "RAM": [50, 55, 60, 62, 65],
        "Disk": [40, 45, 50, 55, 60]
    }
    plot_metrics(sample_history)
