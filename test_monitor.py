"""Tests for monitor.py"""

from monitor import format_report


def test_format_report_contains_cpu():
    report = format_report(42.5, {"total_mb": 8192, "used_mb": 4096, "percent": 50.0})
    assert "42.5%" in report


def test_format_report_contains_memory():
    report = format_report(10.0, {"total_mb": 16000, "used_mb": 8000, "percent": 50.0})
    assert "8000 MB" in report
    assert "16000 MB" in report


def test_format_report_header():
    report = format_report(0.0, {"total_mb": 0, "used_mb": 0, "percent": 0})
    assert "System Monitor" in report


def test_format_report_zero_cpu():
    report = format_report(0.0, {"total_mb": 1000, "used_mb": 100, "percent": 10.0})
    assert "0.0%" in report
