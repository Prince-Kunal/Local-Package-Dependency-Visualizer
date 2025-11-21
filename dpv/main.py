#!/usr/bin/env python3
"""
Main executable script for Week 1 prototype.
Scans a project directory and prints all import statements found.
"""

import sys
from pathlib import Path

from .scanner import iter_py_files
from .parser import extract_imports


def main():
    """
    Main entry point for the import scanner.
    Scans a directory and prints import results file by file.
    """
    if len(sys.argv) < 2:
        print("Usage: python -m dpv.main <project_directory>")
        sys.exit(1)
    
    project_root = Path(sys.argv[1])
    
    if not project_root.exists():
        print(f"Error: Directory '{project_root}' does not exist.")
        sys.exit(1)
    
    if not project_root.is_dir():
        print(f"Error: '{project_root}' is not a directory.")
        sys.exit(1)
    
    # Scan and process all Python files
    for py_file in iter_py_files(project_root):
        imports = extract_imports(py_file)
        
        if imports:
            # Print file header
            print(f"--- file: {py_file} ---")
            
            # Print each import record
            for record in imports:
                names_str = str(record.names) if record.names else "[]"
                print(f"({record.typ}, \"{record.module}\", {names_str}, {record.lineno})")
            
            print()  # Empty line between files


if __name__ == "__main__":
    main()

