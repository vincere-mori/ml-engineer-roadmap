# ML interview questions

[Practice guide](interview.md) / [Topics to review](roadmap.md) / [Подготовка на русском](README.md)

Pick a topic and answer a question aloud before opening the notes. The labels indicate the intended level of each prompt. **J** stands for junior, **M** for middle and **S** for senior.

## 1. Foundations (Python, CS)

**J** What is the difference between a list and a tuple, and when can a tuple serve as a dictionary key?

<details>
<summary>Answer notes</summary>

- Mutability
- Dict keys must be hashable
- A tuple is hashable only if all its elements are.

</details>

**J** What does a generator give you compared to returning a list?

<details>
<summary>Answer notes</summary>

- Lazy evaluation, memory, `yield`, can be consumed once, useful for streaming data / batches.

</details>

**J** Explain the mutable default argument bug.

<details>
<summary>Answer notes</summary>

- Default evaluated once at def time
- Shared between calls
- Fix with `None`.

</details>

**M** What is the GIL and when do threads still help in Python? When do you use processes?

<details>
<summary>Answer notes</summary>

- In a GIL-enabled CPython interpreter, only one thread runs Python bytecode at a time
- Threads help with I/O and native code that releases the GIL
- Use processes for CPU-bound Python work

</details>

**M** How does a decorator with arguments work? Why `functools.wraps`?

<details>
<summary>Answer notes</summary>

- Three levels of functions
- Wraps keeps name/docstring/signature.

</details>

**M** asyncio: what happens if you call a blocking function inside a coroutine in a FastAPI endpoint?

<details>
<summary>Answer notes</summary>

- Blocks the event loop, all requests stall
- Use sync endpoint (threadpool), `run_in_executor`, or async client.

</details>

**J** Big-O of lookup in list vs set vs dict; how is dict implemented?

<details>
<summary>Answer notes</summary>

- O(n) vs O(1) average
- Hash table
- Collisions
- Worst case.

</details>

**M** Find top-K frequent elements in a stream that does not fit in memory.

<details>
<summary>Answer notes</summary>

- Heap of size K for exact on counts
- Count-Min Sketch / Misra-Gries for approximate
- Trade-offs.

</details>

## 2. Math and statistics

**J** What is the geometric meaning of eigenvectors? How are they related to PCA?

<details>
<summary>Answer notes</summary>

- Directions only scaled by the matrix
- PCA = eigenvectors of covariance matrix = right singular vectors of centered data
- Variance explained.

</details>

**J** Derive the closed-form solution of linear regression with MSE.

<details>
<summary>Answer notes</summary>

- W = (XᵀX)⁻¹Xᵀy
- Gradient set to zero
- XᵀX may be singular, then ridge or pseudo-inverse
- Cost O(d³).

</details>

**J** What is a p-value? What it is not?

<details>
<summary>Answer notes</summary>

- Probability of data this extreme or more given H0
- Not P(H0 true)
- Depends on sample size.

</details>

**M** Design an A/B test for a new ranking model on a marketplace. How do you pick the sample size?

<details>
<summary>Answer notes</summary>

- Metric and unit of randomization
- MDE, alpha, power
- Variance of metric
- Duration and weekly seasonality
- Peeking problem
- Ratio metrics need delta method or bootstrap
- Network effects.

</details>

**M** MLE vs MAP. How does L2 regularization relate to MAP?

<details>
<summary>Answer notes</summary>

- MAP adds a prior
- Gaussian prior on weights gives L2, Laplace gives L1.

</details>

**M** Why does the CLT matter for A/B tests, and when does it fail you?

<details>
<summary>Answer notes</summary>

- Sample means approx normal
- Heavy tails, small samples, ratio metrics, dependent observations.

</details>

**S** You have many metrics and many variants in experiments. What goes wrong and what do you do?

<details>
<summary>Answer notes</summary>

- Multiple comparisons
- Bonferroni / Holm / FDR
- Primary vs guardrail metrics
- Pre-registration
- CUPED for variance reduction.

