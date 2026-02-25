import tempfile
from pathlib import Path

from baseline_checker.core.result import RunResult, CheckResult
from baseline_checker.reporting import write_json, write_html, write_markdown


def test_write_json():
    run = RunResult()
    run.add(CheckResult("r1", True, "ok"))
    run.add(CheckResult("r2", False, "fail"))
    with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as f:
        p = Path(f.name)
    try:
        write_json(p, run)
        text = p.read_text()
        assert "r1" in text
        assert "passed" in text
    finally:
        p.unlink(missing_ok=True)


def test_write_markdown():
    run = RunResult()
    run.add(CheckResult("r1", True, "ok"))
    with tempfile.NamedTemporaryFile(suffix=".md", delete=False) as f:
        p = Path(f.name)
    try:
        write_markdown(p, run)
        text = p.read_text()
        assert "Baseline" in text
        assert "r1" in text
    finally:
        p.unlink(missing_ok=True)


def test_write_html():
    run = RunResult()
    run.add(CheckResult("r1", True, "ok"))
    with tempfile.NamedTemporaryFile(suffix=".html", delete=False) as f:
        p = Path(f.name)
    try:
        write_html(p, run)
        text = p.read_text()
        assert "<table" in text
        assert "r1" in text
    finally:
        p.unlink(missing_ok=True)
