"""Ejemplo: genera un dataset sintético para arrancar el flujo."""
from pathlib import Path
import numpy as np
import pandas as pd

RAW = Path("data/raw")
PROCESSED = Path("data/processed")
PROCESSED.mkdir(parents=True, exist_ok=True)

def main(seed: int = 42, n: int = 300):
    rng = np.random.default_rng(seed)
    X1 = rng.normal(0, 1, n)
    X2 = rng.uniform(-2, 2, n)
    noise = rng.normal(0, 0.5, n)
    y = 3 * X1 - 1.5 * X2 + noise
    df = pd.DataFrame({"x1": X1, "x2": X2, "y": y})
    df.to_csv(PROCESSED / "toy.csv", index=False)
    print("OK -> data/processed/toy.csv", df.shape)

if __name__ == "__main__":
    main()