</details>

## 3. Data (SQL, pipelines)

**J** Difference between `WHERE` and `HAVING`; `ROW_NUMBER` vs `RANK` vs `DENSE_RANK`.

<details>
<summary>Answer notes</summary>

- Filter before vs after aggregation
- Ties behaviour.

</details>

**J** Write a query: for each user, the time since their previous order.

<details>
<summary>Answer notes</summary>

- `LAG(order_ts) OVER (PARTITION BY user_id ORDER BY order_ts)`.

</details>

**M** A query got slow after the table grew 10x. How do you investigate?

<details>
<summary>Answer notes</summary>

- EXPLAIN / EXPLAIN ANALYZE
- Indexes and selectivity
- Seq scan vs index scan
- Partitioning
- Stats
- Join order.

</details>

**M** Why ClickHouse for analytics and not Postgres? When is it a bad choice?

<details>
<summary>Answer notes</summary>

- Column storage, compression, vectorized execution
- Bad for point updates/deletes, OLTP, many small transactions.

</details>

**M** How do you build point-in-time correct features for training?

<details>
<summary>Answer notes</summary>

- Features as of prediction time
- Event timestamps
- As-of joins
- Avoiding future data
- Feature store offline/online consistency.

</details>

**S** Online features for real-time inference: architecture and failure modes.

<details>
<summary>Answer notes</summary>

- Streaming (Kafka, Flink), online store (Redis etc.), training-serving skew, freshness SLA, backfills, fallback defaults.

</details>

**J** A purchase happened yesterday but arrived at noon today. Does it belong in this morning's churn features?

<details>
<summary>Answer notes</summary>

- Distinguish event time and availability time, reproduce what was known at prediction, test a late row and a replayed duplicate.

</details>

## 4. Classical ML

**J** Bias-variance trade-off with an example of each failure.

<details>
<summary>Answer notes</summary>

- Underfit vs overfit
- Model complexity
- Regularization
- More data reduces variance.

</details>

**J** Precision, recall, F1, ROC-AUC, PR-AUC. Which one for fraud with 0.1% positives?

<details>
<summary>Answer notes</summary>

- Definitions
- ROC-AUC can look great on imbalanced data
- PR-AUC or recall at fixed precision
- Business costs.

</details>

**J** How does a decision tree choose a split? Why are single trees unstable?

<details>
<summary>Answer notes</summary>

- Impurity decrease (Gini, entropy, MSE)
- Greedy
- High variance.

</details>

**M** Random forest vs gradient boosting: how they reduce error, which hyperparameters matter.

<details>
<summary>Answer notes</summary>

- Bagging reduces variance, boosting reduces bias
- RF: n_estimators, max_features
- GB: learning rate, n_estimators, depth, early stopping.

</details>

**M** What is special about CatBoost?

<details>
<summary>Answer notes</summary>

- Ordered target statistics for categorical features (fights target leakage)
- Ordered boosting
- Symmetric (oblivious) trees, fast inference.

</details>

**M** Give three examples of data leakage and how to catch them.

<details>
<summary>Answer notes</summary>

- Target encoding without folds
- Scaler/imputer fit before split
- Random split on time series
- Duplicates across train/test
- Features computed after the event
- Suspiciously high scores, feature importance check, adversarial validation.

</details>

**M** Your offline AUC improved, but the A/B test shows no effect. Possible reasons?

<details>
<summary>Answer notes</summary>

- Offline metric not aligned with business metric
- Leakage
- Distribution shift
- Training-serving skew
- Position bias / feedback loops
- Underpowered test.

</details>

**S** How would you validate a model for demand forecasting across thousands of SKUs?

<details>
<summary>Answer notes</summary>

- Time-based backtesting with rolling origin
- Group-aware splits
- Metrics like WAPE / MASE
- Hierarchy
- Cold start
- Baseline (seasonal naive).

</details>

