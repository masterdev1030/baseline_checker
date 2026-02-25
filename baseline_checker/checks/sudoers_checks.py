from pathlib import Path
from typing import Any

from baseline_checker.core.result import CheckResult


def check_sudoers_nopasswd(rule: dict, path: Path, parsed: Any) -> CheckResult | None:
    # rule expects NOPASSWD to be absent or limited
    rid = rule.get("id", "")
    if parsed is None:
        return None
    text = str(parsed) if not isinstance(parsed, (list, dict)) else ""
    if isinstance(parsed, list):
        for entry in parsed:
            if "NOPASSWD" in str(entry):
                return CheckResult(rid, False, "NOPASSWD found", evidence=str(entry)[:80], path=str(path))
    elif "NOPASSWD" in text:
        return CheckResult(rid, False, "NOPASSWD found", path=str(path))
    return CheckResult(rid, True, "no NOPASSWD", path=str(path))


def check_sudoers_has_defaults(rule: dict, path: Path, parsed: Any) -> CheckResult | None:
    key = rule.get("default") or rule.get("option")
    if not key:
        return None
    rid = rule.get("id", "")
    if parsed is None:
        return CheckResult(rid, False, "parse failed", path=str(path))
    text = str(parsed) if not isinstance(parsed, (list, dict)) else ""
    if isinstance(parsed, dict):
        text = str(parsed)
    if key.lower() in text.lower():
        return CheckResult(rid, True, f"defaults {key} present", path=str(path))
    return CheckResult(rid, False, f"defaults {key} not found", path=str(path))
