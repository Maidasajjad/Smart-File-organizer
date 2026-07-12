import os

class DuplicateHandler:

    def get_unique_name(self, destination):

        if not os.path.exists(destination):
            return destination

        filename = os.path.basename(destination)
        name, extension = os.path.splitext(filename)
        folder = os.path.dirname(destination)

        counter = 1

        while True:
            new_name = f"{name}({counter}){extension}"
            new_path = os.path.join(folder, new_name)

            if not os.path.exists(new_path):
                return new_path

            counter += 1