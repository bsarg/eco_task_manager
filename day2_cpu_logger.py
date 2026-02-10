import time
import csv
from day1_cpu_monitor import get_cpu_usage, get_cpu_frequencies

with open("cpu_log.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Time", "CPU Usage (%)", "Avg Frequency (MHz)"])

    idle1, total1 = get_cpu_usage()

    for _ in range(10):
        time.sleep(1)
        idle2, total2 = get_cpu_usage()
        usage = 100 * (1 - ((idle2 - idle1) / (total2 - total1)))
        freqs = get_cpu_frequencies()
        avg = sum(freqs) / len(freqs) if freqs else 0

        writer.writerow([time.strftime("%H:%M:%S"), round(usage, 2), round(avg, 2)])
        idle1, total1 = idle2, total2

print("Data logged to cpu_log.csv")
