import matplotlib.pyplot as plt
import csv

times = []
usages = []
freqs = []

with open("cpu_log.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        times.append(row['Time'])
        usages.append(float(row['CPU Usage (%)']))
        freqs.append(float(row['Avg Frequency (MHz)']))

plt.figure(figsize=(10, 5))

plt.subplot(2, 1, 1)
plt.plot(times, usages, marker='o')
plt.title("CPU Usage Over Time")
plt.ylabel("Usage (%)")

plt.subplot(2, 1, 2)
plt.plot(times, freqs, color='green', marker='x')
plt.title("Average CPU Frequency")
plt.ylabel("Frequency (MHz)")
plt.xlabel("Time")

plt.tight_layout()
plt.show()
