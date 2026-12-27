# 11. Бесплатные курсы и книги

[Разделы](../../README.md) / [English](../en/11_resources.md) / [Практикум](../../lab/README.md)

[Разбор ошибок в marimo и Google Colab](notebooks.md) / [Бесплатные книги](#бесплатные-книги)

## С чего начать

Выбери один источник на текущую тему и проверь себя по заданию справа. Учебники и материалы курсов в этой таблице открыты для чтения. Для двух [практикумов](../../lab/README.md) достаточно компьютера с Python и CPU.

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

---

<details>
<summary>Дополнительно. Школы, книги, сообщества и платные курсы</summary>

## 🥇 Главные источники

| Ресурс | О чём | Стоимость |
|---|---|:---:|
| 🔗 [ШАД ML Handbook](https://education.yandex.ru/handbook/ml) | Учебник Yandex от ML до DL | 🆓 |
| 🔗 [Deep Learning School МФТИ](https://dls.samcs.ru/) | Полный DL курс на русском | 🆓 |
| 🔗 [mlcourse.ai (ODS)](https://mlcourse.ai/) | Classical ML | 🆓 |
| 🔗 [ODS.ai](https://ods.ai) | Сообщество ML в РФ | 🆓 |
| 🔗 [karpov.courses](https://karpov.courses/) | Платные курсы (ML, MLOps, DE, A/B) | 💰 |
| 🔗 [Stepik](https://stepik.org/) | Куча бесплатных курсов | 🆓/💰 |

---

## 🎓 Российские школы / магистратуры

- **ШАД** (Yandex) - главная школа по DS/ML в РФ, бесплатно, очно/онлайн
- **AI Talent Hub ИТМО** - программы по AI
- **AIRI** - AI Research Institute (Москва, Сколтех)
- **МФТИ - DLS / ФПМИ**
- **ВШЭ - ФКН** (магистратура «Машинное обучение и высоконагруженные системы»)
- **Сколтех** - CDISE
- **Школа 21** (Sber, бесплатно, Peer-to-Peer формат)

---

## 📺 YouTube-каналы (RU)

- **Deep Learning School** - лекции МФТИ
- **Computer Science Center**
- **karpov.courses**
- **Хирьянов** - Python и алгоритмы

## 📺 YouTube (EN)

- **3Blue1Brown** - математика
- **StatQuest** - статистика
- **Andrej Karpathy** - DL/LLM с нуля
- **Yannic Kilcher** - paper reviews
- **Two Minute Papers**

---

## Ещё книги и код

У [Deep Learning](https://www.deeplearningbook.org/) и [Probabilistic Machine Learning](https://probml.github.io/pml-book/) доступны тексты. У [Build a Large Language Model (From Scratch)](https://github.com/rasbt/LLMs-from-scratch) бесплатно опубликован код.

В библиотеке можно поискать *Hands-On Machine Learning* Орельена Жерона для практики, *Designing Machine Learning Systems* и *AI Engineering* Чип Хьюен для проектирования, *Fluent Python* Лусиану Рамальо для углубления в Python.

---

## 📰 Где следить за индустрией

- **Хабр** - теги [machine_learning, ml, llm]
- **Telegram-каналы**:
  - [Сиолошная](https://t.me/seeallochnaya) (Игорь Котенков)
  - [Метаверсище и ИИще](https://t.me/cgevent)
  - [AI для всех](https://t.me/nn_for_science)
  - [Speech Info](https://t.me/speechinfo)
  - [Инжиниринг Данных](https://t.me/rockyourdata)
  - [DLStories](https://t.me/dl_stories)
  - [эйай ньюз](https://t.me/ai_newz)
- **Подкасты**:
  - [Data Coffee](https://datacoffee.link)
  - Запуск завтра (Самат Галимов)
- **Конференции**:
  - **AI Journey** (Sber, ноябрь)
  - **Data Fest** (ODS, лето)
  - **Yandex Scale**
  - **Practical ML Conf** (Yandex)
  - **OpenTalks.AI**

---

## 🛠️ Шпаргалки и репозитории

- 🔗 [Awesome MLOps](https://github.com/visenger/awesome-mlops)
- 🔗 [Eugene Yan applied-ml](https://github.com/eugeneyan/applied-ml)
- 🔗 [Yandex School of Data Analysis](https://github.com/yandexdataschool)
- 🔗 [Hugging Face Learn](https://huggingface.co/learn) - курсы и cookbook

</details>

<!-- nav -->
Назад - [🎯 10. Pet-проекты и портфолио](10_projects.md) / [Оглавление](../../README.md)
