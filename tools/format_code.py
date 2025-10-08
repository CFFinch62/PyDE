#!/usr/bin/env python3
"""
Code formatting and linting script.
This script uses black for formatting and pylint for linting.
"""

import os
import sys
import subprocess
from pathlib import Path

def run_command(command, description):
    """Run a command and print its output."""
    print(f"\n=== {description} ===")
    try:
        result = subprocess.run(command, capture_output=True, text=True)
        if result.stdout:
            print(result.stdout)
        if result.stderr:
            print(result.stderr, file=sys.stderr)
        return result.returncode == 0
    except Exception as e:
        print(f"Error running {command[0]}: {e}", file=sys.stderr)
        return False

def main():
    """Main function to format and lint code."""
    # Get the project root directory
    project_root = Path(__file__).parent.parent.absolute()
    
    # Change to project root
    os.chdir(project_root)
    
    # Format code with black
    black_success = run_command(
        ["black", "."],
        "Formatting code with black"
    )
    
    # Lint code with pylint
    pylint_success = run_command(
        ["pylint", "pyde.py", "ui/", "helpers/", "data_files/"],
        "Linting code with pylint"
    )
    
    # Return success if both commands succeeded
    return black_success and pylint_success

if __name__ == "__main__":
    sys.exit(0 if main() else 1) 