from pathlib import Path
from typing import Any

from baseline_checker.utils.files import safe_read_lines


def parse(path: Path, sep: str = "=") -> dict[str, str]:
    lines = safe_read_lines(path)
    out = {}
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if sep in line:
            k, _, v = line.partition(sep)
            out[k.strip()] = v.strip()
    return out
