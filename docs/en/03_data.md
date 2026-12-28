# 🗄️ 3. Data Engineering for ML

[Chapter 3 of 11](../../README.en.md#sections) / [FAQ](notebooks.md) / [Русский](../ru/03_data.md)

> **Exercise**  |  [Rebuild a historical feature table](#year-project-point-in-time-features)

> Start with SQL and pandas. Add Spark and message queues when you have a volume or streaming requirement.

---

## SQL (Advanced)

- [ ] JOINs (INNER, LEFT, FULL, CROSS, SEMI, ANTI)
- [ ] Window functions: `ROW_NUMBER`, `LAG/LEAD`, `SUM() OVER`
- [ ] CTEs, recursive CTEs
- [ ] Subqueries, EXISTS vs IN
- [ ] Indexes, EXPLAIN, optimization
- [ ] Partitioning, sharding
- [ ] PostgreSQL, ClickHouse

📚 **Resources:**
- [Stepik - Introduction to SQL](https://stepik.org/course/63054)
- [SQL-EX](https://sql-ex.ru/) - exercises
- [DataLemur](https://datalemur.com/) - interview-style tasks
- [ClickHouse documentation](https://clickhouse.com/docs/ru)

---

## Pandas / Polars / NumPy

- [ ] NumPy: vectorization, broadcasting, fancy indexing
- [ ] Pandas: groupby, merge, pivot, apply vs vectorize
- [ ] Memory optimization (`category`, `int8`)
- [ ] **Polars** - lazy API, scan_parquet, collect
- [ ] **DuckDB** - SQL over Parquet/CSV right in a notebook, no server
- [ ] EDA: dataset profiling, anomaly search

---

## Big Data Stack

- [ ] **Apache Spark** (PySpark) - partitioning, shuffles and key skew
  - DataFrame API, Spark SQL
  - Partitioning, broadcast join
  - UDF, Pandas UDF
- [ ] **Hadoop / HDFS** - overview
- [ ] **Hive / Trino / Presto** - SQL over big data

---

## Orchestration and Pipelines

- [ ] **Apache Airflow**
  - DAG, operators, sensors, TaskFlow API
  - XCom, branching, dynamic DAGs
- [ ] **dbt** - transformations in DWH
- [ ] Alternatives: Prefect, Dagster

---

## Streaming

- [ ] **Apache Kafka** (producers/consumers, topics, partitions)
- [ ] Spark Streaming / Flink (overview)
- [ ] Use case: online features for ML, real-time inference

---

## Data Storages

| Type | Technologies | Where you will see it |
|---|---|---|
| OLTP | PostgreSQL, MySQL | Any backend |
| OLAP | ClickHouse, Greenplum | Yandex, Avito, X5 |
| DWH | Snowflake, BigQuery (less common in Russia) | - |
| Data Lake | S3 / HDFS + Parquet/Iceberg | Sber, T-Bank |
| Vector DB | Qdrant, Milvus, Weaviate, pgvector | LLM/RAG |
| Feature Store | Feast, in-house solutions | Yandex, Sber |

---

## Year project. Point-in-time features

[Run the churn lab](../../lab/README.en.md#2-churn-prediction) and inspect the [feature tests](../../lab/test_churn.py).

Let `t` be midnight UTC. For each customer with a purchase in the last 90 days, predict whether they will make no purchase in the next 30 days.

- [ ] Keep only events where `event_at < t` and `received_at < t`. Count orders over 7 and 30 days and compute time since the last purchase.
- [ ] Set the churn label to 1 for no purchases in `[t, t + 30 days)`. Wait for the full window and late events before labeling.
- [ ] Check that `(user_id, t)` is unique and compare training features with serving features.
- [ ] Add a purchase made yesterday that arrived at noon today. It must be absent from this morning's features.

See [Feast point-in-time joins](https://docs.feast.dev/getting-started/concepts/point-in-time-joins) for the idea. SQL is enough for this exercise.

---

## Checkpoint project

An ETL pipeline in Airflow:
1. Pulls data from a public API, for example hh.ru vacancies.
2. Cleans/enriches it in PySpark.
3. Loads it into PostgreSQL and ClickHouse.
4. Builds a data mart for a dashboard (Superset/Metabase).
5. Deploys through `docker compose`.

---

> [!TIP]
> **[Go to chapter 4. Classical ML](04_classical_ml.md)**

[Back](02_math.md) / [All chapters](../../README.en.md#sections)
