from pathlib import Path
from typing import Any

from baseline_checker.core.result import CheckResult
from baseline_checker.utils.files import read_text


def check_file_contains(rule: dict, path: Path, parsed: Any) -> CheckResult | None:
    needle = rule.get("contains") or rule.get("pattern")
    if not needle:
        return None
    rid = rule.get("id", "")
    text = read_text(path)
    ok = needle in text
    return CheckResult(rid, ok, "found" if ok else f"missing: {needle[:50]}", path=str(path))


def check_file_perms(rule: dict, path: Path, parsed: Any) -> CheckResult | None:
    want_mode = rule.get("mode") or rule.get("perms")
    if want_mode is None:
        return None
    rid = rule.get("id", "")
    try:
        st = path.stat()
        actual = oct(st.st_mode)[-4:]
        want = str(want_mode).replace("0o", "").strip()
        if len(want) == 3:
            want = "0" + want
        ok = actual == want
        return CheckResult(rid, ok, f"perms {actual}" + (f" (want {want})" if not ok else ""), evidence=actual, path=str(path))
    except OSError as e:
        return CheckResult(rid, False, str(e), path=str(path))


def check_file_owner(rule: dict, path: Path, parsed: Any) -> CheckResult | None:
    want_uid = rule.get("uid")
    want_user = rule.get("user")
    if want_uid is None and not want_user:
        return None
    rid = rule.get("id", "")
    try:
        st = path.stat()
        uid = st.st_uid
        if want_uid is not None and uid != int(want_uid):
            return CheckResult(rid, False, f"uid {uid} != {want_uid}", evidence=str(uid), path=str(path))
        return CheckResult(rid, True, f"uid={uid}", path=str(path))
    except OSError as e:
        return CheckResult(rid, False, str(e), path=str(path))
