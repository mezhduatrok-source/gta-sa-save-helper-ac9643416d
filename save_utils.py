"""Helpers for finding and copying save files."""

import shutil
from pathlib import Path

SAVE_EXTENSIONS = {".b", ".dat", ".sav"}


def list_saves(directory: Path) -> list[Path]:
    """Return likely save files directly inside *directory*, sorted by name."""
    return sorted(
        path for path in directory.iterdir()
        if path.is_file() and path.suffix.lower() in SAVE_EXTENSIONS
    )


def format_size(size: int) -> str:
    units = ["B", "KB", "MB", "GB"]
    value = float(size)
    for unit in units:
        if value < 1024 or unit == units[-1]:
            return f"{value:.1f} {unit}"
        value /= 1024
    return f"{value:.1f} GB"


def backup_saves(saves: list[Path], backup_dir: Path) -> list[Path]:
    """Copy each save into *backup_dir* and return destination paths."""
    backup_dir.mkdir(parents=True, exist_ok=True)
    destinations = []
    for save in saves:
        destination = backup_dir / save.name
        shutil.copy2(save, destination)
        destinations.append(destination)
    return destinations
