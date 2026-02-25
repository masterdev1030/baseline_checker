from pathlib import Path
from typing import Any

from baseline_checker.utils.files import safe_read_lines


def parse(path: Path) -> dict[str, str]:
    lines = safe_read_lines(path)
    out = {}
    current_key = None
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("GRUB_"):
            idx = line.index("=") if "=" in line else len(line)
            current_key = line[:idx].strip()
            val = line[idx + 1:].strip().strip('"')
            out[current_key] = val
        elif current_key and line.startswith(""):
            out[current_key] = out.get(current_key, "") + " " + line
    return out
