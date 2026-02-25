from pathlib import Path

from baseline_checker.core.loader import load_rules_from_dir, load_rules_from_file, collect_rules


def test_load_rules_from_file():
    rules_dir = Path(__file__).resolve().parent.parent.parent / "baseline_checker" / "rules"
    if not rules_dir.exists():
        return
    rules = load_rules_from_file(rules_dir / "ssh.yaml")
    assert isinstance(rules, list)
    if rules:
        assert "id" in rules[0]


def test_collect_rules():
    rules_dir = Path(__file__).resolve().parent.parent.parent / "baseline_checker" / "rules"
    if not rules_dir.exists():
        return
    rules = collect_rules([rules_dir], [])
    assert isinstance(rules, list)
    ids = [r.get("id") for r in rules if r.get("id")]
    assert len(ids) == len(set(ids))
