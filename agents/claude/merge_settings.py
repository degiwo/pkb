"""Merge this repo's Claude Code settings into the user's settings.json.

The user's file also holds settings written by Claude Code itself and by
other tools (hooks, status line), so it is merged, never replaced or
linked: lists are extended without duplicates, objects are merged
recursively, and scalars from the repo win.

Usage: merge_settings.py <repo-settings.json> <user-settings.json>
"""
import json
import shutil
import sys
import time
from pathlib import Path


def merge(base, extra):
    if isinstance(base, dict) and isinstance(extra, dict):
        out = dict(base)
        for key, value in extra.items():
            out[key] = merge(base[key], value) if key in base else value
        return out
    if isinstance(base, list) and isinstance(extra, list):
        return base + [item for item in extra if item not in base]
    return extra


def main():
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    extra = json.loads(src.read_text())
    base = json.loads(dst.read_text()) if dst.exists() else {}
    merged = merge(base, extra)
    if merged == base:
        print(f"ok      {dst}")
        return
    if dst.exists():
        backup = dst.with_name(f"{dst.name}.bak.{time.strftime('%Y%m%d%H%M%S')}")
        shutil.copy2(dst, backup)
        print(f"backup  {backup}")
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(json.dumps(merged, indent=2, ensure_ascii=False) + "\n")
    print(f"merged  {src} -> {dst}")


if __name__ == "__main__":
    main()
