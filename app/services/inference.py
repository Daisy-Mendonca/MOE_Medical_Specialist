from app.experts.chest_expert import ChestExpert


chest_expert = ChestExpert()

def run_inference(image_path, modality):
    if modality == "chest_xray":
        return chest_expert.predict(image_path)
    # Add more experts here 
    else:
        return {"error": "Unknown modality"}
