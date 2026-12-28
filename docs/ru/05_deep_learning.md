# 5. Нейросети на PyTorch

[Маршрут](../../README.md) / [Практикум](../../lab/README.md) / [Книги](11_resources.md#бесплатные-книги) / [English](../en/05_deep_learning.md)

В [практикуме](../../lab/digits.py) уже есть модель с пятью ошибками на 360 рисунках. Попробуй обучить небольшую сеть на тех же данных. Здесь особенно полезно разобраться, почему обучение иногда стоит на месте.

## Сначала один батч

У изображения 64 пикселя, у задачи десять классов. Для первой попытки хватит двух линейных слоёв. В [блокноте Colab](notebooks.md) выполни ячейки до разбиения данных включительно. В отдельной ячейке ниже используй полученные `x_train` и `y_train`. При локальном запуске нужен [PyTorch](https://docs.pytorch.org/tutorials/beginner/basics/intro.html).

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

На шаге 0 в этом запуске значение функции потерь было 2,299, на шаге 80 оно снизилось до 0,0017. Сеть видит одни и те же 32 примера. Здесь снижение ошибки говорит о том, что параметры меняются. Судить по этому числу о качестве на новых цифрах рано.

Если ошибка не убывает, проверь форму `logits` (32 строки, 10 столбцов), порядок меток и величину градиента первого слоя. В `CrossEntropyLoss` передавай выход последнего линейного слоя без дополнительного softmax.

## Теперь весь набор

Выдели валидацию из обучающих данных и собери `DataLoader`. Сохраняй веса по лучшей валидации. Для оценки вызови `model.eval()` и используй `torch.inference_mode()`. Первый вызов меняет поведение таких слоёв, как dropout, второй отключает расчёт градиентов.

Загрузи сохранённые веса в новую сеть. Сверь прогнозы на одном батче. Для возобновления прерванного обучения сохрани также состояние оптимизатора и номер эпохи.

## Когда нужен GPU

На маленьких рисунках попробуй CPU. Для большого набора измерь, сколько времени уходит на чтение, передачу батча и шаг модели. Если обучение ждёт чтения файлов, начни с загрузчика. В [Google Colab](notebooks.md) сохраняй контрольные точки вне временной машины.

[PyTorch с нуля](https://docs.pytorch.org/tutorials/beginner/basics/intro.html) / [Профилировщик](https://docs.pytorch.org/tutorials/recipes/recipes/profiler_recipe.html) / [Dive into Deep Learning](https://d2l.ai/) / [Deep Learning School](https://dls.samcs.ru/)

---

[4. Как сравнивать модели](04_classical_ml.md) / [К главам](../../README.md#разделы) / [6. Поиск и языковые модели](06_modern_ai.md)
