import torch.nn as nn
import torchvision.models as models


def get_model(model_name, pretrained=True):
    # Используем актуальный параметр weights вместо устаревшего pretrained
    w_default = "DEFAULT" if pretrained else None

    if model_name == "resnet18":
        model = models.resnet18(weights=w_default)
        model.fc = nn.Linear(model.fc.in_features, 2)

    elif model_name == "mobilenet_v3":
        model = models.mobilenet_v3_small(weights=w_default)
        # ИСПРАВЛЕНИЕ: Вытаскиваем in_features из последнего линейного слоя внутри Sequential
        in_features = model.classifier[-1].in_features
        model.classifier[-1] = nn.Linear(in_features, 2)

    elif model_name == "efficientnet_b0":
        model = models.efficientnet_b0(weights=w_default)
        # ИСПРАВЛЕНИЕ: В EfficientNet линейный слой находится на позиции [1] в блоке classifier
        in_features = model.classifier[1].in_features
        model.classifier[1] = nn.Linear(in_features, 2)

    elif model_name == "densenet121":
        model = models.densenet121(weights=w_default)
        model.classifier = nn.Linear(model.classifier.in_features, 2)

    elif model_name == "vit_b_16":
        model = models.vit_b_16(weights=w_default)
        model.heads.head = nn.Linear(model.heads.head.in_features, 2)

    else:
        raise ValueError(f"Неизвестное имя модели: {model_name}")

    return model
