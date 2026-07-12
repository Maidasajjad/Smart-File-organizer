import os
import shutil

from config import DESTINATION_FOLDER
from duplicate_handler import DuplicateHandler
from logger import log_message


class FileMover:

    def move_file(self, filename, category):

        try:
            # Source file path
            source = os.path.join("sample_files", filename)

            # Destination folder path
            destination_folder = os.path.join(DESTINATION_FOLDER, category)

            # Create folder if it doesn't exist
            os.makedirs(destination_folder, exist_ok=True)

            # Destination file path
            destination = os.path.join(destination_folder, filename)

            # Handle duplicate file names
            handler = DuplicateHandler()
            destination = handler.get_unique_name(destination)

            # Move file
            shutil.move(source, destination)

            # Log success
            log_message(f"Moved: {filename} -> {category}")

            # Print success message
            print(f"Moved: {filename} -> {category}")

        except Exception as e:

            # Log error
            log_message(f"Error moving {filename}: {e}")

            # Print error
            print(f"Error moving {filename}: {e}")