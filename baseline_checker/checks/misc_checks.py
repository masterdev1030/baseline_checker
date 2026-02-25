from pathlib import Path
from typing import Any

from baseline_checker.core.result import CheckResult


def check_exists(rule: dict, path: Path, parsed: Any) -> CheckResult | None:
    rid = rule.get("id", "")
    return CheckResult(rid, path.exists(), "file exists" if path.exists() else "missing", path=str(path))


def check_not_empty(rule: dict, path: Path, parsed: Any) -> CheckResult | None:
    rid = rule.get("id", "")
    try:
        size = path.stat().st_size
        ok = size > 0
        return CheckResult(rid, ok, f"size {size}", path=str(path))
    except OSError:
        return CheckResult(rid, False, "cannot stat", path=str(path))
