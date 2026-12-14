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

def body_fat_navy(gender, height_cm, neck_cm, waist_cm, hip_cm=None):
    # US Navy circumference estimate; all dimensions converted to inches.
    inch = 2.54
    h, n, w = height_cm/inch, neck_cm/inch, waist_cm/inch
    if gender == "male":
        if w <= n:
            raise ValueError("Waist must be greater than neck for this estimate.")
        pct = 86.010 * math.log10(w-n) - 70.041 * math.log10(h) + 36.76
    else:
        if hip_cm is None:
            raise ValueError("Hip measurement is required for the female estimate.")
        hip = hip_cm/inch
        if w + hip <= n:
            raise ValueError("Waist plus hip must be greater than neck.")
        pct = 163.205 * math.log10(w+hip-n) - 97.684 * math.log10(h) - 78.387
    return {"estimated_body_fat_percent": round(pct, 1),
            "method": "US Navy circumference estimate",
            "note": "Approximation only; not a clinical measurement."}
