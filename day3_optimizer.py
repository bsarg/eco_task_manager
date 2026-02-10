import os
import psutil

def optimize_cpu_governor():
    os.system("sudo cpufreq-set -g powersave")

def renice_heavy_processes(threshold=30):
    for proc in psutil.process_iter(['pid', 'cpu_percent', 'nice']):
        try:
            if proc.info['cpu_percent'] > threshold and proc.info['nice'] <= 0:
                proc.nice(10)
        except psutil.AccessDenied:
            continue

if __name__ == "__main__":
    print("Optimizing CPU governor and renicing heavy tasks...")
    optimize_cpu_governor()
    renice_heavy_processes()
    print("Optimization done.")
