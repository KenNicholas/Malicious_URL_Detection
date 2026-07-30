import sys
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(BASE_DIR)

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import numpy as np

# Import features sekarang sudah aman
from features import extract_features

app = FastAPI(title="Malicious URL Detector API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

models = {}

MODEL_PATH = os.path.join(BASE_DIR, 'models', 'decision_tree_model.joblib')

try:
    models["decision_tree"] = joblib.load(MODEL_PATH)
    print("Model berhasil dimuat dari:", MODEL_PATH)
except Exception as e:
    print(f"GAGAL load model: {e}")

class URLRequest(BaseModel):
    url: str
    model_type: str = "decision_tree" 

CATEGORY_MAP = {
    0: "Safe (Benign)",
    1: "Defacement",
    2: "Phishing",
    3: "Malware"
}

@app.post("/analyze")
async def analyze_url(request: URLRequest):
    if not request.url:
        raise HTTPException(status_code=400, detail="URL cannot be empty!")
    
    active_model = models.get("decision_tree")
    if not active_model:
        # Biar ketahuan kalau file modelnya masih gagal dibaca
        raise HTTPException(status_code=500, detail=f"Model tidak ditemukan di {MODEL_PATH}")
    
    try:
        input_data = extract_features(request.url)
        prediction = active_model.predict(input_data)[0]
        probabilities = active_model.predict_proba(input_data)[0]
        confidence = float(np.max(probabilities) * 100)
        
        return {
            "url": request.url,
            "used_model": "decision_tree",
            "category_id": int(prediction),
            "category_name": CATEGORY_MAP.get(int(prediction), "Unknown"),
            "confidence": round(confidence, 2)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error saat prediksi: {str(e)}")