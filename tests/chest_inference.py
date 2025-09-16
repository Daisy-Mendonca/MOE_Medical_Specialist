import shutil
import os
from app.services.inference import run_inference

image_path = os.path.join("data", "00000001_000.png")
modality = "chest_xray"

# Mimic /predict endpoint logic
temp_file = f"temp_{os.path.basename(image_path)}"
with open(image_path, "rb") as f, open(temp_file, "wb") as buffer:
    shutil.copyfileobj(f, buffer)

# Run inference using same code path as the API
results = run_inference(temp_file, modality)

# Clean up temp file
os.remove(temp_file)

# Format return exactly like the endpoint
response = {"modality": modality, "predictions": results}

# Print results
print("API-like response:")
print(response)

