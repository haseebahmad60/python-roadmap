from pathlib import Path
from datetime import datetime
import shutil
import config
import argparse
import sys

def get_arguments():
    parser=argparse.ArgumentParser(description="Backup utility")

    """we can make an option argument  mandatory by using required=true
    or we can just use "source" instead of "--source"  . """
    parser.add_argument(
        "-s",  # short form
        "--source",
        #required=True,
        type=Path,             
        default=config.SAMPLE,
        help="Source directory to backup")

    parser.add_argument(
        "-d",
        "--destination",
        #required=True,
        type=Path,
        default=config.BACKUP,
        help="Destination directory to backup")

    parser.add_argument(
        "--dry-run",
        action="store_true",
        default=config.DEFAULT_DRY_RUN,
        help="Dry run")

    return parser.parse_args()

def create_timestamp():
    time=datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    return time


def write_log(message):
    with open(config.LOG_FILE,'a')as file:
        file.write(f"{create_timestamp()} - {message}\n")



def validate_source(source_path):
    if source_path.exists() and source_path.is_dir():
        return True
    return False

def create_backup_folder(source_path,backup_path):
    source_path_exists=validate_source(source_path)
    if source_path_exists:
        final_path_name=f"{source_path.name}_{create_timestamp()}"
        backup_path.mkdir(parents=True,exist_ok=True)
        final_path=backup_path/final_path_name
        return final_path
    else:
        print("source path does not exist")
        return None
    

def backing_up(source_path,destination_path,dry_run=config.DEFAULT_DRY_RUN):
    write_log(f"Backup started from {source_path} to {destination_path}")
    source_path_is_valid=validate_source(source_path)
    if not source_path_is_valid:
        print("source path is invalid")
        return "invalid source path"
    destination=create_backup_folder(source_path,destination_path)

    if destination is None:
        return "invalid destination path"
    try:
        if dry_run:
            print(f"Dry run: Would copy {source_path} to {destination}")
            write_log(f"Dry run: Would copy {source_path} to {destination}")
            summary={
                "status":"dry run",
                "source":str(source_path),
                "destination":str(destination),
                "files_copied":0,
                "error":None
            }
            return summary

        else:
            shutil.copytree(source_path, destination)
            print(f"Backup created successfully: {destination}")
            write_log(f"Backup created successfully: {destination}")
            summary={
                "status":"success",
                "source":str(source_path),
                "destination":str(destination),
                "files_copied":len(list(source_path.rglob('*'))) if source_path.exists() else 0,
                "error":None
            }
            return summary
    except Exception as e:
        print(f"Error: {str(e)}")
        write_log(f"Error: {str(e)}")
        summary={
            "status":"failed",
            "source":str(source_path),
            "destination":str(destination) if destination else None,
            "files_copied":0,
            "error":str(e)
        }
        return summary
    
def generate_report(summary):
    print("======== BACKUP SUMMARY ========")
    
    # If summary is a dictionary, format it into a simple string
    if isinstance(summary, dict):
        report_text = f"Status: {summary.get('status')}\n"
        report_text += f"Source: {summary.get('source')}\n"
        report_text += f"Destination: {summary.get('destination')}\n"
        report_text += f"Error: {summary.get('error')}\n"
    else:
        # If it's already a string (like a validation error), use it directly
        report_text = f"Failed: {summary}\n"
        
    print(report_text)
    
    # Append the report to the file
    with open(config.REPORT_FILE, 'a') as file:
        file.write(report_text + "\n")

if __name__ == "__main__":
    args = get_arguments()
    summary = backing_up(args.source, args.destination, args.dry_run)
    generate_report(summary)

