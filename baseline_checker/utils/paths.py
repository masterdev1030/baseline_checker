from pathlib import Path


def resolve_paths(base: Path, *parts: str) -> list[Path]:
    out = []
    for p in parts:
        if not p:
            continue
        full = (base / p.lstrip("/")).resolve()
        if full.exists():
            out.append(full)
    return out
