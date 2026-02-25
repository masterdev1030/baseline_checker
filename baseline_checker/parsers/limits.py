from pathlib import Path
from typing import Any

from baseline_checker.utils.files import safe_read_lines


def parse(path: Path) -> list[dict[str, str]]:
    lines = safe_read_lines(path)
    out = []
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        if len(parts) >= 4:
            out.append({
                "domain": parts[0],
                "type": parts[1],
                "item": parts[2],
                "value": parts[3],
            })
    return out
