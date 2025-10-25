# Modelación — repositorio base

Este es mi punto de partida para **modelación de datos** de forma general (ciencia de datos / ML).  
Incluye una estructura mínima, notebooks, scripts y utilidades para ir desde **ETL → EDA → modelado → validación → reporte**.

## Flujo de trabajo
1. **Ingesta/ETL** (`src/data/make_dataset.py`): cargar, limpiar y guardar en `data/processed/`.
2. **EDA** (`notebooks/01_eda.ipynb`): exploración, visualizaciones, hipótesis.
3. **Features** (`src/features/build_features.py`): ingeniería de variables.
4. **Modelado** (`src/models/train_model.py`): entrenamiento base (sklearn), métricas, persistencia del modelo.
5. **Evaluación** (`notebooks/02_modeling.ipynb`): comparación, validación cruzada, curvas.
6. **Reporte** (`reports/`): gráficas y notas.

## Cómo usar
```bash
# 1) crear entorno
python -m venv .venv && source .venv/bin/activate  # (Windows: .venv\Scripts\Activate.ps1)
pip install -r requirements.txt

# 2) abrir Jupyter
jupyter lab  # o: jupyter notebook

# 3) ejecutar scripts de ejemplo
python src/data/make_dataset.py
python src/features/build_features.py
python src/models/train_model.py
```

## Estructura
```
.
├── data/
│   ├── raw/               # datos crudos (no versionar)
│   └── processed/         # datos limpios (no versionar)
├── notebooks/
│   ├── 01_eda.ipynb
│   └── 02_modeling.ipynb
├── src/
│   ├── data/make_dataset.py
│   ├── features/build_features.py
│   ├── models/train_model.py
│   └── utils/io.py
├── tests/
├── reports/figures/
├── requirements.txt
├── pyproject.toml         # formateo/lint (black, ruff)
├── .gitignore
└── LICENSE
```

## Ideas de temas de modelación (para ir agregando)
- Problemas supervisados vs. no supervisados
- División entrenamiento/validación/test y **leakage**
- Métricas (regresión y clasificación)
- Validación cruzada y **hiperparámetros**
- Interpretabilidad (permutaciones, SHAP)
- Pipeline y reproducibilidad
- Buenas prácticas (semillas, README, tests)

---

_Creado: 2025-10-25_
