"""Lightweight, deterministic ML validation gate for the DevOps demonstration.

The production-facing calorie estimate remains the documented Mifflin-St Jeor
formula. This model is a small regression demo trained on formula-derived
synthetic examples; it is not a clinical predictor.
"""
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

FEATURES = ["age", "weight_kg", "height_cm", "sex_code", "activity_factor"]

def _dataset():
    rng = np.random.default_rng(42)
    n = 500
    age = rng.integers(18, 81, n)
    weight = rng.uniform(45, 130, n)
    height = rng.uniform(145, 205, n)
    sex = rng.integers(0, 2, n)
    activity = rng.choice([1.2, 1.375, 1.55, 1.725, 1.9], n)
    bmr = 10*weight + 6.25*height - 5*age + np.where(sex == 1, 5, -161)
    y = bmr * activity
    X = np.column_stack([age, weight, height, sex, activity])
    return X, y

def validate_model():
    X, y = _dataset()
    x_train, x_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42
    )
    model = RandomForestRegressor(n_estimators=120, random_state=42, n_jobs=1)
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    mae = float(mean_absolute_error(y_test, predictions))
    # Broad, deterministic quality gate for this synthetic demonstration model.
    threshold = 145.0  # INTENTIONAL DEMO FAULT: forces ML validation failure
    passed = bool(np.isfinite(predictions).all() and mae <= threshold
                  and model.n_features_in_ == len(FEATURES))
    return {"passed": passed, "mae_kcal": round(mae, 2),
            "max_allowed_mae_kcal": threshold, "feature_count": int(model.n_features_in_),
            "model": "RandomForestRegressor", "dataset": "synthetic formula-derived demo",
            "note": "Demonstration validation only; not a clinical prediction model."}
