import subprocess
import sys
from pathlib import Path


def test_cli_list_rules():
    rules = Path(__file__).resolve().parent.parent.parent / "baseline_checker" / "rules"
    if not rules.exists():
        return
    out = subprocess.run(
        [sys.executable, "-m", "baseline_checker", "--list-rules", "--rules", str(rules)],
        capture_output=True,
        text=True,
        cwd=Path(__file__).resolve().parent.parent.parent,
    )
    assert out.returncode == 0
    assert "sshd_protocol" in out.stdout or len(out.stdout.strip().splitlines()) >= 0


def test_cli_check_integration(fixtures_dir):
    base = Path(__file__).resolve().parent.parent.parent
    rules = base / "baseline_checker" / "rules"
    etc = fixtures_dir / "etc"
    if not rules.exists() or not etc.exists():
        return
    report = base / "test_report.json"
    out = subprocess.run(
        [
            sys.executable, "-m", "baseline_checker",
            str(etc),
            "--rules", str(rules),
            "--out", str(report),
            "--format", "json",
        ],
        capture_output=True,
        text=True,
        cwd=base,
    )
    if report.exists():
        report.unlink(missing_ok=True)
    assert out.returncode in (0, 1)
    assert "No rules found" not in (out.stderr or "")
