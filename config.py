import os
import torch

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_DIR = os.path.join(BASE_DIR, "data", "processed")
TRAIN_DIR = os.path.join(DATA_DIR, "train")
TEST_ROBUST_DIR = os.path.join(DATA_DIR, "test_robust")

MODELS_DIR = os.path.join(BASE_DIR, "models")
OUTPUTS_DIR = os.path.join(BASE_DIR, "outputs")

for folder in [MODELS_DIR, OUTPUTS_DIR]:
    os.makedirs(folder, exist_ok=True)

IMAGE_SIZE = 224
BATCH_SIZE = 32
EPOCHS = 10
LEARNING_RATE = 1e-4

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")

BEST_MODEL_NAME = "efficientnet_b0"
BEST_MODEL_WEIGHTS = os.path.join(MODELS_DIR, f"{BEST_MODEL_NAME}_best.pth")
