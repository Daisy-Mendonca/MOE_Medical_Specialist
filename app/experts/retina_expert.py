import torch
import timm
from torchvision import transforms
from PIL import Image
import torch.nn.functional as F

class RetinaExpert:
    def __init__(self, device='cpu'):
        self.device = device
        self.model = timm.create_model('efficientnet_b0', pretrained=True, num_classes=5)
        self.model.eval()
        self.model.to(self.device)

        self.transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize([0.485, 0.456, 0.406], 
                                 [0.229, 0.224, 0.225])
        ])
        # DR class labels
        self.classes = ['No DR', 'Mild', 'Moderate', 'Severe', 'Proliferative DR']

    def predict(self, image_path):
        image = Image.open(image_path).convert('RGB')
        image = self.transform(image).unsqueeze(0).to(self.device)

        with torch.no_grad():
            logits = self.model(image)
            probs = F.softmax(logits, dim=1).squeeze().cpu().tolist()
            pred_idx = int(torch.argmax(logits, dim=1).item())

        # Return dictionary of class probabilities
        results = {cls: prob for cls, prob in zip(self.classes, probs)}
        return results
