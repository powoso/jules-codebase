import sys
import os

# Add src to path so we can import docgen
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from docgen.scanner import Scanner

def test_scanner():
    print("Testing Scanner...")
    # Scan the current directory
    scanner = Scanner(root_dir='.')
    files = scanner.scan()

    print(f"Found {len(files)} files:")
    for f in files:
        print(f)

if __name__ == "__main__":
    test_scanner()
