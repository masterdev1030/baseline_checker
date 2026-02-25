from pathlib import Path
from typing import Any

from baseline_checker.core.result import CheckResult


def check_cron_restricted(rule: dict, path: Path, parsed: Any) -> CheckResult | None:
    # e.g. allow only root or restrict dirs
    rid = rule.get("id", "")
    if parsed is None:
        return None
    allow_users = rule.get("allow_users") or rule.get("users")
    if not allow_users:
        return CheckResult(rid, True, "no restriction specified", path=str(path))
    users = allow_users if isinstance(allow_users, list) else [allow_users]
    entries = parsed if isinstance(parsed, list) else []
    for ent in entries:
        u = ent.get("user") or ent.get("owner")
        if u and str(u) not in users:
            return CheckResult(rid, False, f"user {u} not allowed", evidence=str(ent)[:60], path=str(path))
    return CheckResult(rid, True, "users ok", path=str(path))


def check_cron_path(rule: dict, path: Path, parsed: Any) -> CheckResult | None:
    want_path = rule.get("path") or rule.get("path_contains")
    if not want_path:
        return None
    rid = rule.get("id", "")
    from baseline_checker.utils.files import read_text
    text = read_text(path)
    ok = want_path in text
    return CheckResult(rid, ok, "path found" if ok else f"path not found: {want_path}", path=str(path))
