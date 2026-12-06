#!/usr/bin/env python3


import importlib.metadata
import sys

# |--GLOBAL CONSTANTS--|
PACKAGES: dict[str, str] = {
    "pandas": "Data manipulation ready",
    "numpy": "Numerical computation ready",
    "matplotlib": "Visualization ready"
}
LOADING: str = "LOADING STATUS: Loading programs..."
ANALYSING: str = "Analyzing Matrix data..."
VISUALIZATION: str = "Generating visualization..."


# |--CODE--|
def check_dependencies() -> list[str]:

    missing_packages: list[str] = []

    print("Checking dependencies:")

    for package, check in PACKAGES.items():
        try:
            version: str = importlib.metadata.version(package)

            print(f"[OK] {package} ({version}) - {check}")

        except importlib.metadata.PackageNotFoundError as p_n_f_e:
            missing_packages.append(package)

            print(f"[MISSING] {package}: {p_n_f_e}")

    return missing_packages


def show_environment() -> None:

    if "pypoetry" in sys.prefix:
        print("Runs with poetry.")
        print(
            "For poetry:\n"
            "- Dependencies declared in pyproject.toml\n"
            "- Exact versions locked in poetry.lock\n"
            "- Virtual environment created and managed automatically"
        )

    elif sys.prefix != sys.base_prefix:
        print("Runs with pip in a venv.")
        print(
            "For pip:\n"
            "- Dependencies listed in requirements.txt\n"
            "- No lock file; versions may differ between installs\n"
            "- Virtual environment created and activated manually"
        )

    else:
        print("Runs in the global env")
        print(
            "Package manager: none detected\n"
            "- Packages installed system-wide, visible to every program"
        )


def main() -> None:

    print(LOADING)
    print()

    dependencies_check: list[str] = check_dependencies()

    if dependencies_check:
        print(
            "To install missing dependencies, run:\n"
            "pip install -r requirements.txt\n"
            "poetry install"
        )

        sys.exit("Cannot proceed without missing dependencies!")

    show_environment()

    import numpy as np
    import pandas as pd

    print()
    print(ANALYSING)

    rng = np.random.default_rng()

    numeric_data = rng.normal(50, 15, 1000)

    data_frame = pd.DataFrame({"signal": numeric_data})

    data_frame_length: int = len(data_frame)
    print(f"Processing {data_frame_length} data points...")

    print(f"Average signal: {data_frame['signal'].mean():.2f}")

    print(f"Signal spread: {data_frame['signal'].std():.2f}")

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    print(VISUALIZATION)

    plt.hist(data_frame["signal"], bins=30)
    plt.title("Signal Strength of Matrix Agents")
    plt.xlabel("Values of the Signal")
    plt.ylabel("Number of Agents")
    plt.savefig("matrix_analysis.png")
    plt.close()

    print("Analysis complete!\nResults saved to: matrix_analysis.png")


# |--IMPORT GUARD--|
if __name__ == "__main__":
    main()
