import argparse
import sys
from pathlib import Path

from baseline_checker.checks import get_check
from baseline_checker.parsers import get_parser
from baseline_checker.core.engine import Engine
from baseline_checker.core.result import RunResult
from baseline_checker.reporting import write_json, write_html, write_markdown


def main() -> None:
    ap = argparse.ArgumentParser(prog="baseline-check", description="Check configs against a baseline.")
    ap.add_argument("target", type=Path, nargs="?", default=Path("."), help="Root dir (e.g. etc dump)")
    ap.add_argument("--rules", "-r", type=Path, action="append", default=[], help="Rules dir or file")
    ap.add_argument("--out", "-o", type=Path, help="Output report path")
    ap.add_argument("--format", "-f", choices=["json", "html", "md"], default="json", help="Report format")
    ap.add_argument("--list-rules", action="store_true", help="List rule ids and exit")
    args = ap.parse_args()

    rules_dirs = []
    rule_files = []
    for p in args.rules:
        if p.is_dir():
            rules_dirs.append(p)
        elif p.is_file():
            rule_files.append(p)

    if not rules_dirs and not rule_files and not args.list_rules:
        # default: look for rules/ next to cwd
        rd = Path.cwd() / "rules"
        if rd.is_dir():
            rules_dirs.append(rd)

    from baseline_checker.core.loader import collect_rules
    rules = collect_rules(rules_dirs, rule_files)

    if args.list_rules:
        for r in rules:
            rid = r.get("id")
            if rid:
                print(rid)
        return

    if not rules:
        print("No rules found. Use --rules to point at a dir or file.", file=sys.stderr)
        sys.exit(2)

    engine = Engine(get_check, get_parser)
    run_result = engine.run(args.target, rules_dirs, rule_files)

    if args.out:
        out_path = Path(args.out)
        if args.format == "json":
            write_json(out_path, run_result)
        elif args.format == "html":
            write_html(out_path, run_result)
        else:
            write_markdown(out_path, run_result)
        print(f"Wrote {out_path}")

    if run_result.failed:
        sys.exit(1)
    sys.exit(0)
