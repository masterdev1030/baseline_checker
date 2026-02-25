from pathlib import Path
from typing import Any

from baseline_checker.core.result import CheckResult


def check_ini_value(rule: dict, path: Path, parsed: dict | None) -> CheckResult | None:
    section = rule.get("section")
    key = rule.get("key") or rule.get("option")
    want = rule.get("value") or rule.get("expected")
    if not key or parsed is None:
        return None
    rid = rule.get("id", "")
    sect = parsed.get(section or "") if isinstance(parsed, dict) else {}
    if isinstance(sect, dict):
        actual = sect.get(key)
    else:
        actual = None
    if actual is None:
        return CheckResult(rid, False, f"key {key} not set", path=str(path))
    if want is not None and str(actual).strip() != str(want).strip():
        return CheckResult(rid, False, f"expected {key}={want}, got {actual}", evidence=str(actual), path=str(path))
    return CheckResult(rid, True, f"{key}={actual}", path=str(path))


def check_ini_section_exists(rule: dict, path: Path, parsed: dict | None) -> CheckResult | None:
    section = rule.get("section")
    if not section or parsed is None or not isinstance(parsed, dict):
        return None
    rid = rule.get("id", "")
    ok = section in parsed
    return CheckResult(rid, ok, f"section {section} " + ("exists" if ok else "missing"), path=str(path))
