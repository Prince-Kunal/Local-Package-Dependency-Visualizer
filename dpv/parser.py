"""
AST parser for extracting import statements from Python source code.
"""

import ast
from pathlib import Path
from typing import List

from .models import ImportRecord


def extract_imports(path: Path) -> List[ImportRecord]:
    """
    Extract all import statements from a Python file using AST parsing.
    
    Handles:
    - ast.Import (import x, import x as y)
    - ast.ImportFrom (from x import y, from .x import y)
    - Dynamic imports: __import__("module") and importlib.import_module("module")
    
    Args:
        path: Path to the Python file to parse
        
    Returns:
        List of ImportRecord objects representing all imports found
    """
    records: List[ImportRecord] = []
    
    try:
        source_code = path.read_text(encoding='utf-8')
        tree = ast.parse(source_code, filename=str(path))
    except (UnicodeDecodeError, SyntaxError, OSError) as e:
        # Skip files that can't be read or parsed
        return records
    
    for node in ast.walk(tree):
        # Handle standard import statements: import x, import x as y
        if isinstance(node, ast.Import):
            for alias in node.names:
                records.append(ImportRecord(
                    typ="import",
                    module=alias.name,
                    names=[alias.asname] if alias.asname else [],
                    lineno=node.lineno
                ))
        
        # Handle from-import statements: from x import y, from .x import y
        elif isinstance(node, ast.ImportFrom):
            module = node.module if node.module else ""
            # Handle relative imports (from .x import y)
            if node.level > 0:
                module = "." * node.level + (module if module else "")
            
            names = []
            if node.names:
                for alias in node.names:
                    names.append(alias.asname if alias.asname else alias.name)
            
            records.append(ImportRecord(
                typ="from",
                module=module,
                names=names,
                lineno=node.lineno
            ))
        
        # Handle dynamic imports: __import__("module")
        elif isinstance(node, ast.Call):
            # Check for __import__("module")
            if (isinstance(node.func, ast.Name) and 
                node.func.id == "__import__" and 
                len(node.args) > 0):
                
                # Handle both ast.Str (Python < 3.8) and ast.Constant (Python 3.8+)
                arg = node.args[0]
                if isinstance(arg, ast.Str):
                    module_name = arg.s
                elif isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                    module_name = arg.value
                else:
                    module_name = None
                
                if module_name:
                    records.append(ImportRecord(
                        typ="dynamic",
                        module=module_name,
                        names=[],
                        lineno=node.lineno
                    ))
            
            # Check for importlib.import_module("module")
            elif (isinstance(node.func, ast.Attribute) and
                  isinstance(node.func.value, ast.Name) and
                  node.func.value.id == "importlib" and
                  node.func.attr == "import_module" and
                  len(node.args) > 0):
                
                # Handle both ast.Str (Python < 3.8) and ast.Constant (Python 3.8+)
                arg = node.args[0]
                if isinstance(arg, ast.Str):
                    module_name = arg.s
                elif isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                    module_name = arg.value
                else:
                    module_name = None
                
                if module_name:
                    records.append(ImportRecord(
                        typ="dynamic",
                        module=module_name,
                        names=[],
                        lineno=node.lineno
                    ))
    
    return records

