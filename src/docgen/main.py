import argparse
import os
import sys

# Ensure we can import modules if running as a script
if __name__ == "__main__" and __package__ is None:
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))
    __package__ = "src.docgen"

from .core import generate_docs

def main():
    parser = argparse.ArgumentParser(description="Codebase Documentation Generator")
    parser.add_argument("path", help="Path to the codebase to scan", default=".")
    parser.add_argument("--output", help="Output directory for documentation", default="./docs")

    args = parser.parse_args()

    source_path = os.path.abspath(args.path)
    output_dir = os.path.abspath(args.output)

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    docs = generate_docs(source_path)

    for filename, content in docs.items():
        with open(os.path.join(output_dir, filename), 'w') as f:
            f.write(content)
        print(f"Created {filename}")

    print(f"Documentation generated in {output_dir}")

if __name__ == "__main__":
    main()
