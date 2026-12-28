# 🎯 10. Pet Projects and Portfolio

[Chapter 10 of 11](../../README.en.md#sections) / [FAQ](notebooks.md) / [Русский](../ru/10_projects.md)

> **Exercise**  |  [Package the churn project](#assemble-the-churn-project)

> Choose a project you can reproduce and explain. Show a decision that changed after an experiment.

---

## 🏆 What Makes a Project Strong

- ✅ **Real problem**, not an "MNIST classification" tutorial
- ✅ Full cycle: **data >> model >> deploy >> monitoring**
- ✅ Clean code: typing, tests, lint, CI
- ✅ Documentation: **README with an architecture diagram**
- ✅ Metrics and comparison with baseline
- ✅ Demo: video / Telegram bot / hosted service
- ✅ **Reproducibility** (`docker compose up`)

---

## 💡 Project Ideas: Junior to Middle

### 🟢 Starter level (1–2 projects during Classical ML)
1. **Apartment price prediction in your city** - CIAN/Avito parsing >> CatBoost >> SHAP >> FastAPI
2. **Job classifier** - predict the specialization from responsibilities without seeing the title.
3. **Churn prediction** on an open dataset >> MLflow + Airflow for retraining

### 🟡 Middle level (Deep Learning)
4. **CV classification / detection** on your own dataset: plant species, road signs, etc.
5. **NLP review classification** in Russian with RuBERT fine-tuning
6. **Your own nanoGPT** trained on a Russian literature corpus, with process notes in README

### 🔴 Multi-component projects
7. **🔥 RAG bot over your own domain knowledge base** - Qdrant + GigaChat/YandexGPT + Telegram
8. **🔥 Recommender** for anime/movies/books - two-tower + ANN (FAISS) + A/B simulation
9. **🔥 End-to-end MLOps platform** - model + DVC + MLflow + k8s + Prometheus + Evidently
10. **🔥 Fine-tune an open LLM (Qwen3 / T-Pro / GigaChat 3) through LoRA** for a concrete task + vLLM serving + your own eval set
11. **🔥 Agent with MCP tools** - e.g. an assistant over your own DB or API, with Langfuse tracing and quality evaluation

### 🤖 Robotics + ML, if the area is interesting
12. **RL agent** for a manipulator in simulation (Isaac Sim / MuJoCo)
13. **Robot CV**: detection + tracking + grasp prediction
14. **VLA (Vision-Language-Action)** - fine-tune an open VLA (OpenVLA, π0 / LeRobot) in simulation

---

## Assemble the churn project

1. Build an [event log](01_foundations.md) and [point-in-time features](03_data.md). Include a late-data test.
2. [Compare with a simple rule](04_classical_ml.md). Record Precision@100 by date and call counts. Evaluate [the intervention](02_math.md) separately.
3. [Release a model](07_mlops.md) and [simulate a batch failure](08_system_design.md). Save the reproduction command and recovery result.

The table below contains illustrative numbers. Replace them with measurements and report the test period, sample size and load.

---

## 📁 Project README Template

````markdown
# Project Name

> One-liner about the project

## 🎯 Task and Motivation
…

## 🏗️ Architecture
[architecture diagram - mermaid or image]

## 📊 Results
| Metric | Baseline | My model |
|---|:---:|:---:|
| F1 | 0.72 | **0.83** |
| Latency p99 | 220 ms | **45 ms** |

## 🚀 Run
```bash
docker compose up
```

## 🧰 Stack
Python, PyTorch, FastAPI, Docker, …

## 📚 What was used
- dataset: …
- model: …
- paper links: …
````

---

## 🏆 Kaggle / Competitions

- Save your validation design, compare local and final scores and explain one failed hypothesis. Include a medal on your resume if you earned one.
- Russian analogues: **AI Journey Contest** (Sber), **Yandex Cup** (ML track), **DataFest** competitions

---

## 🌟 GitHub Profile

- [ ] Pin 3–6 best repos
- [ ] Filled bio with CV/Telegram link
- [ ] Custom profile README (`username/username` repo)
- [ ] Contributions to open source, even issues/docs, are a **big plus**
  - PyTorch, Hugging Face, vLLM, Qdrant, CatBoost, ClearML

---

> [!TIP]
> **[Go to chapter 11. Free courses and books](11_resources.md)**

[Back](09_career.md) / [All chapters](../../README.en.md#sections)
