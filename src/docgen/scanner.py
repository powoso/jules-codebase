import os

class Scanner:
    def __init__(self, root_dir, ignore_patterns=None):
        self.root_dir = root_dir
        self.ignore_patterns = ignore_patterns or ['.git', '__pycache__', 'node_modules', '.DS_Store', 'dist', 'build', 'venv', '.env']

    def scan(self):
        file_list = []
        for root, dirs, files in os.walk(self.root_dir):
            # Modify dirs in-place to skip ignored directories
            dirs[:] = [d for d in dirs if d not in self.ignore_patterns]

            for file in files:
                if file not in self.ignore_patterns:
                     file_list.append(os.path.join(root, file))
        return file_list
