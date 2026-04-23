import importlib
import sys


def check_modules(moduls: list[str]) -> int:
    missings = 0
    for modul_name in moduls:
        try:
            modul = importlib.import_module(modul_name)
            if modul_name == "pandas":
                print(f"[OK] {modul_name} ({modul.__version__}) "
                      "- Data manipulation ready")
            elif modul_name == "requests":
                print(f"[OK] {modul_name} ({modul.__version__}) "
                      "- Network access ready")
            elif modul_name == "matplotlib":
                print(f"[OK] {modul_name} ({modul.__version__}) "
                      "- Visualization ready")
            elif modul_name == "numpy":
                print(f"[OK] {modul_name} ({modul.__version__}) "
                      "- Numerical computation ready")
        except ImportError:
            missings += 1
            print(f"[MISSING] {modul_name}")
    return missings


if __name__ == "__main__":
    print("\nLOADING STATUS: Loading programs...\n")
    print("Checking dependencies:")
    moduls = ["pandas", "requests", "matplotlib", "numpy"]
    missings = check_modules(moduls)
    if missings != 0:
        print("\nInstall with pip:")
        print("pip install -r requirements.txt\n")
        print("Install with Poetry:")
        print("poetry install")
        sys.exit()
    else:
        import numpy as np
        import pandas as pd
        import matplotlib.pyplot as plt

        lines = np.linspace(0, 999, 1000)
        rands = np.random.normal(0, 1, 1000)
        signal = np.sin(lines)
        df = pd.DataFrame({"time": lines, "signal": (signal + rands)})

        print("\nAnalyzing Matrix data...")
        print("Processing 1000 data points...")
        print("Generating visualization...")
        plt.figure()
        plt.plot(df["time"].to_numpy(), df["signal"].to_numpy())
        plt.title("Matrix Analysis")
        plt.xlabel("Time")
        plt.ylabel("Signal")
        plt.savefig("matrix_analysis.png")
        plt.close()

        print("\nAnalysis complete!")
        print("Results saved to: matrix_analysis.png")
