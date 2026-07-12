from concurrent.futures import ThreadPoolExecutor

from scanner import FileScanner
from organizer import FileOrganizer
from mover import FileMover
from report import ReportGenerator

scanner = FileScanner()
organizer = FileOrganizer()
mover = FileMover()
report = ReportGenerator()

pattern = input("Enter file pattern (Example: .* , .*\\.txt , .*\\.pdf): ")

files = scanner.scan_files(pattern)

def organize_file(file):
    category = organizer.get_category(file)
    mover.move_file(file, category)

with ThreadPoolExecutor() as executor:
    executor.map(organize_file, files)

print("\nAll files organized successfully!")

report.generate_report(len(files), len(files))