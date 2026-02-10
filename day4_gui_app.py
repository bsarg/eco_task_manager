import tkinter as tk
from threading import Thread
import time
from day1_cpu_monitor import get_cpu_usage, get_cpu_frequencies
from day3_optimizer import optimize_cpu_governor, renice_heavy_processes

monitoring = False

def monitor():
    global monitoring
    idle1, total1 = get_cpu_usage()
    while monitoring:
        time.sleep(1)
        idle2, total2 = get_cpu_usage()
        usage = 100 * (1 - ((idle2 - idle1) / (total2 - total1)))
        freqs = get_cpu_frequencies()
        avg = sum(freqs) / len(freqs) if freqs else 0
        label.config(text=f"CPU: {usage:.2f}% | Avg Freq: {avg:.0f} MHz")
        idle1, total1 = idle2, total2

def start_monitoring():
    global monitoring
    monitoring = True
    Thread(target=monitor).start()

def stop_monitoring():
    global monitoring
    monitoring = False
    label.config(text="Monitoring stopped.")

def optimize():
    optimize_cpu_governor()
    renice_heavy_processes()
    label.config(text="Optimized!")

root = tk.Tk()
root.title("Eco Task Manager")
root.geometry("300x200")

label = tk.Label(root, text="Click to start monitoring", font=("Arial", 12))
label.pack(pady=10)

tk.Button(root, text="Start", command=start_monitoring).pack()
tk.Button(root, text="Stop", command=stop_monitoring).pack()
tk.Button(root, text="Optimize Power", command=optimize).pack()

root.mainloop()
