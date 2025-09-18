from app.experts.chest_expert import ChestExpert
from app.experts.brain_expert import BrainExpert
from app.experts.retina_expert import RetinaExpert


chest_expert = ChestExpert()
brain_expert = BrainExpert()
retina_expert = RetinaExpert()  

def run_inference(image_path, modality):
    if modality == "chest_xray":
        return chest_expert.predict(image_path)
    elif modality == "brain_mri":
        return brain_expert.predict(image_path)
    elif modality == "retina":
        return retina_expert.predict(image_path)
    # Add more experts here 
    else:
        return {"error": "Unknown modality"}
