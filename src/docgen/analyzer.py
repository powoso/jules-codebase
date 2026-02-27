import os
import ast
import json

class Analyzer:
    def __init__(self, file_list):
        self.file_list = file_list
        self.languages = set()
        self.dependencies = []
        self.api_structure = {}

    def analyze(self):
        for file_path in self.file_list:
            self._detect_language(file_path)
            # Only parse dependencies if we actually find a dependency file
            if os.path.basename(file_path) in ['requirements.txt', 'package.json']:
                 self._parse_dependencies(file_path)

            # API extraction logic
            if file_path.endswith('.py'):
                 self._extract_api(file_path)

        return {
            "languages": list(self.languages),
            "dependencies": self.dependencies,
            "api": self.api_structure
        }

    def _detect_language(self, file_path):
        ext = os.path.splitext(file_path)[1]
        if ext == '.py':
            self.languages.add('Python')
        elif ext == '.js':
            self.languages.add('JavaScript')
        elif ext == '.ts':
            self.languages.add('TypeScript')
        elif ext == '.java':
            self.languages.add('Java')
        elif ext == '.cpp' or ext == '.c':
            self.languages.add('C/C++')
        # Add more extensions as needed

    def _parse_dependencies(self, file_path):
        filename = os.path.basename(file_path)
        if filename == 'requirements.txt':
            try:
                with open(file_path, 'r') as f:
                    for line in f:
                        line = line.strip()
                        if line and not line.startswith('#'):
                            self.dependencies.append(line)
            except Exception as e:
                print(f"Error parsing requirements.txt: {e}")
        elif filename == 'package.json':
            try:
                with open(file_path, 'r') as f:
                    data = json.load(f)
                    deps = data.get('dependencies', {})
                    dev_deps = data.get('devDependencies', {})
                    for dep, version in {**deps, **dev_deps}.items():
                        self.dependencies.append(f"{dep} ({version})")
            except Exception as e:
                print(f"Error parsing package.json: {e}")

    def _extract_api(self, file_path):
        if file_path.endswith('.py'):
            try:
                with open(file_path, 'r') as f:
                    tree = ast.parse(f.read(), filename=file_path)

                module_name = os.path.basename(file_path)
                # Store relative path for better context
                self.api_structure[module_name] = {'classes': [], 'functions': []}

                for node in ast.walk(tree):
                    if isinstance(node, ast.ClassDef):
                        methods = [n.name for n in node.body if isinstance(n, ast.FunctionDef)]
                        self.api_structure[module_name]['classes'].append({
                            'name': node.name,
                            'docstring': ast.get_docstring(node),
                            'methods': methods
                        })

                # Iterate top-level nodes for functions
                for node in tree.body:
                    if isinstance(node, ast.FunctionDef):
                        self.api_structure[module_name]['functions'].append({
                            'name': node.name,
                            'docstring': ast.get_docstring(node)
                        })

            except Exception as e:
                print(f"Error parsing Python file {file_path}: {e}")
