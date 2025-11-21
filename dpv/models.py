"""
Data models for import records.
"""

from dataclasses import dataclass
from typing import List


@dataclass
class ImportRecord:
    """
    Represents a single import statement found in source code.
    
    Attributes:
        typ: Type of import - "import", "from", or "dynamic"
        module: The module name being imported
        names: List of names imported (empty for regular imports, populated for from-imports)
        lineno: Line number where the import was found
    """
    typ: str  # "import" | "from" | "dynamic"
    module: str
    names: List[str]
    lineno: int

