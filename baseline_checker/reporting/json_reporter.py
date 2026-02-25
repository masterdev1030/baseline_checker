import json
from pathlib import Path

from baseline_checker.core.result import RunResult


def write_json(out_path: Path, run_result: RunResult) -> None:
    data = {
        "total": run_result.total,
        "passed": run_result.passed,
        "failed": run_result.failed,
        "results": [r.to_dict() for r in run_result.results],
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w") as f:
        json.dump(data, f, indent=2)
