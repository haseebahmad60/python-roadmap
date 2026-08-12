from pathlib import Path

Base_dir=Path(__file__).parent
SAMPLE=Base_dir/"sample_data"
LOG_FILE=Base_dir/"backup.log"
REPORT_FILE=Base_dir/"report.txt"
BACKUP=Base_dir/"backup"
DEFAULT_DRY_RUN=False