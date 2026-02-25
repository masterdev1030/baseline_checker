from pathlib import Path
from typing import Any

from baseline_checker.core.result import CheckResult


def check_sysctl_value(rule: dict, path: Path, parsed: dict | None) -> CheckResult | None:
    key = rule.get("key") or rule.get("option")
    want = rule.get("value") or rule.get("expected")
    if not key or parsed is None:
        return None
    rid = rule.get("id", "")
    actual = parsed.get(key)
    if actual is None:
        return CheckResult(rid, False, f"key {key} not set", path=str(path))
    if want is not None and str(actual).strip() != str(want).strip():
        return CheckResult(rid, False, f"expected {key}={want}, got {actual}", evidence=str(actual), path=str(path))
    return CheckResult(rid, True, f"{key}={actual}", evidence=str(actual), path=str(path))


def check_sysctl_min(rule: dict, path: Path, parsed: dict | None) -> CheckResult | None:
    key = rule.get("key")
    min_val = rule.get("min")
    if not key or min_val is None or parsed is None:
        return None
    rid = rule.get("id", "")
    try:
        actual = int(parsed.get(key, 0))
        minimum = int(min_val)
        ok = actual >= minimum
        return CheckResult(rid, ok, f"{key}={actual} (min {minimum})", evidence=str(actual), path=str(path))
    except (TypeError, ValueError):
        return CheckResult(rid, False, f"cannot compare {key}", path=str(path))
