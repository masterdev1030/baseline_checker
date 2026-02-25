from pathlib import Path
from typing import Any

from baseline_checker.utils.files import safe_read_lines


def parse(path: Path) -> dict[str, Any]:
    lines = safe_read_lines(path)
    out = {}
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if " " in line:
            key, _, rest = line.partition(" ")
            out[key.strip()] = rest.strip()
        elif "\t" in line:
            key, _, rest = line.partition("\t")
            out[key.strip()] = rest.strip()
    return out
