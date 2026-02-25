from pathlib import Path


def read_text(path: Path, default: str = "") -> str:
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return default


def safe_read_lines(path: Path) -> list[str]:
    text = read_text(path)
    return [s.rstrip("\n") for s in text.splitlines()]
