from pathlib import Path
from typing import Any

from baseline_checker.core.result import CheckResult


def check_key_value_eq(rule: dict, path: Path, parsed: dict | None) -> CheckResult | None:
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
    return CheckResult(rid, True, f"{key}={actual}", path=str(path))


def check_key_value_one_of(rule: dict, path: Path, parsed: dict | None) -> CheckResult | None:
    key = rule.get("key")
    allowed = rule.get("allowed") or rule.get("values")
    if not key or not allowed or parsed is None:
        return None
    rid = rule.get("id", "")
    actual = parsed.get(key)
    if actual is None:
        return CheckResult(rid, False, f"key {key} not set", path=str(path))
    vals = [str(v).strip() for v in (allowed if isinstance(allowed, list) else [allowed])]
    ok = str(actual).strip() in vals
    return CheckResult(rid, ok, f"{key}={actual}" + (f" not in {vals}" if not ok else ""), path=str(path))
