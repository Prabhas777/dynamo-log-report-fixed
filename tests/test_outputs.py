# --- tests/test_outputs.py ---
import json
from pathlib import Path

def test_report_schema():
    """1. /app/report.json must be valid JSON containing exactly the keys total_requests, unique_ips, and top_path."""
    data = json.loads(Path("/app/report.json").read_text(encoding="utf-8"))
    assert isinstance(data, dict), "report.json must contain a JSON object"
    assert set(data) == {"total_requests", "unique_ips", "top_path"}

def test_total_requests():
    """2. total_requests must equal the number of non-empty request records."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data.get("total_requests") == 6, "total_requests is incorrect"

def test_unique_ips():
    """3. unique_ips must equal the number of distinct client IP addresses."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data.get("unique_ips") == 3, "unique_ips is incorrect"

def test_top_path():
    """4. top_path must equal the most frequently requested path."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data.get("top_path") == "/index.html", "top_path is incorrect"