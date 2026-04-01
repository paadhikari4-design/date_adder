import os
import sys
from datetime import datetime

def add_date_to_filenames(directory="test_files"):
    """
    Prepends today's date (YYYY-MM-DD) to all filenames in the given directory.
    """
    # Get today's date in YYYY-MM-DD format
    today_str = datetime.now().strftime("%Y-%m-%d")
    
    # Check if the directory exists
    if not os.path.exists(directory):
        print(f"Error: Directory '{directory}' does not exist.")
        return

    # List all files in the directory
    files = os.listdir(directory)
    
    # Filter out directories and the script itself (if it happens to be in the same folder)
    files_to_rename = [f for f in files if os.path.isfile(os.path.join(directory, f))]
    
    if not files_to_rename:
        print(f"No files found in '{directory}' to rename.")
        return

    print(f"Adding date prefix '{today_str}' to {len(files_to_rename)} files in '{directory}'...")

    for filename in files_to_rename:
        # Avoid double-prepending if the date is already there
        if filename.startswith(today_str):
            print(f"Skipping '{filename}' (already has date prefix).")
            continue
            
        old_path = os.path.join(directory, filename)
        new_filename = f"{today_str}_{filename}"
        new_path = os.path.join(directory, new_filename)
        
        try:
            os.rename(old_path, new_path)
            print(f"Renamed: '{filename}' -> '{new_filename}'")
        except Exception as e:
            print(f"Error renaming '{filename}': {e}")

if __name__ == "__main__":
    # Allow the user to specify a directory via command line, or default to './test_files'
    target_dir = sys.argv[1] if len(sys.argv) > 1 else "test_files"
    add_date_to_filenames(target_dir)
