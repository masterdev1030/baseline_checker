from pathlib import Path
from typing import Any

from baseline_checker.core.result import CheckResult


def check_grub_setting(rule: dict, path: Path, parsed: dict | None) -> CheckResult | None:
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


def check_grub_contains(rule: dict, path: Path, parsed: Any) -> CheckResult | None:
    needle = rule.get("contains") or rule.get("line")
    if not needle:
        return None
    rid = rule.get("id", "")
    from baseline_checker.utils.files import read_text
    text = read_text(path)
    ok = needle in text
    return CheckResult(rid, ok, "found" if ok else "not found", path=str(path))
