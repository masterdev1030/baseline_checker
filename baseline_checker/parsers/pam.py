from pathlib import Path
from typing import Any

from baseline_checker.utils.files import safe_read_lines


def parse(path: Path) -> list[dict[str, Any]]:
    lines = safe_read_lines(path)
    entries = []
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        if len(parts) >= 3:
            entries.append({
                "type": parts[0],
                "control": parts[1],
                "module": parts[2],
                "args": parts[3:] if len(parts) > 3 else [],
            })
    return entries
