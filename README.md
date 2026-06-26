# MORNITORING

A lightweight Python system resource monitor that reports CPU and memory usage.

## Requirements

```
pip install psutil
```

## Usage

```bash
python monitor.py
```

Sample output:

```
=== System Monitor ===
CPU Usage   : 12.4%
Memory Used : 4231.0 MB / 16384.0 MB (25.8%)
```

## Run Tests

```bash
python -m pytest test_monitor.py -v
```

## Project Structure

```
MORNITORING/
├── monitor.py       # Core monitoring logic
├── test_monitor.py  # Unit tests
└── README.md
```
