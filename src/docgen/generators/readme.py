import os

class ReadmeGenerator:
    def __init__(self, analysis_data, root_dir):
        self.analysis_data = analysis_data
        self.root_dir = root_dir

    def generate(self):
        languages = ", ".join(self.analysis_data.get('languages', []))
        dependencies = "\n".join([f"- {d}" for d in self.analysis_data.get('dependencies', [])])

        # Build project structure tree
        tree_structure = self._generate_tree(self.root_dir, ignore_patterns=['__pycache__', '.git', 'node_modules', 'docs', 'venv', '.DS_Store'])

        content = f"""# Project Documentation

## Overview
This project is built using: **{languages}**.

## Project Structure
```
{tree_structure}
```

## Dependencies
{dependencies if dependencies else "No explicit dependencies detected."}

## Getting Started
See [ONBOARDING.md](ONBOARDING.md) for setup instructions.
"""
        return content

    def _generate_tree(self, startpath, max_depth=2, ignore_patterns=None):
        if ignore_patterns is None:
            ignore_patterns = []

        tree = []
        startpath = os.path.abspath(startpath)
        base_level = startpath.count(os.sep)

        for root, dirs, files in os.walk(startpath):
            # Modify dirs in-place to skip ignored directories
            dirs[:] = [d for d in dirs if d not in ignore_patterns]

            level = root.count(os.sep) - base_level
            if level > max_depth:
                # Still need to traverse to find deeper files if we want, but for tree visualization we stop here?
                # Actually os.walk continues, we just don't print.
                continue

            indent = '  ' * level
            tree.append(f"{indent}{os.path.basename(root)}/")
            subindent = '  ' * (level + 1)
            for f in files:
                if f not in ignore_patterns and not f.endswith('.pyc'):
                    tree.append(f"{subindent}{f}")

        return "\n".join(tree)
