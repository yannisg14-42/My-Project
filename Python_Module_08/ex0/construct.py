#!/usr/bin/env python3


import os
import site
import sys

# |-- GLOBAL CONSTANTS--|
OUTSIDE_MATRIX: str = "You're still plugged in"
IN_MATRIX: str = "Welcome to the construct"
VENV: str = "Virtual Environment:"
VENV_PATH: str = "Environment Path:"
WARNING: str = (
    "WARNING: You're in the global environment!\n"
    "The machines can see everything you install."
)
INSTRUCTIONS: str = (
    "To enter the construct, run:\n"
    "python -m venv matrix_env\n"
    "source matrix_env/bin/activate # On Unix\n"
    "matrix_env\\Scripts\\activate # On Windows\n\n"
    "Then run this program again."
)
SUCCESS: str = (
    "SUCCESS: You're in an isolated environment!\n"
    "Safe to install packages without affecting\n"
    "the global system."
)


# |-- CODE --|
def main() -> None:

    if sys.prefix == sys.base_prefix:
        print(f"MATRIX STATUS: {OUTSIDE_MATRIX}")
        print()

        print(f"Current Python: {sys.executable}")

        print(f"{VENV} None detected")
        print()

        print(WARNING)
        print()

        print(INSTRUCTIONS)

    else:
        print(f"MATRIX STATUS: {IN_MATRIX}")
        print()

        print(f"Current Python: {sys.executable}")

        print(f"{VENV} {os.path.basename(sys.prefix)}")
        print(f"{VENV_PATH} {sys.prefix}")
        print()

        print(SUCCESS)
        print()

        all_paths: list[str] = site.getsitepackages()

        for path in all_paths:
            if path.endswith("site-packages"):
                correct_path: str = path
                break

        else:
            correct_path = "No path ending with 'site-packages' found."

        print(f"Package installation path:\n{correct_path}")


# |--IMPORT GUARD--|
if __name__ == "__main__":

    main()
