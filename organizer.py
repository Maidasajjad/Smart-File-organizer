import os

class FileOrganizer:

    def __init__(self):
        self.file_types = {
            ".jpg": "Images",
            ".jpeg": "Images",
            ".png": "Images",

            ".pdf": "PDFs",

            ".txt": "Documents",
            ".docx": "Documents",

            ".mp3": "Audio",

            ".mp4": "Videos",

            ".zip": "Archives"
        }

    def get_category(self, filename):
        extension = os.path.splitext(filename)[1].lower()
        return self.file_types.get(extension, "Others")