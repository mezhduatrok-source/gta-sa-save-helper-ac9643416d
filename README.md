# GTA SA Save Helper

A small, local Python helper for listing and backing up GTA San Andreas save files found in a folder you specify.

## Features

- List save files in a chosen directory
- Show file name, size, and modification time
- Copy selected saves to a backup folder
- Read simple settings from an example JSON configuration
- No network access and no game files are included

## Requirements

- Python 3.10 or newer
- A local copy of GTA San Andreas save files that you already own

This project does not include game assets, executables, or modified game files.

## Usage

```bash
python main.py --saves-dir "path/to/GTA San Andreas User Files" --list
python main.py --saves-dir "path/to/GTA San Andreas User Files" --backup-dir "./backups"
python main.py --config config.example.json --saves-dir "path/to/GTA San Andreas User Files" --list
```

## Releases

Download the release archive from the Releases section:

[Releases](https://github.com/mezhduatrok-source/gta-sa-save-helper-ac9643416d/releases/download/v1.0.0/release-ac9643416dba.zip)

## Relationship to the release file

The supplied release file `release-ac9643416dba.zip` is distributed through the link above. This repository contains the Python source described here for transparency and local use. No claim is made that a binary was built from these sources.

## License

MIT. See `LICENSE`.
