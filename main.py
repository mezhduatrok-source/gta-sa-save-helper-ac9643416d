"""List and back up GTA San Andreas save files from a local folder."""

import argparse
import json
import sys
from pathlib import Path

from save_utils import backup_saves, format_size, list_saves


def load_config(path: Path | None) -> dict:
    if path is None:
        return {}
    try:
        with path.open("r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Could not read config {path}: {exc}", file=sys.stderr)
        return {}
    return data if isinstance(data, dict) else {}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="GTA SA save file helper")
    parser.add_argument("--saves-dir", type=Path, help="Folder containing GTA SA save files")
    parser.add_argument("--backup-dir", type=Path, help="Folder to copy saves into")
    parser.add_argument("--config", type=Path, help="Optional JSON config file")
    parser.add_argument("--list", action="store_true", help="List save files")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    config = load_config(args.config)

    saves_dir = args.saves_dir or Path(str(config.get("saves_dir", "")))
    backup_dir = args.backup_dir or Path(str(config.get("backup_dir", "backups")))

    if not str(saves_dir):
        print("Please provide --saves-dir or set saves_dir in config.", file=sys.stderr)
        return 2
    if not saves_dir.is_dir():
        print(f"Saves folder not found: {saves_dir}", file=sys.stderr)
        return 2

    saves = list_saves(saves_dir)
    if args.list or not args.backup_dir and not config.get("backup_dir"):
        if not saves:
            print("No save files found.")
            return 0
        for save in saves:
            print(f"{save.name}\t{format_size(save.stat().st_size)}")
        return 0

    copied = backup_saves(saves, backup_dir)
    print(f"Copied {len(copied)} file(s) to {backup_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
