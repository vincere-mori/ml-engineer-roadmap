# 🤖 4. Classical ML

> [📋 Оглавление](../../README.md) / [Бесплатные материалы](11_resources.md) / [English](../en/04_classical_ml.md)

> Начни с [распознавания цифр](../../lab/README.md). Для прогноза оттока нужны валидация по времени, логистическая регрессия и бустинг.

---

## Алгоритмы

### Supervised
- [ ] **Линейная регрессия** - вывод формулы, регуляризация (Ridge, Lasso, ElasticNet)
- [ ] **Логистическая регрессия** - вероятностная интерпретация, log-loss
- [ ] **kNN** - метрики, kd-tree
- [ ] **Naive Bayes**
- [ ] **SVM** - kernel trick, soft margin
- [ ] **Decision Trees** - критерии (Gini, entropy, MSE)
- [ ] **Random Forest** - bagging, OOB
- [ ] **Gradient Boosting** - теория, схема обучения
  - **XGBoost**
  - **LightGBM**
  - **CatBoost**

### Unsupervised
- [ ] K-Means, K-Means++, MiniBatch
- [ ] Иерархическая кластеризация
- [ ] DBSCAN, HDBSCAN
- [ ] PCA, t-SNE, UMAP
- [ ] Anomaly detection (Isolation Forest, LOF)

### Recommender Systems
- [ ] Content-based, collaborative filtering
- [ ] Matrix Factorization (ALS, SVD)
- [ ] Implicit / LightFM
- [ ] Two-tower модели (введение)

---

## Метрики

| Задача | Метрики |
|---|---|
| Бинарная классификация | Accuracy, Precision, Recall, F1, ROC-AUC, PR-AUC, log-loss |
| Multiclass | macro/micro/weighted F1 |
| Регрессия | MSE, RMSE, MAE, MAPE, R² |
| Ранжирование | NDCG, MAP, MRR, Hit@K |
| Кластеризация | Silhouette, Davies-Bouldin, ARI |

---

## Технологии

- [ ] **scikit-learn** - Pipeline, ColumnTransformer, GridSearch
- [ ] **CatBoost** - категориальные признаки и GPU
- [ ] **XGBoost / LightGBM**
- [ ] **Optuna** - подбор гиперпараметров
- [ ] **SHAP / LIME** - интерпретируемость
- [ ] **MLflow** (регистрация моделей)
- [ ] **Feature engineering**: target/mean encoding, datetime features

---

## Валидация

- [ ] Train / val / test split, holdout
- [ ] K-Fold, Stratified, GroupKFold, TimeSeriesSplit
- [ ] Утечки данных (data leakage) - как ловить
- [ ] Несбалансированные классы (SMOTE, class weights)

---

## Проект на год. Кому звонить

Команда может позвонить 100 клиентам в день. Сравни правило "дольше всех без покупки", логистическую регрессию и CatBoost на [витрине из раздела 3](03_data.md).

1. Раздели выборку по времени. К началу валидации все обучающие метки должны быть известны. Повтори это условие между валидацией и тестом.
2. Обучай преобразования только внутри обучающей части каждого разбиения. Для вероятностей проверь калибровку.
3. Сравни Precision@100 по дням. Если в списке из 100 человек 37 действительно ушли, метрика равна 0,37. Отдельно посчитай расходы на звонки.
4. Подбери порог на валидации. Если кандидатов больше лимита, оставь 100 самых рискованных. На тесте зафиксируй правило и покажи результаты по новым и постоянным клиентам.

Риск оттока и эффект звонка - разные величины. Эффект оценивай в [эксперименте с контрольной группой](02_math.md).

[Типичные утечки](https://scikit-learn.org/stable/common_pitfalls.html) / [Выбор порога](https://scikit-learn.org/stable/modules/classification_threshold.html)

---

## Ресурсы

| Ресурс | Уровень |
|---|:---:|
| 🥇 [ШАД ML Handbook (Yandex)](https://education.yandex.ru/handbook/ml) - **главная книга на русском** | ⭐⭐⭐ |
| 🥇 [ODS курс mlcourse.ai](https://mlcourse.ai) (Юрий Кашницкий) | ⭐⭐ |
| 📘 «Hands-On ML» - Aurélien Géron | ⭐⭐ |
| 🎥 [karpov.courses - Simulator ML](https://karpov.courses/simulator-ml) | ⭐⭐ |
| 🎥 [DLS МФТИ - Classical ML](https://dls.samcs.ru/) | ⭐⭐ |
| 🏆 [Kaggle Learn](https://www.kaggle.com/learn) | ⭐ |

---

## Контрольные проекты

1. **Kaggle** (по желанию). Объясни разницу между локальной валидацией и результатом на лидерборде.
2. **Свой проект**: например, прогноз оттока клиентов / скоринг кредитных заявок / прогноз спроса. Полный пайплайн: EDA >> фичи >> CatBoost >> SHAP >> REST-API.

---

<!-- nav -->
Назад - [🗄️ 3. Data Engineering для ML](03_data.md) / [Оглавление](../../README.md) / Далее - [🧠 5. Deep Learning](05_deep_learning.md)
