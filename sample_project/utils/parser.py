import re
from .sub import clean
import importlib

def parse_data(data):
    """Parse data."""
    # Dynamic import examples
    module_x = __import__("module_x")
    dynamic_module = importlib.import_module("dynamic_module")
    return clean(data)

