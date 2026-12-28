# 🤖 4. Classical ML

[Chapter 4 of 11](../../README.en.md#sections) / [FAQ](notebooks.md) / [Русский](../ru/04_classical_ml.md)

> **Exercise**  |  [Choose whom to call first](#year-project-who-gets-a-call)

> Try [digit recognition](../../lab/README.en.md). For churn, prioritize temporal validation, logistic regression and boosting.

---

## Algorithms (must-know)

### Supervised
- [ ] **Linear regression** - formula derivation, regularization (Ridge, Lasso, ElasticNet)
- [ ] **Logistic regression** - probabilistic interpretation, log-loss
- [ ] **kNN** - metrics, kd-tree
- [ ] **Naive Bayes**
- [ ] **SVM** - kernel trick, soft margin
- [ ] **Decision Trees** - criteria (Gini, entropy, MSE)
- [ ] **Random Forest** - bagging, OOB
- [ ] **Gradient Boosting** - theory, training scheme
  - **XGBoost**
  - **LightGBM**
  - **CatBoost** - mandatory for the Russian market

### Unsupervised
- [ ] K-Means, K-Means++, MiniBatch
- [ ] Hierarchical clustering
- [ ] DBSCAN, HDBSCAN
- [ ] PCA, t-SNE, UMAP
- [ ] Anomaly detection (Isolation Forest, LOF)

### Recommender Systems
- [ ] Content-based, collaborative filtering
- [ ] Matrix Factorization (ALS, SVD)
- [ ] Implicit / LightFM
- [ ] Two-tower models (introduction)

---

## Metrics

| Task | Metrics |
|---|---|
| Binary classification | Accuracy, Precision, Recall, F1, ROC-AUC, PR-AUC, log-loss |
| Multiclass | macro/micro/weighted F1 |
| Regression | MSE, RMSE, MAE, MAPE, R² |
| Ranking | NDCG, MAP, MRR, Hit@K |
| Clustering | Silhouette, Davies-Bouldin, ARI |

---

## Technologies

- [ ] **scikit-learn** - Pipeline, ColumnTransformer, GridSearch
- [ ] **CatBoost** - must know: categorical features, GPU
- [ ] **XGBoost / LightGBM**
- [ ] **Optuna** - hyperparameter tuning
- [ ] **SHAP / LIME** - interpretability
- [ ] **MLflow** (model registry)
- [ ] **Feature engineering**: target/mean encoding, datetime features

---

## Validation

- [ ] Train / val / test split, holdout
- [ ] K-Fold, Stratified, GroupKFold, TimeSeriesSplit
- [ ] Data leakage - how to catch it
- [ ] Imbalanced classes (SMOTE, class weights)

---

## Year project. Who gets a call?

The team can call 100 customers per day. Compare a longest-since-purchase rule, logistic regression and CatBoost on the [chapter 3 dataset](03_data.md).

1. Split by time. Every training label must be available when validation begins. Apply the same rule between validation and test.
2. Fit transformations inside each training fold. Check calibration if using probabilities.
3. Compare daily Precision@100. If 37 of the top 100 customers churn, the score is 0.37. Track call costs separately.
4. Tune the cutoff on validation. If more than 100 qualify, take the 100 highest risks. Freeze the policy and report test results for new and returning customers.

Churn risk and the effect of a call are different quantities. Estimate the latter in a [controlled experiment](02_math.md).

[Common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html) / [Threshold selection](https://scikit-learn.org/stable/modules/classification_threshold.html)

---

## Resources

| Resource | Level |
|---|:---:|
| 🥇 [Yandex School of Data Analysis ML Handbook](https://education.yandex.ru/handbook/ml) - **main Russian-language book** | ⭐⭐⭐ |
| 🥇 [ODS course mlcourse.ai](https://mlcourse.ai) by Yury Kashnitsky | ⭐⭐ |
| 📘 "Hands-On ML" - Aurélien Géron | ⭐⭐ |
| 🎥 [karpov.courses - Simulator ML](https://karpov.courses/simulator-ml) | ⭐⭐ |
| 🎥 [DLS MIPT - Classical ML](https://dls.samcs.ru/) | ⭐⭐ |
| 🏆 [Kaggle Learn](https://www.kaggle.com/learn) | ⭐ |

---

## Checkpoint projects

1. **Kaggle** (optional). Explain any gap between local validation and the leaderboard.
2. **Own project**: for example customer churn prediction / credit scoring / demand forecasting. Full pipeline: EDA >> features >> CatBoost >> SHAP >> REST API.

---

> [!TIP]
> **[Go to chapter 5. Deep Learning](05_deep_learning.md)**

[Back](03_data.md) / [All chapters](../../README.en.md#sections)
