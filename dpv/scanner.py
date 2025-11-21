"""
File scanner for recursively finding Python files in a project.
"""

from pathlib import Path
from typing import Iterator


def iter_py_files(root: Path) -> Iterator[Path]:
    """
    Recursively iterate over all .py files in a directory tree.
    
    Safely skips:
    - venv directories
    - .git directories
    - __pycache__ directories
    - Hidden folders (starting with .)
    
    Args:
        root: Root directory to scan
        
    Yields:
        Path objects for each .py file found
    """
    if not root.exists() or not root.is_dir():
        return
    
    # Patterns to skip
    skip_patterns = {'venv', '.git', '__pycache__'}
    
    for path in root.rglob('*.py'):
        # Skip if any parent directory matches skip patterns
        should_skip = False
        for parent in path.parents:
            if parent.name in skip_patterns or parent.name.startswith('.'):
                should_skip = True
                break
        
        # Also check if the root itself is a hidden directory
        if root.name.startswith('.') and root.name != '.':
            should_skip = True
        
        if not should_skip:
            yield path

