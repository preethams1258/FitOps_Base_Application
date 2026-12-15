ACTIVITY = {
    "sedentary": 1.2,
    "light": 1.375,
    "moderate": 1.55,
    "active": 1.725,
    "very_active": 1.9,
}

def bmi_result(weight_kg, height_cm):
    height_m = height_cm / 100.0
    bmi = weight_kg / (height_m * height_m)
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Healthy range"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obesity range"
    return {"bmi": round(bmi, 1), "category": category}

def calorie_result(gender, age, weight_kg, height_cm, activity):
    # Mifflin-St Jeor estimate; educational estimate, not medical advice.
    if gender == "male":
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age + 5
    else:
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age - 161
    tdee = bmr * ACTIVITY[activity]
    return {"bmr_kcal": round(bmr), "maintenance_kcal": round(tdee),
            "activity": activity, "method": "Mifflin-St Jeor"}

import math

def body_fat_result(gender, height_cm, waist_cm, neck_cm, hip_cm=None):
    if gender not in ("male", "female"):
        raise ValueError("Gender must be male or female")

    if min(height_cm, waist_cm, neck_cm) <= 0:
        raise ValueError("Measurements must be positive")

    if gender == "male":
        if waist_cm <= neck_cm:
            raise ValueError("Waist must be greater than neck")
        body_fat = (
            495 / (
                1.0324
                - 0.19077 * math.log10(waist_cm - neck_cm)
                + 0.15456 * math.log10(height_cm)
            )
        ) - 450
    else:
        if hip_cm is None or hip_cm <= 0:
            raise ValueError("Valid hip measurement is required")
        if waist_cm + hip_cm <= neck_cm:
            raise ValueError("Invalid measurements")
        body_fat = (
            495 / (
                1.29579
                - 0.35004 * math.log10(waist_cm + hip_cm - neck_cm)
                + 0.22100 * math.log10(height_cm)
            )
        ) - 450

    return {
        "body_fat_percentage": round(body_fat, 1),
        "method": "US Navy circumference method"
    }