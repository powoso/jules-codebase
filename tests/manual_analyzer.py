import sys
import os

# Add src to path so we can import docgen
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from docgen.analyzer import Analyzer
from docgen.scanner import Scanner

def test_analyzer():
    print("Testing Analyzer...")
    # Scan current directory first
    scanner = Scanner(root_dir='.')
    files = scanner.scan()

    analyzer = Analyzer(files)
    result = analyzer.analyze()

    print("Languages Detected:", result['languages'])
    print("Dependencies Found:", len(result['dependencies']))
    print("API Structure:", result['api'].keys())

if __name__ == "__main__":
    test_analyzer()
