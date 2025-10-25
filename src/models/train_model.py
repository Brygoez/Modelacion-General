"""Entrenamiento base (regresión lineal) y guardado del modelo."""
from pathlib import Path
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

PROCESSED = Path("data/processed")
MODELS = Path("models")
MODELS.mkdir(exist_ok=True)

def main(test_size: float = 0.2, seed: int = 42):
    df = pd.read_csv(PROCESSED / "toy_features.csv")
    X = df[["x1", "x2", "x1_x2"]]
    y = df["y"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=seed)
    model = LinearRegression().fit(X_train, y_train)
    preds = model.predict(X_test)
    print("RMSE:", mean_squared_error(y_test, preds, squared=False))
    print("R2:", r2_score(y_test, preds))
    joblib.dump(model, MODELS / "linear_reg.joblib")
    print("Modelo guardado en models/linear_reg.joblib")

if __name__ == "__main__":
    main()
