# ⚙️ 7. MLOps & Production

> [📋 Оглавление](../../README.md) / [Бесплатные материалы](11_resources.md) / [English](../en/07_mlops.md)

> Сначала воспроизведи обучение и выпуск модели на одном компьютере. Кластер и автоматическое переобучение понадобятся позже.

---

## Контейнеризация

- [ ] **Docker**: Dockerfile, multi-stage build, slim images
- [ ] Docker Compose
- [ ] **Kubernetes** (минимум): pod, deployment, service, ingress, configmap
- [ ] Helm charts (обзорно)
- [ ] GPU в контейнерах (`nvidia-container-toolkit`)

---

## Версионирование

- [ ] **Git** для кода
- [ ] **DVC** / **lakeFS** для данных
- [ ] **MLflow Model Registry** / **Weights & Biases Artifacts** - для моделей
- [ ] Модельные карточки (Model Cards)

---

## Эксперименты

- [ ] **MLflow Tracking** - запуски, метрики, артефакты
- [ ] **Weights & Biases** - сравнение запусков
- [ ] **ClearML** - open source, можно поднять у себя (актуально, когда SaaS недоступен)
- [ ] Hydra / OmegaConf - конфиги экспериментов

---

## Serving (inference)

| Подход | Когда использовать |
|---|---|
| **FastAPI + Uvicorn** | простые модели, REST/JSON |
| **gRPC** | низкая latency, бинарные данные |
| **Triton Inference Server** | продакшен GPU, мульти-модели |
| **Ray Serve** | масштабирование, autoscaling |
| **vLLM / SGLang** | LLM inference |
| **KServe / BentoML** | serving в k8s / упаковка моделей |
| **ONNX Runtime / TensorRT** | оптимизация под железо |

- [ ] Батчинг запросов
- [ ] Caching (Redis)
- [ ] A/B тестирование моделей в проде
- [ ] Canary / shadow deployment

---

## CI/CD для ML

- [ ] **GitHub Actions** / **GitLab CI** - основные в РФ
- [ ] Pre-commit hooks, lint, тесты
- [ ] CI: lint >> tests >> train >> eval >> deploy
- [ ] **CT (Continuous Training)** - переобучение по расписанию/триггеру
- [ ] Feature stores: **Feast**

---

## Мониторинг

- [ ] **Prometheus + Grafana** - метрики сервиса
- [ ] **Sentry** - ошибки
- [ ] ML-специфичные метрики:
  - latency, throughput, RPS
  - data drift, concept drift
  - prediction distribution
- [ ] **Evidently AI** - ML-мониторинг (open source)
- [ ] LLM-мониторинг: трейсинг, стоимость токенов, качество ответов (Langfuse, Phoenix)
- [ ] Алертинг

---

## Платформы (что встретишь в РФ)

- **Yandex DataSphere** + **Yandex Cloud ML** - Yandex
- **Cloud.ru / SberCloud** - Sber
- **VK Cloud** - VK
- **Selectel ML platform**
- Внутренние платформы (T-Bank, Avito, X5)

---

## Ресурсы

| Ресурс | Уровень |
|---|:---:|
| 🥇 [Made With ML - MLOps course](https://madewithml.com/) | ⭐⭐⭐ |
| 📚 [MLflow Model Registry](https://mlflow.org/docs/latest/ml/model-registry/) | ⭐⭐ |
| 📘 «Designing Machine Learning Systems» - Chip Huyen | ⭐⭐⭐ |
| 📘 «Machine Learning Engineering» - Andriy Burkov | ⭐⭐ |
| 🎥 [MLOps Community](https://mlops.community/) | ⭐⭐ |
| 📚 [Awesome MLOps](https://github.com/visenger/awesome-mlops) | - |

---

## Проект на год. Выпуск и откат

1. В MLflow запиши версию данных, коммит, параметры и метрики. Сохрани вместе преобразования, модель и порог.
2. Собери пакетный расчёт списка для звонков. Для онлайн-сценария добавь FastAPI и проверь, что один и тот же клиент на одну дату получает одинаковый балл обоими способами.
3. Прогони новую версию в теневом режиме. Она считает прогнозы, но не меняет список звонков. Сравни p95, частоту ошибок и долю пропущенных признаков с текущей версией.
4. Назначь проверенной модели алиас `champion` и сохрани номер предыдущей версии. В журнал предсказаний записывай фактический номер версии.
5. На стенде верни алиас на предыдущую версию, перезагрузи модель в сервисе и проверь ответы на контрольных запросах.

Сразу после выпуска отслеживай доступность и распределения признаков. Когда созреют метки, пересчитай Precision@100 по датам прогноза. Отдельно анализируй клиентов, которым уже позвонили.

---

<!-- nav -->
Назад - [💬 6. Modern AI - NLP, LLM, RAG](06_modern_ai.md) / [Оглавление](../../README.md) / Далее - [🏗️ 8. ML System Design](08_system_design.md)