**M** How does ALS for implicit feedback work, and how do you evaluate a recommender offline?

<details>
<summary>Answer notes</summary>

- Matrix factorization, alternating least squares, confidence weights
- Time split
- Recall@K, NDCG@K
- Popularity baseline
- Coverage.

</details>

**M** A retention team can call at most 100 users per day. Does higher ROC-AUC guarantee a better call list?

<details>
<summary>Answer notes</summary>

- Compare daily Precision@100 on future periods, choose the cutoff on validation, respect capacity, distinguish high risk from incremental impact using a control group.

</details>

## 5. Deep Learning

**J** Walk through backprop for a 2-layer MLP.

<details>
<summary>Answer notes</summary>

- Forward pass caches
- Chain rule
- Gradient w.r.t. weights and inputs
- Shapes.

</details>

**J** Why ReLU over sigmoid in hidden layers?

<details>
<summary>Answer notes</summary>

- Vanishing gradients in saturated sigmoid
- Cheap
- Dead ReLU issue.

</details>

**M** BatchNorm vs LayerNorm. Why do Transformers use LayerNorm (often RMSNorm)?

<details>
<summary>Answer notes</summary>

- Normalize over batch vs features
- Batch-size dependence
- Sequence lengths
- Pre-norm stabilizes training.

</details>

**M** Adam vs AdamW. What does weight decay do differently?

<details>
<summary>Answer notes</summary>

- Decoupled weight decay
- L2 in Adam gets scaled by adaptive LR.

</details>

**M** Training loss is NaN after a few hundred steps. Debug plan.

<details>
<summary>Answer notes</summary>

- LR too high, warmup
- Fp16 overflow, use bf16 / loss scaling
- Bad data
- Log(0)
- Gradient clipping
- Overfit a single batch first.

</details>

**M** What do mixed precision and `torch.compile` give you, and what are the pitfalls?

<details>
<summary>Answer notes</summary>

- Speed and memory with bf16/fp16
- Numerical issues
- Compile graph breaks, recompilation with dynamic shapes.

</details>

**S** How does DDP work? When do you need FSDP / ZeRO instead?

<details>
<summary>Answer notes</summary>

- Each GPU full model copy, all-reduce gradients
- Model does not fit on one GPU → shard params/grads/optimizer states
- Communication overhead.

</details>

**M** GPU utilization drops during training. What would you profile first?

<details>
<summary>Answer notes</summary>

- Steady-state trace after warm-up, loader stalls, transfers, kernel time, memory, change one parameter and check both throughput and validation quality.

</details>

## 6. Modern AI (NLP, LLM, RAG)

**J** Explain self-attention. Why divide by √d?

<details>
<summary>Answer notes</summary>

- Q, K, V
- Softmax(QKᵀ/√d)V
- Large dot products saturate softmax.

</details>

**J** BPE tokenization: how it works and why it matters for Russian text.

<details>
<summary>Answer notes</summary>

- Merges frequent pairs
- Russian often takes more tokens per word in English-centric tokenizers → cost and context.

</details>

**M** What is the KV cache and how does it affect memory?

<details>
<summary>Answer notes</summary>

- Cache K and V of previous tokens
- Memory grows with layers × heads × seq_len × batch
- GQA/MQA reduce it
- PagedAttention in vLLM.

</details>

**M** LoRA: what is trained, why it works, how to choose rank.

<details>
<summary>Answer notes</summary>

- Low-rank update to frozen weights
- Few parameters
- QLoRA with 4-bit base
- Rank/alpha trade-off
- Which layers.

</details>

**M** Build a RAG over company documents in Russian. Walk through the pipeline and how you evaluate it.

<details>
<summary>Answer notes</summary>

- Chunking strategy, multilingual/Russian embeddings (compare on ruMTEB), hybrid BM25 + dense, reranker, prompt with citations
- Eval retrieval (recall@k) and generation (faithfulness, answer correctness) on a golden set
- LLM-as-judge with calibration.

