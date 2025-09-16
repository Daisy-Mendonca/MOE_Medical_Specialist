import torch
import torchxrayvision as xrv
from torchvision import transforms
from PIL import Image

class ChestExpert:
    def __init__(self):
        # Load pre-trained model fine-tuned on Chest X-ray
        self.model = xrv.models.DenseNet(weights="densenet121-res224-chex")
        print(type(self.model))
        
        self.model.eval()

        self.transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize([0.5], [0.5])  # rescales [0,1] → [-1,1]
        ])


    def predict(self, image_path):
        image = Image.open(image_path)
        image = self.transform(image).unsqueeze(0)  # pre-process this image
        with torch.no_grad():
            outputs = self.model(image)
        # Convert outputs to dictionary of disease probabilities
        diseases = self.model.pathologies
        results = {d: float(outputs[0, i]) for i, d in enumerate(diseases)}
        return results
    
def main():
    chest_expert = ChestExpert()

if __name__ == "__main__":
    main()


