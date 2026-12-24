# File Organizer

A command-line utility that groups files into folders such as `images`, `documents`, `media`, `archives`, `programs`, and `Unknown` based on file extension.

I built it to practice safe filesystem automation. Dry-run mode is enabled by default, so the first run reports planned moves without changing the selected directory.

## Features

- Accepts a directory as an optional positional argument
- Classifies extensions using categories from `config.py`
- Defaults to a non-destructive dry run
- Supports `--no-dry-run` for actual file moves
- Avoids overwriting duplicate filenames by adding a numeric suffix
- Generates a summary report and timestamped log

## Project structure

```text
file_organizer/
|-- main.py       # CLI parsing and organization workflow
|-- config.py     # Categories and default paths
|-- test_files/   # Small fixtures for local verification
`-- README.md
```

Runtime logs and reports are generated locally and excluded from Git.

## Usage

Preview the bundled fixture directory:

```powershell
python main.py --dry-run
```

Preview another directory:

```powershell
python main.py "C:\path\to\folder" --dry-run
```

Move the files after reviewing the preview:

```powershell
python main.py "C:\path\to\folder" --no-dry-run
```

## Concepts demonstrated

- `pathlib` path handling
- `argparse` positional and optional arguments
- File moves with `shutil.move`
- Extension normalization and category lookup
- Collision-safe destination names
- Logging and report generation

## Limitations

- Categories are based only on filename extensions, not file contents.
- Subdirectories are skipped; the utility organizes files in one directory level.
- A real run changes the filesystem, so dry-run output should be checked first.
