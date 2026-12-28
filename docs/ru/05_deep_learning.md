# 5. Нейросети на PyTorch

[Глава 5 из 11](../../README.md#разделы) / [FAQ](notebooks.md) / [English](../en/05_deep_learning.md)

> **Задание**  |  [Обучить сеть на одном батче](#зачем-учить-сеть-на-одном-батче)

Если знаком со scikit-learn, начни с [короткого примера на PyTorch](https://docs.pytorch.org/tutorials/beginner/basics/quickstart_tutorial.html). Самая полезная часть здесь про то, что происходит внутри привычного `fit()`. В PyTorch можно остановиться на любом шаге и посмотреть, что именно получила сеть и как изменились её веса.

Сначала разберись с тензорами и их размерностями. Затем посмотри, как `Dataset` отдаёт один пример, а `DataLoader` собирает несколько примеров в батч. С такой подготовкой уже можно написать собственный цикл обучения.

Если хочется сразу поработать с изображениями, в [первом уроке fast.ai](https://course.fast.ai/Lessons/lesson1.html) разбирают классификацию на основе готовой сети.

## Зачем учить сеть на одном батче

Полное обучение может занять несколько часов. До запуска полезно убедиться, что сеть в состоянии запомнить хотя бы несколько десятков примеров. Если не получается, ошибку гораздо удобнее искать на маленьком наборе.

У изображения 64 пикселя, у задачи десять классов. Для первой попытки хватит двух линейных слоёв. В [блокноте Colab](https://colab.research.google.com/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/digits.ipynb) выполни ячейки до разбиения данных включительно. В отдельной ячейке ниже используй полученные `x_train` и `y_train`. При локальном запуске нужен [PyTorch](https://docs.pytorch.org/tutorials/beginner/basics/intro.html).

```python
import torch
from torch import nn

torch.manual_seed(127)
x = torch.tensor(x_train[:32], dtype=torch.float32) / 16
y = torch.tensor(y_train[:32], dtype=torch.long)

model = nn.Sequential(nn.Linear(64, 64), nn.ReLU(), nn.Linear(64, 10))
optimizer = torch.optim.AdamW(model.parameters(), lr=0.01)
loss_fn = nn.CrossEntropyLoss()

for step in range(100):
    optimizer.zero_grad()
    logits = model(x)
    loss = loss_fn(logits, y)
    loss.backward()
    optimizer.step()
    if step % 20 == 0:
        print(step, loss.item())
```

При проверке примера значение функции потерь снизилось с 2,299 на первом проходе до 0,0017 на шаге 80. Сеть видит одни и те же 32 примера. Здесь снижение ошибки говорит о том, что параметры меняются. Судить по этому числу о качестве на новых цифрах рано.

Если ошибка не убывает, проверь форму `logits` (32 строки, 10 столбцов), порядок меток и величину градиента первого слоя. В `CrossEntropyLoss` передавай выход последнего линейного слоя без дополнительного softmax.

## Теперь весь набор

Выдели валидацию из обучающих данных и собери `DataLoader`. Сохраняй веса по лучшей валидации. Для оценки вызови `model.eval()` и используй `torch.inference_mode()`. Первый вызов меняет поведение таких слоёв, как dropout, второй отключает расчёт градиентов.

Загрузи сохранённые веса в новую сеть. Сверь прогнозы на одном батче. Для возобновления прерванного обучения сохрани также состояние оптимизатора и номер эпохи.

## Когда нужен GPU

На маленьких рисунках попробуй CPU. Для большого набора измерь, сколько времени уходит на чтение, передачу батча и шаг модели. Если обучение ждёт чтения файлов, начни с загрузчика. В Google Colab сохраняй контрольные точки вне временной машины.

[PyTorch с нуля](https://docs.pytorch.org/tutorials/beginner/basics/intro.html) / [Профилировщик](https://docs.pytorch.org/tutorials/recipes/recipes/profiler_recipe.html) / [Dive into Deep Learning](https://d2l.ai/) / [Deep Learning School](https://dls.samcs.ru/)

---

> [!TIP]
> **[Перейти к главе 6. Поиск и языковые модели](06_modern_ai.md)**

[Назад](04_classical_ml.md) / [Все главы](../../README.md#разделы)
