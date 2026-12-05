from pathlib import Path
import joblib
import pandas as pd
import json
from fastapi import FastAPI
from pydantic import BaseModel, Field, ConfigDict

ROOT = Path(__file__).resolve().parent
MODEL_PATH = ROOT / "models" / "production_model.joblib"
model = joblib.load(MODEL_PATH)
MODEL_INFO = json.loads((ROOT / "models" / "model_info.json").read_text()) if (ROOT / "models" / "model_info.json").exists() else {"version": MODEL_INFO["version"]}
app = FastAPI(title="Solar Power Generation API", version="1.0")

class SolarInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    installed_capacity_kw: float = Field(gt=0, le=10000)
    panel_efficiency: float = Field(gt=0, le=1)
    panel_tilt_deg: float = Field(ge=0, le=90)
    temperature_c: float = Field(ge=-20, le=70)
    humidity_pct: float = Field(ge=0, le=100)
    cloud_cover_pct: float = Field(ge=0, le=100)
    rainfall_mm: float = Field(ge=0, le=500)
    ghi_kwh_m2: float = Field(ge=0, le=12)
    sunshine_hours: float = Field(ge=0, le=24)

@app.get("/health")
def health():
    return {"status": "healthy", "model": "SolarPowerGeneration", "version": MODEL_INFO["version"]}

@app.post("/predict")
def predict(payload: SolarInput):
    from src.features import engineer_features
    frame = pd.DataFrame([payload.model_dump()])
    prediction = float(model.predict(engineer_features(frame))[0])
    return {"estimated_energy_kwh": round(max(0, prediction), 2), "unit": "kWh",
            "model_version": MODEL_INFO["version"], "weather_condition": "monsoon" if payload.cloud_cover_pct >= 55 or payload.rainfall_mm >= 2 else "regular"}
