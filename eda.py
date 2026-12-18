import os
import pandas as pd
import matplotlib.pyplot as plt
from Data import CSV_PATH, TARGET

def main_eda(path=CSV_PATH, target=TARGET):
    df = pd.read_csv(path)

    print(f"Examples: {len(df)}")
    print(f"Input features: {df.shape[1] - 1}")
    print("\nColumn types:")
    print(df.dtypes.to_string())
    print("\nClass balance:")
    counts = df[target].value_counts().sort_index()
    for cls, n in counts.items():
        print(f"  class {cls}: {n} ({n / len(df):.1%})")

    print("\nMissing values (NaN):")
    print(df.isna().sum().to_string())
    print(f"Total NaN: {df.isna().sum().sum()}")
    
    # Hidden missing (zeros) "from searching online there is no zeros in these 2 columns"
    for col in ("Cholesterol", "RestingBP"):
        print(f"Zeros in {col}: {(df[col] == 0).sum()} (0 is not a real value -> hidden missing)")

    ax = counts.plot(kind="bar", color=["tab:blue", "tab:red"], rot=0)
    # rot=0 to make 0 and 1 class (correct position)

    ax.set_xlabel(target)
    ax.set_ylabel("Number of samples")
    ax.set_title("Class distribution")

    for i, v in enumerate(counts.values):
        ax.text(i, v, str(v), ha="center", va="bottom")

    plt.tight_layout() # prvent overlapping
    plt.show()

if __name__ == "__main__":
    main_eda()
