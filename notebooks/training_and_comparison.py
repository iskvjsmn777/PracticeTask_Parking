import time
import torch
import torch.nn as nn
import torch.optim as optim
import pandas as pd
from sklearn.metrics import accuracy_score, f1_score
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config
from src.dataset import get_dataloaders
from src.models_zoo import get_model

def train_one_epoch(model, loader, criterion, optimizer, device):
    model.train()
    for images, labels in loader:
        images, labels = images.to(device), labels.to(device)
        optimizer.zero_grad()
        outputs = model(images)
        loss = criterion(outputs, labels)
        loss.backward()
        optimizer.step()

def evaluate_model(model, loader, device):
    model.eval()
    all_preds = []
    all_labels = []
    start_time = time.time()
    with torch.no_grad():
        for images, labels in loader:
            images = images.to(device)
            outputs = model(images)
            preds = torch.argmax(outputs, dim=1)
            all_preds.extend(preds.cpu().numpy())
            all_labels.extend(labels.numpy())
    end_time = time.time()
    latency_ms = ((end_time - start_time) / len(loader.dataset)) * 1000
    acc = accuracy_score(all_labels, all_preds)
    f1 = f1_score(all_labels, all_preds, average='binary')
    return acc, f1, latency_ms

def main():
    train_loader, test_loader = get_dataloaders()
    architectures = ["resnet18", "mobilenet_v3", "efficientnet_b0", "densenet121", "vit_b_16"]
    results = []
    for name in architectures:
        print(f"\n Начинаем обучение архитектуры: {name}...")
        model = get_model(name, pretrained=True).to(config.DEVICE)
        criterion = nn.CrossEntropyLoss()
        optimizer = optim.Adam(model.parameters(), lr=config.LEARNING_RATE)
        for epoch in range(1, config.EPOCHS + 1):
            train_one_epoch(model, train_loader, criterion, optimizer, config.DEVICE)
            print(f"   Эпоха [{epoch}/{config.EPOCHS}] успешно завершена.")
        acc, f1, latency = evaluate_model(model, test_loader, config.DEVICE)
        print(f" Результаты {name} -> Accuracy: {acc:.4f}, F1: {f1:.4f}, Latency: {latency:.2f} мс/кадр")
        torch.save(model.state_dict(), os.path.join(config.MODELS_DIR, f"{name}_best.pth"))
        results.append({
            "Model Name": name,
            "Accuracy (Robust Test)": round(acc, 4),
            "F1-Score (Robust Test)": round(f1, 4),
            "Latency (ms/image)": round(latency, 2)
        })
    df_report = pd.DataFrame(results)
    df_report.to_csv(os.path.join(config.OUTPUTS_DIR, "metrics_report.csv"), index=False)
    print("\n Сводная таблица сравнения 5 моделей успешно сохранена в outputs/metrics_report.csv")


if __name__ == "__main__":
    import multiprocessing
    multiprocessing.freeze_support()
    main()