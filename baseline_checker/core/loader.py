import os
from pathlib import Path
from typing import Any

import yaml


def load_yaml(path: Path) -> Any:
    with open(path, "r") as f:
        return yaml.safe_load(f) or {}


def load_rules_from_dir(rules_dir: Path) -> list[dict]:
    out = []
    for p in sorted(rules_dir.rglob("*.yaml")):
        if p.name.startswith("."):
            continue
        data = load_yaml(p)
        if isinstance(data, list):
            out.extend(data)
        elif isinstance(data, dict) and "rules" in data:
            out.extend(data["rules"])
        elif isinstance(data, dict):
            out.append(data)
    return out


def load_rules_from_file(path: Path) -> list[dict]:
    data = load_yaml(path)
    if isinstance(data, list):
        return data
    if isinstance(data, dict) and "rules" in data:
        return data["rules"]
    if isinstance(data, dict):
        return [data]
    return []


def collect_rules(rules_dirs: list[Path], rule_files: list[Path]) -> list[dict]:
    seen_ids: set[str] = set()
    rules = []
    for d in rules_dirs:
        if d.is_dir():
            for r in load_rules_from_dir(d):
                rid = r.get("id")
                if rid and rid not in seen_ids:
                    seen_ids.add(rid)
                    rules.append(r)
    for f in rule_files:
        if f.is_file():
            for r in load_rules_from_file(f):
                rid = r.get("id")
                if rid and rid not in seen_ids:
                    seen_ids.add(rid)
                    rules.append(r)
    return rules
