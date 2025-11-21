import sys
import os
from utils import helper
from utils.parser import parse_data

def main():
    """Main entry point."""
    data = helper.process()
    result = parse_data(data)
    print(result)

if __name__ == "__main__":
    main()

