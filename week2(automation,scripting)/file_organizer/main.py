import sys
import argparse
from pathlib import Path
import shutil
from datetime import datetime
import config


def parse_arguments():
    parser = argparse.ArgumentParser(description="Organizing files based on their extension.")
    parser.add_argument(
        "folder",
        nargs='?',
        default=config.DEFAULT_FOLDER,
        type=Path,
        help="Path to the folder to organize (default: test_files)"
    )
    parser.add_argument(
        "--dry-run",
        dest="dry_run",
        action="store_true",
        help="Perform a trial run without moving any files"
    )
    parser.add_argument(
        "--no-dry-run",
        dest="dry_run",
        action="store_false",
        help="Disable dry run and actually move the files"
    )
    parser.set_defaults(dry_run=config.DEFAULT_DRY_RUN)
    return parser.parse_args()




def print_everything(folder_path):
    """Print all filenames in the test_files folder."""
    for path in folder_path.iterdir():
        print(path.name)


def find_extension(folder_path):
    """Print the extension of every file."""
    for path in folder_path.iterdir():
        print(path.suffix)


def get_category(file_extension):
    """Return the category of a file based on its extension."""
    for category,extensions in config.categories.items():
        if file_extension in extensions:
            return category
    return "Unknown"

    """"
    if extension in images:
        return "Images"
    elif extension in media:
        return "Media"
    elif extension in documents:
        return "Documents"
    elif extension in archives:
        return "Archives"
    elif extension in programs:
        return "Programs"
    return "Unknown"
    """

def categorize_files(folder_path):
    """Print each filename along with its category."""
    for path in folder_path.iterdir():
        extension = path.suffix.lower()
        category = get_category(extension)
        print(f"{path.name} -> {category}")

def create_category_folder(folder_path,category):
    category_folder=folder_path/category
    already_exist=category_folder.exists()
    category_folder.mkdir(exist_ok=True)
    if already_exist:
        print(f"Folder {category} already exists")
        write_log(f"Folder {category} already exists")
    else:
        print(f"created folder {category}")
        write_log(f"created folder {category}")
    return category_folder

def move_to_folder(folder_path,source_file,category,dry_run=True):
   
    if dry_run==True:
        print(f"will move {source_file.name} to {category}")
        write_log(f"will move {source_file.name} to {category}")
    else:
        category_folder=create_category_folder(folder_path,category)
        destination_path=category_folder/source_file.name
        confirm_destination_path=get_available_filename(destination_path)
        shutil.move(str(source_file),str(confirm_destination_path))
        print(f"moved {source_file.name} to {category}\n")
        write_log(f"moved {source_file.name} to {category}")


def organize_files(folder_path, dry_run=True):
    summary = {}
    write_log("----Run Started--------")
    for item in folder_path.iterdir():
        if not item.is_file():
            continue
        extension = item.suffix.lower()
        category = get_category(extension)
        if category in summary:
            summary[category]+=1
        else:
            summary[category]=1
        move_to_folder(folder_path,item, category, dry_run=dry_run)
    if dry_run:
        print("dry run will not move the files")
    else:
        print("files are being organized for real this time")
    print("summary")
    total=0
    for category,count in sorted(summary.items()):
        print(f"{category}: {count}")   
        write_log(f"{category}: {count}")
        total+=count    
    print(f"Total files organized: {total}")
    write_log(f"Total files organized: {total}")
    write_log("-----Run Completed------")
    return summary


def generate_report(summary):
    with open(config.REPORT_FILE,'w') as file:
        file.write("Organization Report\n")
        file.write("-"*20 + "\n")
        total=0
        for category,count in sorted(summary.items()):
            file.write(f"{category}: {count}\n")
            total+=count
        file.write(f"Total files organized: {total}\n")
        file.write("-"*20 + "\n")
        file.write("Run Completed\n")
        
       
    
def write_log(message):
    with open(config.LOG_FILE,"a") as file:
        file.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - {message}\n")

def get_available_filename(destination_path):
    counter=0
    if not destination_path.exists():
        return destination_path
    else:
        while True:

            counter += 1
            stem=destination_path.stem
            suffix=destination_path.suffix
            new_name=f"{stem}_{counter}{suffix}"
            new_destination_path=destination_path.parent/new_name
            if not new_destination_path.exists():
                return new_destination_path

        
if __name__=="__main__":
  

    args=parse_arguments()
    folder_path=args.folder
    dry_run=args.dry_run
    if not folder_path.exists():
        print(f"folder {folder_path} does not exist")
        sys.exit(1)
    if not folder_path.is_dir():
        print(f"folder {folder_path} is not a directory")
        sys.exit(1)
    summary=organize_files(folder_path,dry_run=dry_run)
    generate_report(summary)
    write_log(f"organized files in {folder_path}")
    print(f"organized files in {folder_path}")
    


    