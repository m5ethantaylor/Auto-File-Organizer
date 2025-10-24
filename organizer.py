import os
import shutil
import argparse

# Define the mapping of file extensions to directory names.
# You can easily add more to customize it.
DEST_DIRS = {
    # Images
    ".jpg": "Images", ".jpeg": "Images", ".png": "Images", ".gif": "Images",
    ".bmp": "Images", ".svg": "Images", ".webp": "Images",
    # Documents
    ".pdf": "Documents", ".docx": "Documents", ".doc": "Documents",
    ".txt": "Documents", ".pptx": "Documents", ".xlsx": "Documents",
    # Audio
    ".mp3": "Audio", ".wav": "Audio", ".ogg": "Audio", ".m4a": "Audio",
    # Video
    ".mp4": "Videos", ".mov": "Videos", ".avi": "Videos", ".mkv": "Videos",
    # Archives
    ".zip": "Archives", ".rar": "Archives", ".7z": "Archives", ".tar": "Archives",
    # Scripts & Code
    ".py": "Code", ".js": "Code", ".html": "Code", ".css": "Code", ".java": "Code",
    # Other
    ".exe": "Executables", ".msi": "Executables",
}

def organize_directory(path):
    """
    Organizes files in a given directory into subfolders based on their extension.

    :param path: The absolute or relative path to the directory to organize.
    """
    if not os.path.isdir(path):
        print(f"Error: Directory '{path}' not found.")
        return

    print(f"Scanning directory: {path}\n")

    # Iterate over all the files and directories in the given path
    for item_name in os.listdir(path):
        item_path = os.path.join(path, item_name)

        # Skip if it's a directory
        if os.path.isdir(item_path):
            continue

        # Get the file extension
        _, file_extension = os.path.splitext(item_name)
        file_extension = file_extension.lower()

        # Determine the destination directory
        dest_dir_name = DEST_DIRS.get(file_extension, "Other")
        dest_path = os.path.join(path, dest_dir_name)

        # Create the destination directory if it doesn't exist
        os.makedirs(dest_path, exist_ok=True)

        # Move the file to the destination directory
        try:
            shutil.move(item_path, os.path.join(dest_path, item_name))
            print(f"Moved: '{item_name}' -> {dest_dir_name}/")
        except Exception as e:
            print(f"Error moving '{item_name}': {e}")

    print("\nOrganization complete!")

def main():
    """Main function to parse arguments and start the organization."""
    parser = argparse.ArgumentParser(
        description="Organize files in a directory into subfolders based on file extension."
    )
    parser.add_argument(
        "directory",
        type=str,
        help="The path to the directory you want to organize."
    )
    args = parser.parse_args()
    
    organize_directory(args.directory)

if __name__ == "__main__":
    main()
