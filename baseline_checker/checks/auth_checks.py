from pathlib import Path
from typing import Any

from baseline_checker.core.result import CheckResult


def check_pam_module(rule: dict, path: Path, parsed: Any) -> CheckResult | None:
    # parsed: list of {"type": "", "control": "", "module": "", "args": ""}
    module = rule.get("module")
    control = rule.get("control")
    args_contain = rule.get("args_contain")
    if not module or parsed is None:
        return None
    rid = rule.get("id", "")
    for entry in parsed if isinstance(parsed, list) else []:
        m = entry.get("module") or entry.get("mod")
        if m and module in m:
            if control and entry.get("control") != control:
                continue
            if args_contain and args_contain not in (entry.get("args") or ""):
                return CheckResult(rid, False, f"module {module} args missing {args_contain}", path=str(path))
            return CheckResult(rid, True, f"found {m}", path=str(path))
    return CheckResult(rid, False, f"module {module} not found", path=str(path))


def check_pam_control(rule: dict, path: Path, parsed: Any) -> CheckResult | None:
    module = rule.get("module")
    want_control = rule.get("value") or rule.get("control")
    if not module or parsed is None:
        return None
    rid = rule.get("id", "")
    for entry in parsed if isinstance(parsed, list) else []:
        m = entry.get("module") or entry.get("mod")
        if m and module in m:
            got = entry.get("control", "")
            if want_control and got != want_control:
                return CheckResult(rid, False, f"expected control {want_control}, got {got}", evidence=got, path=str(path))
            return CheckResult(rid, True, f"control={got}", path=str(path))
    return CheckResult(rid, False, f"module {module} not found", path=str(path))
