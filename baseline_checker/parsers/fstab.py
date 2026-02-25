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
        if len(parts) >= 6:
            opts_str = parts[3]
            out.append({
                "device": parts[0],
                "fs_file": parts[1],
                "mount": parts[1],
                "fstype": parts[2],
                "opts": opts_str,
                "options": opts_str.split(","),
                "dump": parts[4],
                "pass": parts[5],
            })
    return out
