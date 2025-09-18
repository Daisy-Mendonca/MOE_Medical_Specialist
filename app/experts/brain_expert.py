import torch
import torch.nn as nn
from torchvision import models, transforms
from PIL import Image

class BrainExpert:
    def __init__(self, num_classes=4):
        # Load ResNet18 with pretrained ImageNet weights
        self.model = models.resnet18(pretrained=True)
        # Modify first layer to accept 1 channel
        self.model.conv1 = nn.Conv2d(
            in_channels=1,
            out_channels=64,
            kernel_size=7,
            stride=2,
            padding=3,
            bias=False
        )

        self.model.fc = nn.Linear(self.model.fc.in_features, num_classes)
        self.model.eval()

        self.class_names = ["No Tumor", "Glioma", "Meningioma", "Pituitary"]

        self.transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),               # -> [C, H, W]
            transforms.Normalize([0.485], [0.229])  # if using single channel, adjust mean/std
            # Or duplicate grayscale to 3 channels if needed
        ])

    def predict(self, image_path):
        img = Image.open(image_path).convert('L')  # grayscale
        image_tensor = self.transform(img).unsqueeze(0)  # shape [1,1,224,224]
        with torch.no_grad():
            outputs = self.model(image_tensor)
            probs = torch.softmax(outputs, dim=1).squeeze(0)
        results = {cls: float(probs[i]) for i, cls in enumerate(self.class_names)}
        return results
