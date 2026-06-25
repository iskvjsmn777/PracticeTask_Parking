import torch
import torch.nn.functional as F
import torchvision.transforms as transforms
from PIL import Image
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config
from src.models_zoo import get_model

class ParkingPredictor:
    def __init__(self):
        self.model = get_model(config.BEST_MODEL_NAME, pretrained=False)
        if os.path.exists(config.BEST_MODEL_WEIGHTS):
            self.model.load_state_dict(torch.load(config.BEST_MODEL_WEIGHTS, map_location=torch.device('cpu')))
        self.model.eval()
        self.transform = transforms.Compose([
            transforms.Resize((config.IMAGE_SIZE, config.IMAGE_SIZE)),
            transforms.ToTensor(),
            transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
        ])

    def predict(self, image_path):
        img = Image.open(image_path).convert('RGB')
        tensor = self.transform(img).unsqueeze(0)
        with torch.no_grad():
            outputs = self.model(tensor)
            probs = F.softmax(outputs, dim=1)
        conf, class_idx = torch.max(probs, dim=1)
        status = "Занято" if class_idx.item() == 1 else "Свободно"
        confidence_percentage = conf.item() * 100
        return status, confidence_percentage
