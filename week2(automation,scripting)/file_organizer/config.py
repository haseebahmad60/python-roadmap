from pathlib import Path
base_dir = Path(__file__).parent

DEFAULT_FOLDER = base_dir / "test_files"
LOG_FILE = base_dir / "organizer.log"
REPORT_FILE = base_dir / "report.txt"
DEFAULT_DRY_RUN = True  


images = {
    ".jpg",
    ".png",
    ".jpeg",
    ".gif",
    ".svg",  
    ".webp",         
}

documents = {
    ".pdf",
    ".txt",
    ".docx",
    ".pptx",
    ".xlsx",
}

media = {
    ".mp4",
    ".mp3",
    ".mov",
    ".avi",
    ".mkv",
}

archives={
    ".zip",
    ".rar",
    ".7z",
}   

programs={
    ".exe",
    ".msi",
    ".pkg",
    ".deb",

    ".rpm",
    ".dmg",
}

categories={
    "images":images,
    "documents":documents,
    "media":media,
    "archives":archives,
    "programs":programs,
}


