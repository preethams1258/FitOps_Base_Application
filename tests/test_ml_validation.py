from app.ml_validation import validate_model

def test_ml_model_validation_gate_passes():
    result = validate_model()
    assert result["passed"], f"ML validation failed: {result}"
    assert result["feature_count"] == 5
    assert result["mae_kcal"] <= result["max_allowed_mae_kcal"]
