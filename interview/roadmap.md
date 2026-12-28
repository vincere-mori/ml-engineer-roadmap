# Topics to review

[Roadmap](../README.en.md) / [Question bank](questions.md) / [Practice cases](interview.md)

| # | Section | File | Core of the section | Typical time |
|---|---|---|---|---|
| 1 | Foundations | [EN](../docs/en/01_foundations.md) / [RU](../docs/ru/01_foundations.md) | Python beyond basics (OOP, generators, typing, asyncio, GIL, pytest), algorithms and Big-O, Linux, Git, uv/ruff | 1-2 months |
| 2 | Math | [EN](../docs/en/02_math.md) / [RU](../docs/ru/02_math.md) | Linear algebra (SVD, PCA), calculus and chain rule, probability and statistics, hypothesis tests, A/B tests, optimization | in parallel |
| 3 | Data | [EN](../docs/en/03_data.md) / [RU](../docs/ru/03_data.md) | Advanced SQL (window functions, EXPLAIN), Pandas/Polars/DuckDB, Spark, Airflow, Kafka, ClickHouse | 1-2 months |
| 4 | Classical ML | [EN](../docs/en/04_classical_ml.md) / [RU](../docs/ru/04_classical_ml.md) | Linear models, trees, gradient boosting (CatBoost!), metrics, validation, leakage, recsys basics | 2-3 months |
| 5 | Deep Learning | [EN](../docs/en/05_deep_learning.md) / [RU](../docs/ru/05_deep_learning.md) | Backprop, optimizers, normalization, CNN, Transformer, PyTorch, mixed precision, DDP | 2-3 months |
| 6 | Modern AI | [EN](../docs/en/06_modern_ai.md) / [RU](../docs/ru/06_modern_ai.md) | Transformers, LLM training and inference, LoRA, RAG, evals, agents and MCP, Russian LLMs | 2-3 months |
| 7 | MLOps | [EN](../docs/en/07_mlops.md) / [RU](../docs/ru/07_mlops.md) | Docker, k8s, MLflow, DVC, serving (FastAPI, Triton, vLLM), CI/CD, monitoring and drift | 2 months |
| 8 | ML System Design | [EN](../docs/en/08_system_design.md) / [RU](../docs/ru/08_system_design.md) | Interview framework, typical cases: recommendations, search, antifraud, RAG, ETA, demand | 1 month |
| 9 | Career | [EN](../docs/en/09_career.md) / [RU](../docs/ru/09_career.md) | Internships, job boards, resume, interview stages, negotiation | ongoing |
| 10 | Projects | [EN](../docs/en/10_projects.md) / [RU](../docs/ru/10_projects.md) | What makes a pet project strong, project ideas by level, README template | ongoing |
| 11 | Resources | [EN](../docs/en/11_resources.md) / [RU](../docs/ru/11_resources.md) | Courses, books (with legal free versions), channels, conferences | - |

## 2027 project track

For a hands-on plan, reuse the churn prediction case across chapters. Start with deduplicated events (1), separate the effect of outreach from churn risk (2), build features as of midnight (3) and evaluate a daily list of up to 100 customers (4). Then release a versioned model (7), rehearse a missing batch (8) and publish the evidence (10).

For deep learning, try the profiling exercise in chapter 5. For LLM systems, compare retrieval and generation in chapter 6.

## Choosing questions

Start with the junior questions on data, validation and model evaluation. Once you can explain your choices with an example, try a middle or senior question on the same topic. For system design practice, choose a case close to your project and change one constraint.
