# Журнал экспериментов

**Русский** / [English](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/PROGRESS.en.md) / [К главам](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/README.md#разделы)

Скопируй этот файл в свой проект. Отмечай, что уже получается без подсказки. Для каждого эксперимента оставь короткую запись о том, какое решение принял и почему.

<details>
<summary><strong>Что уже получается</strong></summary>
<p></p>

- [ ] [01. Python и тесты](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/ru/01_foundations.md). Отличить повтор заказа от исправления суммы.
- [ ] [02. Математика](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/ru/02_math.md). Найти ближайший образец цифры и объяснить выбор.
- [ ] [03. Данные для ML](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/ru/03_data.md). Сверить SQL и pandas на заказе, который пришёл с опозданием.
- [ ] [04. Выбор модели](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/ru/04_classical_ml.md). Выбрать список для обзвона и назвать метрику.

После главы 4 выбери одну ветку. Для своего проекта можно сразу перейти к велопрокату в главе 10. После любой ветки вернись к главе 7.

- [ ] [05. Нейросети](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/ru/05_deep_learning.md). Проверить, может ли сеть запомнить один батч.
- [ ] [06. NLP и RAG](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/ru/06_modern_ai.md). Отделить ошибку поиска от ошибки в ответе.
- [ ] [10. Велопрокат](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/ru/10_projects.md). Сравнить два прогноза поездок и объяснить худший день.

- [ ] [07. MLOps](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/ru/07_mlops.md). Повторить расчёт и сравнить состав двух списков.
- [ ] [08. ML System Design](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/ru/08_system_design.md). Решить, можно ли передавать список операторам.
- [ ] [09. Интервью](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/ru/09_career.md). Описать свой вклад и результат в двух строках.

</details>

## Задачи с тестами

- [ ] [Заказ пришёл второй раз](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/ru/03_data.md#заказ-пришёл-второй-раз)
- [ ] [Список с отказами от звонков](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/ru/04_classical_ml.md#список-с-отказами-от-звонков)
- [ ] [Что даст переобучение перед сменой](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/ru/07_mlops.md#что-даст-переобучение-перед-сменой)

К каждой задаче приложи свой тест, на котором первая версия кода ошибалась.

## Пример записи

**Задача.** Выбрать 100 клиентов, которые с большой вероятностью не вернутся в ближайшие 30 дней.

**Гипотеза.** Если добавить число покупок к давности последнего заказа, список станет точнее.

| На каком срезе | По давности | По группам |
| --- | ---: | ---: |
| День 130, валидация | 64/100 | 62/100 |
| День 180, тест | 70/100 | 67/100 |

**Решение.** Пока оставляю правило по давности. В модели одна группа объединяет клиентов с 15 и 80 днями без покупки. Проверю, сколько человек получили одинаковый балл на границе списка.

[Данные и условия](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/lab/README.md#2-прогноз-оттока) / [Код](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/lab/churn.py)

## Мой эксперимент

| Что зафиксировать | Запись |
| --- | --- |
| Вопрос и критерий успеха | |
| Версия данных, даты и разбиение | |
| Коммит и команда запуска | |
| С чем сравниваю | |
| Что изменилось в метрике | |
| Где стало хуже и для кого | |
| Решение и следующий шаг | |

## Перед публикацией

- [ ] После запуска из чистой копии получаю те же метрики.
- [ ] Могу найти прогноз отдельного примера и объяснить ошибку.
- [ ] Проверил, как ведёт себя система при пропуске входных данных.
- [ ] Знаю, как вернуть предыдущую версию и проверить результат.

[Разбор проекта](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/ru/10_projects.md) / [Подготовка к собеседованию](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/ru/09_career.md)

## Перед выпуском

[Проверить, как изменились списки клиентов](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/ru/review.md)

| Вопрос | Твоё решение |
| --- | --- |
| На каких данных выбрана версия и что отложено на финальную проверку? | |
| Кому стало хуже? Приведи один пример | |
| Как повторить результат из чистой копии проекта? | |
| При каком сигнале остановишь запуск и как вернёшь прошлую версию? | |
