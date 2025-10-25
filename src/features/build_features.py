"""Ejemplo simple de ingeniería de variables."""
from pathlib import Path
import pandas as pd

PROCESSED = Path("data/processed")

def main():
    df = pd.read_csv(PROCESSED / "toy.csv")
    df["x1_x2"] = df["x1"] * df["x2"]
    df.to_csv(PROCESSED / "toy_features.csv", index=False)
    print("OK -> data/processed/toy_features.csv", df.shape)

if __name__ == "__main__":
    main()
