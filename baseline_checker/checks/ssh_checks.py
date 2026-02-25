from pathlib import Path
from typing import Any

from baseline_checker.core.result import CheckResult


def check_ssh_option(rule: dict, path: Path, parsed: dict | None) -> CheckResult | None:
    key = rule.get("option") or rule.get("key")
    want = rule.get("value") or rule.get("expected")
    if not key or parsed is None:
        return None
    rid = rule.get("id", "")
    actual = parsed.get(key)
    if actual is None:
        return CheckResult(rid, False, f"option {key} not set", evidence=None, path=str(path))
    if want is not None and str(actual).strip() != str(want).strip():
        return CheckResult(rid, False, f"expected {key}={want}, got {actual}", evidence=actual, path=str(path))
    return CheckResult(rid, True, f"{key}={actual}", evidence=actual, path=str(path))


def check_ssh_option_absent(rule: dict, path: Path, parsed: dict | None) -> CheckResult | None:
    key = rule.get("option") or rule.get("key")
    if not key or parsed is None:
        return None
    rid = rule.get("id", "")
    if key in parsed:
        return CheckResult(rid, False, f"option {key} should be absent", evidence=parsed.get(key), path=str(path))
    return CheckResult(rid, True, f"{key} not present", path=str(path))
