# Backup Utility

A small Python command-line tool that copies a directory into a timestamped backup folder. I built it to practice filesystem automation, validation, dry-run behavior, logging, and configurable command-line arguments.

## Features

- Uses a bundled `sample_data` directory by default
- Accepts custom source and destination paths
- Creates timestamped destination folders to avoid replacing earlier backups
- Supports `--dry-run` to preview the destination without copying files
- Writes a local operation log and a plain-text run report
- Reports invalid source directories without a traceback

## Project structure

```text
backup_utility/
|-- main.py       # CLI and backup workflow
|-- config.py     # Default paths and dry-run setting
|-- sample_data/  # Small local fixtures
`-- README.md
```

The `backup/`, `backup.log`, and `report.txt` outputs are generated at runtime and excluded from version control.

## Usage

Preview the default backup:

```powershell
python main.py --dry-run
```

Create a backup using the default folders:

```powershell
python main.py
```

Choose custom paths:

```powershell
python main.py --source "C:\path\to\source" --destination "D:\backups"
```

## Concepts demonstrated

- Recursive directory copies with `shutil.copytree`
- Cross-platform path objects with `pathlib`
- Optional arguments with `argparse`
- Timestamps with `datetime`
- Validation, exception handling, logs, and reports

## Limitations

- Backups are full copies rather than incremental or compressed archives.
- File counts include all entries returned by the recursive path scan.
- There is no retention policy, integrity verification, or automated test suite yet.
