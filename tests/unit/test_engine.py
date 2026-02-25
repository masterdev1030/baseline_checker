from pathlib import Path

from baseline_checker.checks import get_check
from baseline_checker.parsers import get_parser
from baseline_checker.core.engine import Engine


def test_engine_run(fixtures_dir):
    rules_dir = Path(__file__).resolve().parent.parent.parent / "baseline_checker" / "rules"
    if not rules_dir.exists():
        return
    engine = Engine(get_check, get_parser)
    target = fixtures_dir / "etc"
    if not target.exists():
        return
    run_result = engine.run(target, [rules_dir], [])
    assert run_result.total >= 0
    assert run_result.passed + run_result.failed == run_result.total
