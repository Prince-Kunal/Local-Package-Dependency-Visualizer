# Local Package Dependency Visualizer

Week 1 Prototype: AST Import Scanner

## Overview

This is the Week 1 working prototype of a tool for visualizing local package dependencies. The current version focuses solely on scanning Python files and extracting import statements using AST parsing.

## Features (Week 1)

- Recursively scans project directories for `.py` files
- Parses Python source code using AST
- Extracts import statements:
  - Standard imports: `import x`, `import x as y`
  - From-imports: `from x import y`, `from .x import y`
  - Dynamic imports: `__import__("module")`, `importlib.import_module("module")`
- Safely skips `venv`, `.git`, `__pycache__`, and hidden directories
- Outputs structured import records

## Package Structure

```
dpv/
    __init__.py      # Package initialization
    models.py        # ImportRecord dataclass
    scanner.py       # File scanning utilities
    parser.py        # AST parsing and import extraction
    main.py          # Executable script
```

## Requirements

- Python 3.7+ (uses standard library only)
- No external dependencies required

## Installation

No installation needed. The package can be run directly from the project directory.

## Usage

### Basic Usage

Run the scanner on a project directory:

```bash
python -m dpv.main <project_directory>
```

### Example

```bash
python -m dpv.main /path/to/your/project
```

### Output Format

The tool prints import results file by file in the following format:

```
--- file: project/utils/parser.py ---
(import, "os", [], 1)
(from, ".sub", ["clean"], 4)
(dynamic, "module_x", [], 12)

--- file: project/main.py ---
(import, "sys", [], 1)
(from, "utils", ["helper"], 3)
```

Each import record shows:
- Type: `"import"`, `"from"`, or `"dynamic"`
- Module name: The module being imported
- Names: List of imported names (empty for regular imports)
- Line number: Where the import was found

## Module Documentation

### `models.py`

Defines the `ImportRecord` dataclass:
- `typ`: Import type ("import" | "from" | "dynamic")
- `module`: Module name
- `names`: List of imported names
- `lineno`: Line number

### `scanner.py`

- `iter_py_files(root: Path)`: Recursively finds all `.py` files, skipping excluded directories

### `parser.py`

- `extract_imports(path: Path)`: Parses a Python file and returns a list of `ImportRecord` objects

### `main.py`

- Main entry point that orchestrates scanning and parsing

## Limitations (Week 1)

- No graph building
- No cycle detection
- No dead code analysis
- No CLI interface (basic command-line arguments only)
- Does not execute or import user code (safe AST parsing only)

## Sample Output

For a sample project with the following structure:

```
sample_project/
    main.py
    utils/
        helper.py
```

**main.py:**
```python
import sys
from utils import helper

def main():
    pass
```

**utils/helper.py:**
```python
import os
from .sub import clean
```

Running `python -m dpv.main sample_project` would produce:

```
--- file: sample_project/main.py ---
(import, "sys", [], 1)
(from, "utils", ["helper"], 2)

--- file: sample_project/utils/helper.py ---
(import, "os", [], 1)
(from, ".sub", ["clean"], 2)
```

## Next Steps (Future Weeks)

- Graph builder for dependency relationships
- Cycle detection algorithms
- Dead code analysis
- Enhanced CLI with options and formatting
- Visualization output
