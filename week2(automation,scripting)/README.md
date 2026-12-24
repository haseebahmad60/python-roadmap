# Week 2: Automation and Scripting

Week 2 applies Python's filesystem and command-line tools to two practical utilities. Both projects support a dry-run workflow so their behavior can be reviewed before files are copied or moved.

## Projects

### File Organizer

Classifies files by extension and moves them into category folders. It demonstrates `pathlib`, `shutil`, collision-safe filenames, command-line arguments, logs, and summary reports.

### Backup Utility

Copies a source directory into a timestamped destination. It demonstrates recursive copying, validation, dry-run previews, configuration constants, logging, and report generation.

## Run the projects

From the repository root:

```powershell
cd "week2(automation,scripting)/file_organizer"
python main.py --dry-run

cd ../backup_utility
python main.py --dry-run
```

Review each project's README before running a non-dry-run command.

## Concepts practiced

- Files and directories with `pathlib.Path`
- Copying and moving files with `shutil`
- Optional CLI flags with `argparse`
- Default configuration in a separate module
- Timestamped logs and plain-text reports
- Safe previews before filesystem changes

## Limitations

- The utilities run sequentially and do not include automated tests.
- File categories are configured in Python rather than a user-editable data file.
- Logs and reports are local runtime output and are excluded from version control.
