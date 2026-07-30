import sys
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(BASE_DIR)

# 2. Lanjutkan import seperti biasa
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import joblib
import numpy as np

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
try:
    models["decision_tree"] = joblib.load('models/decision_tree_model.joblib')
    print("Model Decision Tree successfully loaded!")
except Exception as e:
    print(f"Error loading decision_tree model: {e}")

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
        raise HTTPException(status_code=500, detail="Model Decision Tree not found in the server.")
    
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
        raise HTTPException(status_code=500, detail=str(e))
    
if os.path.exists("frontend"):
    app.mount("/css", StaticFiles(directory="frontend/css"), name="css")
    app.mount("/js", StaticFiles(directory="frontend/js"), name="js")
    app.mount("/assets", StaticFiles(directory="frontend/assets"), name="assets")

    @app.get("/")
    async def read_index():
        return FileResponse("frontend/index.html")