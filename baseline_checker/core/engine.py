from pathlib import Path
from typing import Any, Callable

from baseline_checker.core.loader import collect_rules
from baseline_checker.core.result import CheckResult, RunResult


class Engine:
    def __init__(self, get_check_fn: Callable[[str], Any], get_parser_fn: Callable[[str], Any]):
        self.get_check = get_check_fn
        self.get_parser = get_parser_fn

    def run(
        self,
        target_root: Path,
        rules_dirs: list[Path],
        rule_files: list[Path],
    ) -> RunResult:
        run_result = RunResult()
        rules = collect_rules(rules_dirs, rule_files)

        for rule in rules:
            rid = rule.get("id")
            if not rid:
                continue
            check_fn = self.get_check(rule.get("check", ""))
            parser_name = rule.get("parser")
            path_rel = rule.get("path") or rule.get("file")
            if not path_rel:
                run_result.add(CheckResult(rid, False, "rule has no path/file", path=None))
                continue
            path = target_root / path_rel.lstrip("/")
            if not path.exists():
                run_result.add(CheckResult(rid, False, f"file not found: {path_rel}", path=str(path)))
                continue
            parser_fn = self.get_parser(parser_name) if parser_name else None
            parsed = None
            if parser_fn:
                try:
                    parsed = parser_fn(path)
                except Exception as e:
                    run_result.add(CheckResult(rid, False, f"parse error: {e}", path=str(path)))
                    continue
            if check_fn is None:
                run_result.add(CheckResult(rid, False, "unknown check", path=str(path)))
                continue
            try:
                cr = check_fn(rule, path, parsed)
                if cr is not None:
                    if not isinstance(cr, CheckResult):
                        cr = CheckResult(rid, bool(cr), "check completed" if cr else "check failed", path=str(path))
                    else:
                        cr.path = cr.path or str(path)
                    run_result.add(cr)
                else:
                    run_result.add(CheckResult(rid, True, "ok", path=str(path)))
            except Exception as e:
                run_result.add(CheckResult(rid, False, str(e), path=str(path)))

        return run_result
