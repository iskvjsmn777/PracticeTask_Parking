import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix
import os
import config


def save_confusion_matrix(y_true, y_pred, model_name):
    cm = confusion_matrix(y_true, y_pred)
    plt.figure(figsize=(6, 5))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
                xticklabels=['Свободно', 'Занято'],
                yticklabels=['Свободно', 'Занято'])
    plt.ylabel('Реальность')
    plt.xlabel('Прогноз ИИ')
    plt.title(f'Матрица ошибок для {model_name}')

    plot_path = os.path.join(config.OUTPUTS_DIR, f'{model_name}_confusion_matrix.png')
    plt.savefig(plot_path)
    plt.close()
    print(f"График матрицы ошибок сохранен в: {plot_path}")
