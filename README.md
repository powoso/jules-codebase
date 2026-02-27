# DocGen - Codebase Documentation Generator

DocGen is a powerful, lightweight tool that automatically scans your entire codebase, analyzes its architecture, and generates comprehensive documentation. It produces a **README**, **API Documentation**, **Architecture Diagrams**, and an **Onboarding Guide** in seconds.

## Features

- **Automated Scanning**: Traverses your directory structure while respecting `.gitignore` rules.
- **Smart Analysis**:
    - Detects programming languages (Python, JavaScript, etc.).
    - Parses dependency files (`requirements.txt`, `package.json`).
    - Extracts Python classes and functions using AST parsing.
- **Comprehensive Output**:
    - `README.md`: Project overview and file tree structure.
    - `API_DOCS.md`: Detailed API reference for Python modules.
    - `ARCHITECTURE.md`: Mermaid.js class diagrams visualizing relationships.
    - `ONBOARDING.md`: Setup instructions based on detected stack.
- **Dual Interface**:
    - **CLI**: Fast and scriptable command-line usage.
    - **Web UI**: Beautiful Streamlit interface for interactive generation and visualization.

## Installation on macOS

### Prerequisites
- Python 3.8+
- `pip` (Python package installer)

### Steps

1.  **Clone the Repository**:
    ```bash
    git clone https://github.com/yourusername/docgen.git
    cd docgen
    ```

2.  **Create a Virtual Environment (Recommended)**:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

### 1. Command Line Interface (CLI)

Run the tool directly from your terminal to generate documentation files in a specific output directory.

```bash
# syntax: python3 src/docgen/main.py <path_to_codebase> --output <output_directory>

# Example: Scan the current directory and output to ./docs
python3 src/docgen/main.py . --output ./docs
```

### 2. Web Interface (Streamlit)

Launch the interactive web app to view and generate documentation in your browser.

```bash
streamlit run src/docgen/app.py
```

This will open a local server (usually at `http://localhost:8501`). Enter the path to your project in the sidebar and click "Generate Documentation".

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License
