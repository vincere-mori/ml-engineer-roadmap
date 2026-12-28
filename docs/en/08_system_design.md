# 🏗️ 8. ML System Design

[Chapter 8 of 11](../../README.en.md#sections) / [FAQ](notebooks.md) / [Русский](../ru/08_system_design.md)

> **Exercise**  |  [Investigate a failed batch](#year-project-morning-batch-failure)

> Pick one case. Spend 30 minutes explaining the data, metric and failure handling.

---

## Answer Framework

1. **Clarify the task**: business/ML metrics, load, SLA, constraints
2. **Metrics**: business >> product >> ML offline >> ML online
3. **Data**: sources, volume, annotation, labeling, GDPR/152-FZ
4. **Baseline >> iterations**: from simple to complex
5. **Features**: feature engineering, feature store
6. **Model**: candidates, choice, validation
7. **Inference**: latency, batching, caching, GPU/CPU
8. **Deployment**: A/B, canary, shadow
9. **Monitoring**: metrics, drift, alerts, retraining
10. **Trade-offs**: what you saved, what you sacrificed

---

## Typical Cases to Study

| Case | Example products and teams |
|---|---|
| 📺 **Video/product recommendations** | Yandex Kinopoisk, VK Clips, Wildberries, Ozon |
| 🔎 **Search / ranking** | Yandex Search, Avito, Wildberries |
| 💳 **Anti-fraud / scoring** | T-Bank, Sber, Alfa |
| 📨 **Spam / moderation** | VK, Avito, Yandex Mail |
| 💬 **Chatbot / RAG** | Sber GigaChat, Yandex, T-Bank |
| 🚗 **ETA / time prediction** | Yandex Go, Yandex Eats, Samokat |
| 📈 **Demand forecasting** | X5, Wildberries, Ozon |
| 🎨 **Image generation** | Sber Kandinsky, Yandex Shedevrum |
| 👀 **Detection / face ID** | Yandex, VK, banks |

---

## Year project. Morning batch failure

Operators need 100 names by 09:00. Usually 4% of customers have no orders in the previous week. Today that share is 70%. The service responds quickly. Labels arrive in a month.

1. Check when the latest partition arrived. Reconcile order counts and distinct customers with the source before and after the join.
2. Find affected regions. Compare the old and new models on the same feature snapshot.
3. If the inputs broke, pause delivery and rebuild features. If only the candidate is faulty, restore the approved model.
4. Recompute using the same batch ID. Confirm that retries produce no duplicate calls.

Explain why batch scoring fits this scenario and what would warrant online serving.

---

## Resources

| Resource | Level |
|---|:---:|
| 🥇 "Machine Learning System Design Interview" - Ali Aminian, Alex Xu | ⭐⭐⭐ |
| 🥇 "Machine Learning System Design" - Valerii Babushkin, Arseny Kravchenko (Manning, RU translation exists) | ⭐⭐⭐ |
| 📚 [Production ML systems](https://developers.google.com/machine-learning/crash-course/production-ml-systems) | ⭐⭐ |
| 📘 "Designing ML Systems" - Chip Huyen | ⭐⭐⭐ |
| 📚 [Eugene Yan - applied-ml](https://github.com/eugeneyan/applied-ml) - FAANG cases | ⭐⭐⭐ |
| 🎥 Yandex ML Trainings recordings | ⭐⭐ |

---

## What you should be able to do

- Design a **recommendation system** for a marketplace in 60 minutes.
- Explain why **two-tower** is almost always the first candidate for retrieval.
- Compare **online learning vs batch retraining** for a given case.
- Calculate an end-to-end **latency budget**: DB >> feature >> model >> response.

---

> [!TIP]
> **[Go to chapter 9. Career in the Russian Market](09_career.md)**

[Back](07_mlops.md) / [All chapters](../../README.en.md#sections)
