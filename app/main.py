import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from .calculations import bmi_result, calorie_result
from .ml_validation import validate_model

app = FastAPI(title="FitOps AI", version=os.getenv("APP_VERSION", "1.0.0"))
origins = os.getenv("CORS_ORIGINS", "http://localhost:5173").split(",")
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=False,
                   allow_methods=["GET", "POST"], allow_headers=["Content-Type"])

class Profile(BaseModel):
    gender: str = Field(pattern="^(male|female)$")
    age: int = Field(ge=18, le=100)
    weight_kg: float = Field(gt=0, le=350)
    height_cm: float = Field(gt=0, le=250)
    activity: str = Field(default="moderate", pattern="^(sedentary|light|moderate|active|very_active)$")

@app.get("/api/health")
def health():
    return {"status": "ok", "version": app.version}

@app.post("/api/bmi")
def bmi(p: Profile):
    return bmi_result(p.weight_kg, p.height_cm)

@app.post("/api/calories")
def calories(p: Profile):
    return calorie_result(p.gender, p.age, p.weight_kg, p.height_cm, p.activity)

@app.get("/api/ml/validation")
def model_status():
    return validate_model()

@app.get("/")
def index():
    return FileResponse("frontend/index.html")

app.mount("/assets", StaticFiles(directory="frontend"), name="assets")

from pydantic import BaseModel, Field
from .calculations import body_fat_navy

class BodyFatProfile(BaseModel):
    gender: str = Field(pattern="^(male|female)$")
    age: int = Field(ge=18, le=100)
    weight_kg: float = Field(gt=0, le=350)
    height_cm: float = Field(gt=0, le=250)
    neck_cm: float = Field(gt=0, le=100)
    waist_cm: float = Field(gt=0, le=200)
    hip_cm: float | None = Field(default=None, gt=0, le=200)

@app.post("/api/body-fat")
def body_fat(p: BodyFatProfile):
    return body_fat_navy(p.gender, p.height_cm, p.neck_cm, p.waist_cm, p.hip_cm)
