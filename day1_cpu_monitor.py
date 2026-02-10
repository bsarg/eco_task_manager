import os
import time

def get_cpu_usage():
    with open("/proc/stat", "r") as f:
        first_line = f.readline()
        values = list(map(int, first_line.strip().split()[1:]))
        idle_time = values[3]
        total_time = sum(values)
        return idle_time, total_time

def get_cpu_frequencies():
    freqs = []
    for cpu in range(os.cpu_count()):
        path = f"/sys/devices/system/cpu/cpu{cpu}/cpufreq/scaling_cur_freq"
        try:
            with open(path, "r") as f:
                freq = int(f.read().strip()) / 1000
                freqs.append(freq)
        except FileNotFoundError:
            pass
    return freqs
