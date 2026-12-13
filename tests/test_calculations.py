from app.calculations import bmi_result, calorie_result
from app.calculations import bmi_result, calorie_result, body_fat_result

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

def test_body_fat_male():
    result = body_fat_result("male", 175, 85, 38)
    assert result["body_fat_percentage"] > 0
    assert result["method"] == "US Navy circumference method"


def test_body_fat_female():
    result = body_fat_result("female", 165, 75, 32, 95)
    assert result["body_fat_percentage"] > 0


def test_body_fat_invalid_measurements():
    import pytest

    with pytest.raises(ValueError):
        body_fat_result("male", 175, 30, 38)
