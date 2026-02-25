from baseline_checker.core.result import CheckResult, RunResult


def test_check_result_to_dict():
    r = CheckResult("r1", True, "ok", evidence="x", path="/a")
    d = r.to_dict()
    assert d["rule_id"] == "r1"
    assert d["passed"] is True
    assert d["evidence"] == "x"


def test_run_result_add():
    run = RunResult()
    run.add(CheckResult("a", True, "ok"))
    run.add(CheckResult("b", False, "fail"))
    assert run.total == 2
    assert run.passed == 1
    assert run.failed == 1
