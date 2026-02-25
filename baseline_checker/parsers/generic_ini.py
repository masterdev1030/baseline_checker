from pathlib import Path
from typing import Any

from baseline_checker.utils.files import safe_read_lines


def parse(path: Path) -> dict[str, dict[str, str]]:
    lines = safe_read_lines(path)
    sections = {}
    current = ""
    for line in lines:
        line = line.strip()
        if not line or line.startswith(";"):
            continue
        if line.startswith("[") and line.endswith("]"):
            current = line[1:-1].strip()
            sections[current] = {}
            continue
        if "=" in line and current:
            k, _, v = line.partition("=")
            sections[current][k.strip()] = v.strip()
    return sections
