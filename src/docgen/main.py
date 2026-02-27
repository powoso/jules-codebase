import argparse
import os
import sys

# Ensure we can import modules if running as a script
if __name__ == "__main__" and __package__ is None:
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))
    __package__ = "src.docgen"

from .scanner import Scanner
from .analyzer import Analyzer
from .generators.readme import ReadmeGenerator
from .generators.api import ApiGenerator
from .generators.architecture import ArchitectureGenerator
from .generators.onboarding import OnboardingGenerator

def main():
    parser = argparse.ArgumentParser(description="Codebase Documentation Generator")
    parser.add_argument("path", help="Path to the codebase to scan", default=".")
    parser.add_argument("--output", help="Output directory for documentation", default="./docs")

    args = parser.parse_args()

    source_path = os.path.abspath(args.path)
    output_dir = os.path.abspath(args.output)

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    print(f"Scanning {source_path}...")
    scanner = Scanner(source_path)
    files = scanner.scan()
    print(f"Found {len(files)} files.")

    print("Analyzing codebase...")
    analyzer = Analyzer(files)
    analysis_data = analyzer.analyze()

    print("Generating documentation...")

    # Generate README
    readme_gen = ReadmeGenerator(analysis_data, source_path)
    with open(os.path.join(output_dir, 'README.md'), 'w') as f:
        f.write(readme_gen.generate())
    print("Created README.md")

    # Generate API Docs
    api_gen = ApiGenerator(analysis_data)
    with open(os.path.join(output_dir, 'API_DOCS.md'), 'w') as f:
        f.write(api_gen.generate())
    print("Created API_DOCS.md")

    # Generate Architecture Diagram
    arch_gen = ArchitectureGenerator(analysis_data)
    with open(os.path.join(output_dir, 'ARCHITECTURE.md'), 'w') as f:
        f.write(arch_gen.generate())
    print("Created ARCHITECTURE.md")

    # Generate Onboarding Guide
    onboard_gen = OnboardingGenerator(analysis_data)
    with open(os.path.join(output_dir, 'ONBOARDING.md'), 'w') as f:
        f.write(onboard_gen.generate())
    print("Created ONBOARDING.md")

    print(f"Documentation generated in {output_dir}")

if __name__ == "__main__":
    main()
