# Mock interview

## Formats

| Format | Length | What it checks |
|---|---|---|
| ML theory | 30-40 min, 6-8 questions | Classical ML, metrics, validation, math behind it |
| DL and LLM | 30-40 min, 6-8 questions | Deep learning, Transformers, LLM training and serving, RAG |
| MLOps | 30 min, 5-6 questions | Deployment, monitoring, pipelines, reproducibility |
| ML system design | 45-60 min, one case | Structured design of a production ML system |
| ML coding | 30-45 min, one or two tasks | Implementing ML pieces from scratch in Python/NumPy |

## Practising with a partner

Choose a topic from the [question bank](questions.md) or a case below. Agree on a time limit. One person explains their solution while the other takes notes. Ask a follow-up that changes a constraint. For instance, would you keep the same ranking model if the latency budget dropped from 200 ms to 50 ms?

## ML system design cases

Read the short prompt first. Agree on any missing assumptions and sketch your design. Open the review notes once you have a solution.

1. **Product recommendations on a marketplace homepage.** ~30M DAU, 100M items.

   <details>
   <summary>Review notes</summary>

   - Business metric (GMV, CTR, retention) vs offline metrics
   - Candidate generation (two-tower, ALS, popular, recent views) + ranking (GBDT / neural) + re-ranking (diversity, business rules)
   - Features
   - Cold start
   - Position bias
   - A/B test
   - Latency.

   </details>

2. **Search ranking for classifieds.**

   <details>
   <summary>Review notes</summary>

   - Query understanding, BM25 + embeddings retrieval, learning to rank (pointwise/pairwise/listwise, LambdaMART), relevance labels from assessors vs clicks, NDCG, freshness, spam.

   </details>

3. **Card transaction antifraud.**

   <details>
   <summary>Review notes</summary>

   - Extreme imbalance, cost of FP vs FN, real-time features (velocity), latency < 100 ms, delayed labels, rules + model, threshold by business cost, drift from adversaries, explainability for compliance.

   </details>

4. **Support chatbot with RAG for a bank.**

   <details>
   <summary>Review notes</summary>

   - Scope and escalation to human, document ingestion and updates, chunking, hybrid retrieval + reranker, LLM choice (API vs self-hosted, 152-FZ personal data constraints), guardrails and prompt injection, evals (golden set, LLM-as-judge, human review), cost per conversation.

   </details>

5. **ETA prediction for food delivery.**

   <details>
   <summary>Review notes</summary>

   - Components (cooking, courier to restaurant, delivery), features (traffic, weather, load), loss choice and quantiles, online updates, evaluation by MAE and by share of late orders, feedback loop with dispatch.

   </details>

6. **Content moderation for user listings / comments.**

   <details>
   <summary>Review notes</summary>

   - Multi-label policy, text + image, precision/recall per class, human-in-the-loop queue, active learning, latency vs batch, adversarial users.

   </details>

7. **Demand forecasting for a grocery chain.**

   <details>
   <summary>Review notes</summary>

   - Granularity (store × SKU × day), hierarchy, promotions and holidays, stockouts censor demand, metrics (WAPE), backtesting, baseline, retraining cadence.

   </details>

8. **LLM serving platform for internal teams.** (Senior)

   <details>
   <summary>Review notes</summary>

   - Multi-model routing, vLLM/SGLang, GPU utilization, quotas and isolation, batching, quantization, observability (TTFT, TPOT, cost), evals before upgrades, fallbacks.

   </details>


## ML coding tasks

Pick a task and write a small test case before implementing it. For ROC-AUC, try a positive and a negative sample with the same score. What value should the function return?

- **J** Implement k-means in NumPy (init, assign, update, convergence).
- **J** Compute ROC-AUC from scores and labels without sklearn.
- **J** Logistic regression with gradient descent in NumPy.
- **M** Scaled dot-product attention with a causal mask in NumPy or PyTorch.
- **M** A PyTorch training loop with validation, early stopping and gradient clipping.
- **M** Stratified train/val split by group (no group in both sets).
- **S** Top-k sampling with temperature for an LLM decoding step; then nucleus (top-p).

## Review your answer

For a design, walk through one request end to end. Where do the labels come from? Which features are available at prediction time? What happens if a dependency is slow? Compare the result with a baseline and explain how to measure the difference after launch.

For code, try an edge case and explain the time and memory costs. Make sure your partner can follow the implementation.

| Score | What happened |
| --- | --- |
| 4 | You explained a sound solution, weighed alternatives and handled the follow-up. |
| 3 | You got there with a hint or missed a minor detail. |
| 2 | You made some progress but left a key issue unresolved. |
| 1 | You need to revisit the underlying concept. |

Keep a [short record](../PROGRESS.en.md) of the question, the hint you needed and one thing to try next time. Use the [topic index](roadmap.md) to find a chapter to review.
