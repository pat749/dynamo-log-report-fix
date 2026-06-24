"""
Tests for the access log report task.
Each test maps to a success criterion in instruction.md.
"""
import json
from pathlib import Path


def test_report_exists():
    """
    Success criterion 1: The file /app/report.json exists and is valid JSON.
    """
    report_path = Path("/app/report.json")
    assert report_path.exists(), "report.json does not exist"
    with open(report_path) as f:
        data = json.load(f)
    assert isinstance(data, dict), "report.json must be a JSON object"


def test_total_requests():
    """
    Success criterion 2: total_requests equals the total number of log entries (6).
    """
    with open("/app/report.json") as f:
        data = json.load(f)
    assert "total_requests" in data, "missing total_requests field"
    assert data["total_requests"] == 6, f"expected total_requests=6, got {data['total_requests']}"


def test_unique_ips():
    """
    Success criterion 3: unique_ips equals the count of distinct client IP addresses (3).
    """
    with open("/app/report.json") as f:
        data = json.load(f)
    assert "unique_ips" in data, "missing unique_ips field"
    assert data["unique_ips"] == 3, f"expected unique_ips=3, got {data['unique_ips']}"


def test_top_path():
    """
    Success criterion 4: top_path is the request path with the highest occurrence (/index.html).
    """
    with open("/app/report.json") as f:
        data = json.load(f)
    assert "top_path" in data, "missing top_path field"
    assert data["top_path"] == "/index.html", f"expected top_path=/index.html, got {data['top_path']}"
