# 🗄️ 3. Data Engineering для ML

> [📋 Оглавление](../../README.md) / [Бесплатные материалы](11_resources.md) / [English](../en/03_data.md)

> Для первой витрины хватит SQL и pandas. Spark и очереди сообщений изучай, когда появится задача с большим объёмом или потоком событий.

---

## SQL (Advanced)

- [ ] JOIN'ы (INNER, LEFT, FULL, CROSS, SEMI, ANTI)
- [ ] Оконные функции: `ROW_NUMBER`, `LAG/LEAD`, `SUM() OVER`
- [ ] CTE, рекурсивные CTE
- [ ] Подзапросы, EXISTS vs IN
- [ ] Индексы, EXPLAIN, оптимизация
- [ ] Партицирование, шардирование
- [ ] PostgreSQL, ClickHouse

📚 **Ресурсы:**
- [Stepik - Введение в SQL](https://stepik.org/course/63054)
- [SQL-EX](https://sql-ex.ru/) - задачи
- [DataLemur](https://datalemur.com/) - задачи с собесов
- [ClickHouse документация](https://clickhouse.com/docs/ru)

---

## Pandas / Polars / NumPy

- [ ] NumPy: vectorization, broadcasting, fancy indexing
- [ ] Pandas: groupby, merge, pivot, apply vs vectorize
- [ ] Оптимизация по памяти (`category`, `int8`)
- [ ] **Polars** - lazy API, scan_parquet, collect
- [ ] **DuckDB** - SQL по Parquet/CSV прямо в ноутбуке, без сервера
- [ ] EDA: построение профиля датасета, поиск аномалий

---

## Big Data Stack

- [ ] **Apache Spark** (PySpark) - разбиение данных, shuffle, перекос ключей
  - DataFrame API, Spark SQL
  - Партицирование, broadcast join
  - UDF, Pandas UDF
- [ ] **Hadoop / HDFS** - обзорно
- [ ] **Hive / Trino / Presto** - SQL поверх big data

---

## Оркестрация и пайплайны

- [ ] **Apache Airflow**
  - DAG, операторы, sensors, TaskFlow API
  - XCom, branching, dynamic DAGs
- [ ] **dbt** - трансформации в DWH
- [ ] Альтернативы: Prefect, Dagster

---

## Стриминг

- [ ] **Apache Kafka** (продьюсеры/консьюмеры, топики, партиции)
- [ ] Spark Streaming / Flink (обзорно)
- [ ] Use case: онлайн-фичи для ML, real-time inference

---

## Хранилища данных

| Тип | Технологии | Где встретишь |
|---|---|---|
| OLTP | PostgreSQL, MySQL | Любые backend |
| OLAP | ClickHouse, Greenplum | Yandex, Avito, X5 |
| DWH | Snowflake, BigQuery (реже в РФ) | - |
| Data Lake | S3 / HDFS + Parquet/Iceberg | Sber, T-Bank |
| Vector DB | Qdrant, Milvus, Weaviate, pgvector | LLM/RAG |
| Feature Store | Feast, собственные решения | Yandex, Sber |

---

## Проект на год. Витрина на момент прогноза

Пусть `t` - начало дня в UTC. Для каждого клиента с покупкой за последние 90 дней предсказываем, что он не купит ничего в ближайшие 30 дней.

- [ ] Возьми только события с `event_at < t` и `received_at < t`. Для признаков посчитай число заказов за 7 и 30 дней и время с последней покупки.
- [ ] Метка оттока равна 1, если за интервал `[t, t + 30 дней)` покупок нет. Для разметки дождись закрытия окна и поступления запоздавших событий.
- [ ] Проверь уникальность пары `(user_id, t)` и совпадение признаков в обучении и сервисе.
- [ ] Добавь покупку за вчера, которая пришла в систему сегодня в полдень. В утреннем прогнозе её не должно быть.

Принцип соединения по времени разобран в [документации Feast](https://docs.feast.dev/getting-started/concepts/point-in-time-joins). Для упражнения хватит SQL.

---

## Контрольный проект

ETL-пайплайн на Airflow:
1. Тянет данные из публичного API (например, hh.ru вакансии).
2. Чистит/обогащает в PySpark.
3. Грузит в PostgreSQL и ClickHouse.
4. Делает витрину для дашборда (Superset/Metabase).
5. Деплой через `docker compose`.

---

<!-- nav -->
Назад - [📐 2. Математика для ML](02_math.md) / [Оглавление](../../README.md) / Далее - [🤖 4. Classical ML](04_classical_ml.md)
