import os
import re

class FileScanner:

    def scan_files(self, pattern=".*"):

        folder = "sample_files"

        files = []

        for file in os.listdir(folder):

            if re.match(pattern, file):
                files.append(file)

        return files