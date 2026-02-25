from pathlib import Path

from baseline_checker.core.result import RunResult


def write_markdown(out_path: Path, run_result: RunResult) -> None:
    lines = [
        "# Baseline check report",
        "",
        f"- Total: {run_result.total}",
        f"- Passed: {run_result.passed}",
        f"- Failed: {run_result.failed}",
        "",
        "| Rule | Pass | Message | Path |",
        "|------|------|---------|------|",
    ]
    for r in run_result.results:
        status = "yes" if r.passed else "no"
        msg = (r.message or "").replace("|", "\\|")[:60]
        path = (r.path or "").replace("|", "\\|")[:40]
        lines.append(f"| {r.rule_id} | {status} | {msg} | {path} |")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines), encoding="utf-8")
