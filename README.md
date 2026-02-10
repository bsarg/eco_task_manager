# ARM Based Linux Task Manager

Lightweight ARM-targeted Linux utilities for monitoring and reducing CPU power use.

Summary
- A small collection of Python scripts to monitor CPU activity, log metrics, apply simple power optimizations, provide a GUI controller, and plot results.
- Designed to run on ARM-based Linux devices that expose `/proc` and `/sys` (e.g., Raspberry Pi, other single-board computers).

Files
- `day1_cpu_monitor.py`: utilities to read CPU idle/total counters and current per-core frequencies from `/proc/stat` and `/sys/devices/system/cpu`.
- `day2_cpu_logger.py`: samples CPU usage and average frequency and writes `cpu_log.csv` (simple CSV logger).
- `day3_optimizer.py`: applies a powersave governor via `cpufreq-set` and gently `renice`s CPU-heavy processes (requires `psutil` and appropriate permissions).
- `day4_gui_app.py`: small Tkinter GUI to start/stop live monitoring and trigger the optimizer.
- `day5_plot_results.py`: plots `cpu_log.csv` with `matplotlib` (usage and frequency subplots).

Quickstart
1. Install Python 3 (3.8+) on the target device.
2. Install Python dependencies:

```bash
python3 -m pip install --user psutil matplotlib
```

Note: `tkinter` often comes bundled with system Python or can be installed via the OS package manager (e.g., `sudo apt install python3-tk`).

Generate data (logger)

```bash
python3 day2_cpu_logger.py
# This writes `cpu_log.csv` in the current directory.
```

Run the GUI controller

```bash
python3 day4_gui_app.py
```

Apply optimizations (may require sudo)

```bash
sudo python3 day3_optimizer.py
# or run with a user that has permission to call `cpufreq-set` and renice other processes
```

Plot logged results

```bash
python3 day5_plot_results.py
```

Notes and Requirements
- Works on Linux systems exposing `/proc/stat` and the `cpufreq` sysfs interface under `/sys/devices/system/cpu`.
- `cpufreq-set` comes from `cpufrequtils` (or similar) — install via your distro package manager if you plan to change governors.
- `day3_optimizer.py` uses `psutil` to enumerate processes; running the optimizer without proper privileges will skip processes it cannot access.
- The logger (`day2_cpu_logger.py`) uses `day1_cpu_monitor` functions and will generate a simple time-series CSV that `day5_plot_results.py` can read.

Security & Permissions
- Modifying CPU governors and changing process niceness affects system behavior; use caution and test on non-production devices.

Contributing
- Small project: open issues or submit PRs to add features (configurable sampling intervals, longer logging, CSV headers, unit tests, systemd service, etc.).

License
- MIT
