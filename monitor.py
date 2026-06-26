"""Simple system resource monitor."""

import time
import os


def get_cpu_usage() -> float:
    """Return current CPU usage percentage (0-100)."""
    try:
        import psutil
        return psutil.cpu_percent(interval=0.1)
    except ImportError:
        return -1.0


def get_memory_usage() -> dict:
    """Return memory usage info in MB."""
    try:
        import psutil
        mem = psutil.virtual_memory()
        return {
            "total_mb": round(mem.total / 1024 / 1024, 1),
            "used_mb": round(mem.used / 1024 / 1024, 1),
            "percent": mem.percent,
        }
    except ImportError:
        return {"total_mb": -1, "used_mb": -1, "percent": -1}


def format_report(cpu: float, memory: dict) -> str:
    """Format a human-readable monitoring report."""
    lines = [
        "=== System Monitor ===",
        f"CPU Usage   : {cpu:.1f}%",
        f"Memory Used : {memory['used_mb']} MB / {memory['total_mb']} MB ({memory['percent']}%)",
    ]
    return "\n".join(lines)


def run(interval: int = 5, count: int = 1) -> None:
    """Run the monitor for `count` cycles, sleeping `interval` seconds between each."""
    for i in range(count):
        cpu = get_cpu_usage()
        mem = get_memory_usage()
        print(format_report(cpu, mem))
        if i < count - 1:
            time.sleep(interval)


if __name__ == "__main__":
    run()
