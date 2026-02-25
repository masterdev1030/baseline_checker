from pathlib import Path
from typing import Any

from baseline_checker.core.result import CheckResult


def check_limits_domain(rule: dict, path: Path, parsed: Any) -> CheckResult | None:
    domain = rule.get("domain") or rule.get("type")
    item = rule.get("item") or rule.get("limit")
    want = rule.get("value") or rule.get("max")
    if not domain or not item or parsed is None:
        return None
    rid = rule.get("id", "")
    # parsed can be list of {domain, type, item, value} or dict keyed by domain
    if isinstance(parsed, list):
        for ent in parsed:
            d = ent.get("domain") or ent.get("type")
            if d != domain:
                continue
            if ent.get("item") == item:
                actual = ent.get("value") or ent.get("limit")
                if want is not None and str(actual) != str(want):
                    return CheckResult(rid, False, f"expected {item}={want}, got {actual}", evidence=str(actual), path=str(path))
                return CheckResult(rid, True, f"{item}={actual}", path=str(path))
    elif isinstance(parsed, dict) and domain in parsed:
        vals = parsed[domain]
        if isinstance(vals, dict) and item in vals:
            actual = vals[item]
            if want is not None and str(actual) != str(want):
                return CheckResult(rid, False, f"expected {item}={want}, got {actual}", path=str(path))
            return CheckResult(rid, True, f"{item}={actual}", path=str(path))
    return CheckResult(rid, False, f"limit {domain} {item} not found", path=str(path))
