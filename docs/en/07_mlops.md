# ⚙️ 7. MLOps & Production

[Chapter 7 of 11](../../README.en.md#sections) / [FAQ](notebooks.md) / [Русский](../ru/07_mlops.md)

> **Exercise**  |  [Practise a release and rollback](#year-project-release-and-rollback)

> Reproduce training and release on one machine first. Clusters and automatic retraining can wait.

---

## Containerization

- [ ] **Docker**: Dockerfile, multi-stage build, slim images
- [ ] Docker Compose
- [ ] **Kubernetes** (minimum): pod, deployment, service, ingress, configmap
- [ ] Helm charts (overview)
- [ ] GPU in containers (`nvidia-container-toolkit`)

---

## Versioning

- [ ] **Git** for code
- [ ] **DVC** / **LakeFS** for data
- [ ] **MLflow Model Registry** / **Weights & Biases Artifacts** for models
- [ ] Model Cards

---

## Experiments

- [ ] **MLflow Tracking** - runs, metrics, artifacts
- [ ] **Weights & Biases** - run comparison
- [ ] **ClearML** - open source, self-hostable (useful when SaaS is unavailable)
- [ ] Hydra / OmegaConf - experiment configs

---

## Serving (Inference)

| Approach | When to use |
|---|---|
| **FastAPI + Uvicorn** | simple models, REST/JSON |
| **gRPC** | low latency, binary data |
| **Triton Inference Server** | production GPU, multiple models |
| **Ray Serve** | scaling, autoscaling |
| **vLLM / SGLang** | LLM inference |
| **KServe / BentoML** | serving in k8s / model packaging |
| **ONNX Runtime / TensorRT** | hardware optimization |

- [ ] Request batching
- [ ] Caching (Redis)
- [ ] A/B testing models in production
- [ ] Canary / shadow deployment

---

## CI/CD for ML

- [ ] **GitHub Actions** / **GitLab CI** - main options in Russia
- [ ] Pre-commit hooks, lint, tests
- [ ] CI: lint >> tests >> train >> eval >> deploy
- [ ] **CT (Continuous Training)** - retraining by schedule/trigger
- [ ] Feature stores: **Feast**

---

## Monitoring

- [ ] **Prometheus + Grafana** - service metrics
- [ ] **Sentry** - errors
- [ ] ML-specific metrics:
  - latency, throughput, RPS
  - data drift, concept drift
  - prediction distribution
- [ ] **Evidently AI** - ML monitoring, open source
- [ ] LLM monitoring: tracing, token cost, answer quality (Langfuse, Phoenix)
- [ ] Alerting

---

## Platforms you may see in Russia

- **Yandex DataSphere** + **Yandex Cloud ML** - Yandex
- **Cloud.ru / SberCloud** - Sber
- **VK Cloud** - VK
- **Selectel ML platform**
- Internal platforms (T-Bank, Avito, X5)

---

## Resources

| Resource | Level |
|---|:---:|
| 🥇 [Made With ML - MLOps course](https://madewithml.com/) | ⭐⭐⭐ |
| 📚 [MLflow Model Registry](https://mlflow.org/docs/latest/ml/model-registry/) | ⭐⭐ |
| 📘 "Designing Machine Learning Systems" - Chip Huyen | ⭐⭐⭐ |
| 📘 "Machine Learning Engineering" - Andriy Burkov | ⭐⭐ |
| 🎥 [MLOps Community](https://mlops.community/) | ⭐⭐ |
| 📚 [Awesome MLOps](https://github.com/visenger/awesome-mlops) | - |

---

## Year project. Release and rollback

1. Record the data version, commit, parameters and metrics in MLflow. Bundle transformations, model and decision threshold.
2. Build a batch job for the daily call list. For an online use case, add FastAPI and verify that both paths produce the same score for the same customer and date.
3. Run the candidate in shadow mode. Score customers without changing the call list. Compare p95, errors and missing features against the current release.
4. Assign the `champion` alias to the approved model and save the previous version number. Log the resolved version with every prediction.
5. In staging, restore the old alias, reload the model in the service and replay reference requests.

Monitor availability and feature distributions immediately. Once labels mature, recompute Precision@100 by prediction date. Analyze contacted customers separately.

---

> [!TIP]
> **[Go to chapter 8. ML System Design](08_system_design.md)**

[Back](06_modern_ai.md) / [All chapters](../../README.en.md#sections)
