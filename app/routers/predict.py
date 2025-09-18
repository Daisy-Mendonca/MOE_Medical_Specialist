from fastapi import APIRouter, UploadFile, File, Form
from app.services.inference import run_inference
import shutil
import os

router = APIRouter()

@router.post("/predict")
async def predict(file: UploadFile = File(...), modality: str = Form(...)):
    # Save uploaded file temporarily
    temp_file = f"temp_{file.filename}"
    with open(temp_file, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # Run inference
    results = run_inference(temp_file, modality)

    # Clean up
    os.remove(temp_file)

    return {"modality": modality, "predictions": results}
