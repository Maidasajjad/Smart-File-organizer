class ReportGenerator:

    def generate_report(self, scanned, moved):

        print("\n" + "=" * 35)
        print("Smart File Organizer Report")
        print("=" * 35)
        print(f"Files Scanned : {scanned}")
        print(f"Files Moved   : {moved}")
        print("=" * 35)