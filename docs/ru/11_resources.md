# 11. Бесплатные курсы и книги

Глава 11 из 11 / [Оглавление](../../README.md#разделы) / [FAQ](notebooks.md) / [English](../en/11_resources.md)

> **Книги**
>
> [Выбрать книгу по теме проекта](#бесплатные-книги)

## С чего начать

Если удобнее идти по готовой программе, на русском есть [курс ФКН ВШЭ](https://github.com/esokolov/ml-course-hse). На английском можно пройти [курс по scikit-learn от Inria](https://inria.github.io/scikit-learn-mooc/). В нём к упражнениям приложены решения.

Ниже собраны материалы по отдельным темам. Например, если в курсе уже началась работа с признаками, а с pandas ты пока на «вы», пригодится [первая глава mlcourse.ai](https://mlcourse.ai/book/topic01/topic01_intro.html).

| Тема | Материал | Задание |
| --- | --- | --- |
| Python | [Основы Python, RU](https://education.yandex.ru/handbook/python) | Убрать дубли событий по ID |
| Алгоритмы | [Основы алгоритмов, RU](https://education.yandex.ru/handbook/algorithms) | Сравнить сортировку и кучу для top-k |
| Математика | [Математика для анализа данных, RU](https://education.yandex.ru/handbook/math) | Объяснить градиент функции потерь |
| SQL | [Оконные функции, EN](https://www.postgresql.org/docs/current/tutorial-window.html) | Найти предыдущую покупку каждого клиента |
| Классический ML | [Учебник ШАД, RU](https://education.yandex.ru/handbook/ml) и [scikit-learn, EN](https://scikit-learn.org/stable/getting_started.html) | Воспроизвести [98,61% на цифрах](../../lab/digits.py) |
| Обучение сети | [PyTorch Basics, EN](https://docs.pytorch.org/tutorials/beginner/basics/intro.html) | Написать цикл обучения и сохранить веса |
| Языковые модели | [Hugging Face, RU](https://huggingface.co/learn/llm-course/ru/chapter1/1) | Посмотреть, как разбиваются русские слова |
| Инженерия ML | [ML Zoomcamp, EN](https://github.com/DataTalksClub/machine-learning-zoomcamp) | Собрать сервис для одной модели |
| Эксплуатация | [MLOps Zoomcamp, EN](https://github.com/DataTalksClub/mlops-zoomcamp) | Воспроизвести запуск и настроить мониторинг |
| Архитектура | [Production ML Systems, EN](https://developers.google.com/machine-learning/crash-course/production-ml-systems) | Описать зависимость модели от источников данных |

Для практики с нейросетями есть [fast.ai](https://course.fast.ai/). В некоторых упражнениях пригодится GPU.

## Бесплатные книги

Если с Python пока тяжело, начни с [учебника Яндекса](https://education.yandex.ru/handbook/python) или [Think Python](https://allendowney.github.io/ThinkPython/) на английском. Когда сможешь написать функцию, которая проходит по списку словарей, возвращайся к [первому заданию](01_foundations.md).

Выбери одну задачу, на которой застрял. Например, если непонятно, зачем делить данные по времени, найди в книге раздел о проверке прогнозов и повтори [сравнение двух вариантов для велопроката](10_projects.md#прогноз-на-завтра). Остальные книги можно оставить до следующей задачи.

Для первых экспериментов с цифрами начни с главы 5 ISL. Если в проекте выгрузка из базы, первым делом открой главу 7 книги Уэса Маккинни. Все книги ниже можно читать бесплатно на сайтах авторов или издателей.

| Задача | Книга | Что попробовать |
| --- | --- | --- |
| Линейная алгебра | [Математика для анализа данных](https://education.yandex.ru/handbook/math), RU | В разделе 4 найди скалярное произведение. Посчитай расстояние между двумя цифрами, развернув рисунки в векторы. |
| Подготовка данных | [Python for Data Analysis](https://wesmckinney.com/book/data-cleaning), EN | В главе 7 разбери пропуски и дубликаты. Найди две покупки с одним ID и разными суммами. Какую запись оставить? |
| Первая модель | [Машинное обучение, ШАД](https://education.yandex.ru/handbook/ml), RU | Начни с классификации. Объясни, почему расстояние до центра класса даёт осмысленный прогноз на цифрах. |
| Проверка качества | [An Introduction to Statistical Learning](https://www.statlearning.com/), EN | Открой PDF с Python. По главе 5 сравни разброс оценок на пяти разбиениях обучающей части. Тест отложи. |
| Математика модели | [Mathematics for Machine Learning](https://mml-book.github.io/), EN | В главе 12 разбери отступ SVM. Нарисуй границу между двумя классами и найди опорные векторы. |
| Переобучение | [Dive into Deep Learning](https://classic.d2l.ai/chapter_multilayer-perceptrons/underfit-overfit.html), EN | В разделе 4.4 сравни кривые обучения и валидации. На какой эпохе ты сохранил бы веса? |
| Разбор признаков | [Interpretable Machine Learning](https://christophm.github.io/interpretable-ml-book/feature-importance.html), EN | Перемешай давность покупки на валидации. Сравни качество до и после. Повтори несколько раз. |
| Мониторинг | [Site Reliability Engineering](https://sre.google/sre-book/monitoring-distributed-systems/), EN | К четырём сигналам сервиса добавь возраст последней покупки в витрине. Что заметишь при сбое загрузки данных? |

## Что открыть во время проекта

| Вопрос | Материал |
| --- | --- |
| Как собрать признаки без данных из будущего? | [Feast, point-in-time joins](https://docs.feast.dev/getting-started/concepts/point-in-time-joins) |
| Как выбрать порог классификации? | [scikit-learn, decision threshold](https://scikit-learn.org/stable/modules/classification_threshold.html) |
| Почему обучение замедлилось? | [PyTorch Profiler](https://docs.pytorch.org/tutorials/recipes/recipes/profiler_recipe.html) |
| Как вернуть предыдущую модель? | [MLflow Model Registry](https://mlflow.org/docs/latest/ml/model-registry/) |

## Куда идти дальше

Для работы с таблицами подойдёт [mlcourse.ai](https://mlcourse.ai/), для нейросетей есть [Deep Learning School](https://dls.samcs.ru/). Условия участия и даты наборов смотри у организаторов.

Про инженерные решения в конкретных продуктах можно почитать в [подборке технических статей](https://github.com/eugeneyan/applied-ml). Найди близкую задачу и выпиши, как команда собирает разметку, с чем сравнивает модель и какую ошибку обнаружила после выпуска.

### Ещё книги и код

- [Deep Learning](https://www.deeplearningbook.org/) для теории нейросетей. Начни с главы об оптимизации, если обучение нестабильно.
- [Probabilistic Machine Learning](https://probml.github.io/pml-book/) для вероятностных моделей.
- [Build a Large Language Model (From Scratch)](https://github.com/rasbt/LLMs-from-scratch) содержит открытый код к книге. Ссылка ведёт к примерам.

### Где задать вопрос

В [ODS](https://ods.ai) можно найти сообщество по специализации. Если просишь помочь, приложи минимальный пример, ожидаемый результат и то, что получилось. Для ошибки с разбиением часто достаточно нескольких вымышленных строк с датами.

---

> [!TIP]
> **[Перейти к подготовке к собеседованию](../../interview/README.md)**

[Назад](10_projects.md) / [Все главы](../../README.md#разделы)
