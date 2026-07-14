from pathlib import Path
from config import categories
import shutil
from datetime import datetime

base_dir=Path(__file__).parent
file_path =base_dir/ "test_files"

def print_everything():
    """Print all filenames in the test_files folder."""
    for path in file_path.iterdir():
        print(path.name)


def find_extension():
    """Print the extension of every file."""
    for path in file_path.iterdir():
        print(path.suffix)


def get_category(file_extension):
    """Return the category of a file based on its extension."""
    for category,extensions in categories.items():
        if file_extension in extensions:
            return category
    return f"Unknown {file_extension}"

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

def categorize_files():
    """Print each filename along with its category."""
    for path in file_path.iterdir():
        extension = path.suffix
        category = get_category(extension)
        print(f"{path.name} -> {category}")

def create_category_folder(category):
    folder_path=file_path/category
    folder_path.mkdir(exist_ok=True)
    print(f"created folder {category}")
    write_log(f"created folder {category}")
    return folder_path

def move_to_folder(source_file,category,dry_run=True):
   
    if dry_run==True:
        print(f"will move {source_file.name} to {category}")
        write_log(f"will move {source_file.name} to {category}")
    else:
        category_folder=create_category_folder(category)
        destination_path=category_folder/source_file.name
        confirm_destination_path=get_available_filename(destination_path)
        shutil.move(str(source_file),str(confirm_destination_path))
        print(f"moved {source_file.name} to {category}\n")
        write_log(f"moved {source_file.name} to {category}")


def organize_files(dry_run=True):
    summary={}
    for item in file_path.iterdir():
        if not item.is_file():
            continue
        extension = item.suffix
        category = get_category(extension)
        if category in summary:
            summary[category]+=1
        else:
            summary[category]=1
        move_to_folder(item, category, dry_run=dry_run)
    print("all the damn files organized successfully")
    print("summary")
    for category,count in summary.items():
        print(f"{category}: {count}")   

    """
    
    if dry_run==False:
        for item in file_path.iterdir():
            if not item.is_file():
                        continue
        extension=item.suffix
        category=get_category(extension)
        destination=create_category_folder(category)
        move_to_folder(item,category,dry_run=False)
    else:   
        for item in file_path.iterdir():
            if not item.is_file():
                continue
            extension=item.suffix
            category=get_category(extension)
            move_to_folder(item,category,dry_run=True)
    print("all tfhe damn files organized successfully")
    """


organize_files(dry_run=True)


""""
print("Files:")
print_everything()


print("\nExtensions:")
find_extension()

print("\nCategories:")
categorize_files()
         """

def write_log(message):
    with open("organizer.log","a") as file:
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
    return new_name
        
