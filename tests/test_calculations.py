from app.calculations import bmi_result, calorie_result

def test_bmi_known_value():
    result = bmi_result(70, 175)
    assert result["bmi"] == 22.9
    assert result["category"] == "Healthy range"

def test_bmi_obesity_category():
    assert bmi_result(100, 170)["category"] == "Obesity range"

def test_calories_male():
    result = calorie_result("male", 25, 70, 175, "moderate")
    assert result["bmr_kcal"] == 1674
    assert result["maintenance_kcal"] > result["bmr_kcal"]

def test_calories_female():
    result = calorie_result("female", 25, 60, 165, "light")
    assert result["bmr_kcal"] > 0
    assert result["maintenance_kcal"] > result["bmr_kcal"]

from app.calculations import body_fat_navy

def test_male_body_fat_estimate_is_finite():
    result = body_fat_navy("male", 175, 38, 90)
    assert 0 < result["estimated_body_fat_percent"] < 70

def test_female_requires_hip_measurement():
    try:
        body_fat_navy("female", 165, 32, 80)
    except ValueError as exc:
        assert "Hip" in str(exc)
    else:
        raise AssertionError("Expected hip measurement validation")