</details>

**M** SFT vs RLHF vs DPO. What does each need in data?

<details>
<summary>Answer notes</summary>

- Demonstrations
- Preference pairs + reward model + PPO
- DPO optimizes on pairs directly without reward model.

</details>

**M** How do you reduce LLM hallucinations in a product?

<details>
<summary>Answer notes</summary>

- Grounding via RAG, citations, refusing when context lacks answer, constrained/structured output, evals, temperature.

</details>

**S** You serve an 8B model and p99 latency is too high under load. Options?

<details>
<summary>Answer notes</summary>

- Continuous batching (vLLM/SGLang), quantization (AWQ, FP8), speculative decoding, prefix caching, smaller model / distillation, limit max tokens, horizontal scaling
- Measure TTFT vs TPOT separately.

</details>

**S** What changed with reasoning models and RL on verifiable rewards?

<details>
<summary>Answer notes</summary>

- Models trained to produce long chains of thought
- GRPO / RLVR on math and code with automatic checking
- Test-time compute trade-off between cost/latency and quality.

</details>

**M** What is MCP and how does tool calling work under the hood?

<details>
<summary>Answer notes</summary>

- Model outputs a structured call, runtime executes, result goes back to context
- MCP standardizes how tools/resources are exposed to agents
- Security risks like prompt injection.

</details>

**M** Retrieval Hit@3 improved but support escalations increased. What would you measure next?

<details>
<summary>Answer notes</summary>

- Same queries and corpus versions, truncation after retrieval, oracle-context run, correctness and abstention by slice, conflicting documents.

</details>

## 7. MLOps

**J** Why a multi-stage Docker build? How do you keep an ML image small?

<details>
<summary>Answer notes</summary>

- Build deps separate from runtime
- Slim base
- No cache dirs
- CPU vs CUDA images.

</details>

**J** What do you log in MLflow (or analogue) for an experiment?

<details>
<summary>Answer notes</summary>

- Params, metrics, artifacts, code version, data version, environment.

</details>

**M** How do you detect data drift and concept drift? What do you do when it alerts?

<details>
<summary>Answer notes</summary>

- Feature distribution tests (PSI, KS), prediction distribution
- Concept drift needs labels or proxies
- Investigate before retraining
- Retrain triggers.

</details>

**M** Canary vs shadow deployment vs A/B test.

<details>
<summary>Answer notes</summary>

- Small share of real traffic
- Mirrored traffic without affecting users
- Statistically measured comparison.

</details>

**M** What is training-serving skew and how do you prevent it?

<details>
<summary>Answer notes</summary>

- Different feature code paths
- Shared feature definitions / feature store
- Logging served features
- Consistency checks.

</details>

**S** Design CI/CD for a model that retrains weekly.

<details>
<summary>Answer notes</summary>

- Data validation, training pipeline, evaluation gates vs current prod model, registry, staged rollout, rollback, monitoring, reproducibility.

</details>

**S** A scoring service has healthy latency but 70% of customers now have no recent orders. Labels arrive next month. Should you roll back?

<details>
<summary>Answer notes</summary>

- Check ingestion freshness, partitions and joins, score old and new models on the same snapshot, pause unsafe batches, correct the faulty component, replay idempotently and evaluate mature cohorts later.

</details>

## 8. ML System Design

For a full session, pick a [system design case](interview.md#ml-system-design-cases).

**M** Why are two-tower models the default for candidate retrieval?

<details>
<summary>Answer notes</summary>

- Precompute item embeddings, ANN search, scale to millions
- Ranking stage is heavier.

</details>

**M** How do you build an end-to-end latency budget?

<details>
<summary>Answer notes</summary>

- Per-stage budget (network, feature fetch, retrieval, ranking, post-processing)
- P99 not mean
- Caching.

</details>

**S** Online learning vs periodic batch retraining: when each?

<details>
<summary>Answer notes</summary>

- Freshness needs, stability, feedback loops, infra cost.

</details>
