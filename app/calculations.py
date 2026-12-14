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

