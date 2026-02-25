from pathlib import Path
from typing import Any

from baseline_checker.core.result import CheckResult


def check_fstab_option(rule: dict, path: Path, parsed: Any) -> CheckResult | None:
    opt = rule.get("option") or rule.get("option_required")
    if not opt or parsed is None:
        return None
    rid = rule.get("id", "")
    entries = parsed if isinstance(parsed, list) else []
    for ent in entries:
        opts = ent.get("options") or ent.get("opts") or []
        if opt in opts:
            return CheckResult(rid, True, f"option {opt} found", evidence=str(ent.get("fs_file", "")), path=str(path))
    return CheckResult(rid, False, f"option {opt} not found in any entry", path=str(path))


def check_fstab_no_automount(rule: dict, path: Path, parsed: Any) -> CheckResult | None:
    rid = rule.get("id", "")
    if parsed is None:
        return None
    entries = parsed if isinstance(parsed, list) else []
    for ent in entries:
        opts = ent.get("options") or ent.get("opts") or []
        if "noauto" not in opts and "x-systemd.automount" not in opts:
            fs = ent.get("fs_file") or ent.get("mount") or "?"
            return CheckResult(rid, False, f"entry may auto-mount: {fs}", evidence=str(opts), path=str(path))
    return CheckResult(rid, True, "no problematic automount", path=str(path))
