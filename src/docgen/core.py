import os
import sys

# Ensure relative imports work if this is run as a script (for testing)
if __name__ == "__main__" and __package__ is None:
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))
    __package__ = "src.docgen"

from .scanner import Scanner
from .analyzer import Analyzer
from .generators.readme import ReadmeGenerator
from .generators.api import ApiGenerator
from .generators.architecture import ArchitectureGenerator
from .generators.onboarding import OnboardingGenerator

def generate_docs(source_path):
    """
    Scans the given source path and returns a dictionary of generated documentation content.

    Args:
        source_path (str): The path to the directory to scan.

    Returns:
        dict: A dictionary where keys are filenames (e.g., 'README.md') and values are the file content.
    """
    source_path = os.path.abspath(source_path)
    print(f"Scanning {source_path}...")

    scanner = Scanner(source_path)
    files = scanner.scan()
    print(f"Found {len(files)} files.")

    print("Analyzing codebase...")
    analyzer = Analyzer(files)
    analysis_data = analyzer.analyze()

    print("Generating documentation...")
    docs = {}

    # Generate README
    readme_gen = ReadmeGenerator(analysis_data, source_path)
    docs['README.md'] = readme_gen.generate()

    # Generate API Docs
    api_gen = ApiGenerator(analysis_data)
    docs['API_DOCS.md'] = api_gen.generate()

    # Generate Architecture Diagram
    arch_gen = ArchitectureGenerator(analysis_data)
    docs['ARCHITECTURE.md'] = arch_gen.generate()

    # Generate Onboarding Guide
    onboard_gen = OnboardingGenerator(analysis_data)
    docs['ONBOARDING.md'] = onboard_gen.generate()

    return docs
