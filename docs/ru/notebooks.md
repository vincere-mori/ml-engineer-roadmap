# FAQ

[Все главы](../../README.md#разделы) / [English](../en/notebooks.md)

[Запуск кода](#запуск-кода) / [Как сохранить решения](#как-сохранить-решения) / [Задания с тестами](#задания-с-тестами) / [Разбор результатов](#разбор-результатов)

## С чего начать

<details>
<summary><strong>Сколько математики нужно для старта?</strong></summary>
<p></p>

> Для [первого классификатора](02_math.md#на-что-похож-рисунок) достаточно понимать, что такое среднее и расстояние между точками. Попробуй посчитать, какой из двух образцов ближе к новому рисунку.
>
> Производные пригодятся, когда дойдёшь до изменения весов, а вероятность и статистика понадобятся для сравнения экспериментов. В [главе 2](02_math.md) есть примеры для каждой темы.

</details>

<details>
<summary><strong>Что учить для работы с таблицами?</strong></summary>
<p></p>

> Пройди [подготовку данных](03_data.md) и [классический ML](04_classical_ml.md), затем возьми [задачу велопроката](10_projects.md). Когда появится первый прогноз, вернись к [повторному запуску](07_mlops.md). Нейросети и языковые модели для этого проекта можно отложить.

</details>

<details>
<summary><strong>Уже пишу на Python. Где задачи посложнее?</strong></summary>
<p></p>

> Если уже пишешь на Python, начни с [заказов за прошлые 90 дней](03_data.md#заказ-пришёл-второй-раз). Затем [собери список для обзвона](04_classical_ml.md#список-с-отказами-от-звонков) и [проверь его на двух датах](07_mlops.md#что-даст-переобучение-перед-сменой). Для собеседования попробуй [объяснить, почему поменялись 54 имени](review.md).

</details>

<details>
<summary><strong>Как заниматься после работы?</strong></summary>
<p></p>

> Начни с [заказов](03_data.md). За один вечер собери выборку на одну дату, за следующий сравни её с SQL. Когда данные совпадут, [сравни два списка клиентов](04_classical_ml.md) и [запиши решение](../../PROGRESS.md#мой-эксперимент).
>
> Дальше выбери одну задачу. Для своего проекта подойдёт [велопрокат](10_projects.md), для практики с нейросетями [цифры](05_deep_learning.md). После любой ветки [повтори запуск в чистом окружении](07_mlops.md).

</details>

## Запуск кода

<details>
<summary><strong>Как проверить свою функцию в блокноте?</strong></summary>
<p></p>

> В [Colab](https://colab.research.google.com/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/digits.ipynb) сначала выбери «Выполнить все». В задании замени `return None` своим кодом и нажми `Shift+Enter` дважды. Если исправил функцию, запусти заново и её, и проверку под ней.
>
> В [molab](https://molab.marimo.io/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/explore_digits.py/wasm) дождись загрузки Python. Замени `return None` и нажми `Ctrl+Enter` в ячейке с функцией. Проверка обновится сама. Подсказку и решение можно открыть по отдельности.
>
> Локально в `marimo edit` работает то же сочетание клавиш. Если ячейки остались серыми, нажми жёлтую кнопку запуска справа внизу.

</details>

<details>
<summary><strong>Где менять код и смотреть графики?</strong></summary>
<p></p>

> **[Посмотреть готовые графики](../../lab/digits.ipynb)** можно прямо на GitHub.
>
> **[Запустить в Colab](https://colab.research.google.com/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/digits.ipynb)**. Войди в аккаунт Google и выбери «Среда выполнения» >> «Выполнить все». Для сравнения выбери «Ближайший центр» в поле `model` и выполни эту и следующие ячейки ещё раз.

</details>

<details>
<summary><strong>Как запустить marimo локально?</strong></summary>
<p></p>

> Понадобятся Git и Python 3.11 или новее. Если проект уже скачан, начни с третьей команды из папки `ml-engineer-roadmap`.
>
> ```bash
> git clone https://github.com/vincere-mori/ml-engineer-roadmap.git
> cd ml-engineer-roadmap
> python -m pip install marimo numpy pandas scikit-learn matplotlib
> python -m marimo edit lab/explore_digits.py
> ```
>
> В [блокноте marimo](../../lab/explore_digits.py) выбери другую модель над матрицей ошибок. Графики пересчитаются сами. Режим `run` подходит для просмотра без правки кода.

</details>

<details>
<summary><strong>Почему не найден файл lab/churn.py?</strong></summary>
<p></p>

> Команды из глав рассчитаны на запуск из папки, где рядом лежат `README.md` и каталог `lab`. В Windows проверь содержимое командой `dir`, в macOS или Linux командой `ls`. Если ты уже внутри `lab`, выполни `python churn.py`.

</details>

## Как сохранить решения

<details>
<summary><strong>Как в Colab продолжить с того места, где остановился?</strong></summary>
<p></p>

> В [Colab](https://colab.research.google.com/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/digits.ipynb) войди в Google и выбери «Файл» >> «Сохранить копию на Диске». Пиши код в копии. В следующий раз открой её с Диска. Ссылка из главы ведёт к исходному заданию.
>
> После отключения среды код останется в файле, а переменные придётся создать заново. Выбери «Среда выполнения» >> «Выполнить все».

</details>

<details>
<summary><strong>Как сохранить в molab копию со своими решениями?</strong></summary>
<p></p>

> В режиме **WebAssembly** правки пропадут при перезагрузке. Если уже начал, не закрывай вкладку с кодом. Открой [исходный блокнот](https://molab.marimo.io/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/explore_digits.py/wasm) в новой вкладке.
>
> 1. Если есть аккаунт molab, нажми **Sign In**, затем **Fork** справа вверху.
> 2. Работай в своей копии. Если часть кода уже готова, перенеси функции из первой вкладки и запусти каждую через `Ctrl+Enter`.
> 3. Добавь в закладки адрес копии. Ссылка из роудмапа снова откроет исходный блокнот.
>
> Без аккаунта можно сохранить решения на компьютере. Открой `lab/explore_digits.py` по инструкции [локального запуска](#запуск-кода). Перенеси код в соответствующие ячейки и нажми `Ctrl+S`.

</details>

## Задания с тестами

[Задания 4-6 в Colab](https://colab.research.google.com/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/digits.ipynb#scrollTo=snapshot-task) / [molab](https://molab.marimo.io/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/explore_digits.py/wasm)

В Colab выбери «Выполнить все». В конце блокнота найдёшь `snapshot`, `shortlist`, `backtest`. Для `backtest` сначала реши задания 4 и 5.

<details>
<summary><strong>Как запустить те же задания локально?</strong></summary>
<p></p>

> Для первого запуска выполни две команды. Понадобятся Git и Python 3.11 или новее.
>
> ```bash
> git clone https://github.com/vincere-mori/ml-engineer-roadmap.git
> cd ml-engineer-roadmap
> ```
>
> В [lab/practice.py](../../lab/practice.py) замени `raise NotImplementedError` в функции из [первого задания](03_data.md#заказ-пришёл-второй-раз). Сохрани файл и запусти проверку.
>
> ```bash
> python lab/check_practice.py Snapshot
> ```
>
> Запускай тесты из папки `ml-engineer-roadmap`. Для остальных заданий замени `Snapshot` на `Shortlist` или `Backtest`. Без имени запустятся все три группы.

</details>

<details>
<summary><strong>Тесты прошли, хотя я ничего не написал. Почему?</strong></summary>
<p></p>

> Команда `python -m unittest discover -s lab` проверяет готовые примеры. Для своего кода запускай `python lab/check_practice.py Snapshot`. Если видишь `NotImplementedError`, проверь имя функции в последней строке ошибки. Если видишь `AssertionError`, открой [тест](../../lab/check_practice.py) с таким же именем и сравни ожидаемый результат с тем, что вернула функция.

</details>

<details>
<summary><strong>Как понять, что пора идти дальше?</strong></summary>
<p></p>

> Измени одно условие и предскажи результат до запуска. Например, что случится со списком, если первому клиенту нельзя звонить? Добавь свой тест и сохрани его в [журнале](../../PROGRESS.md). Если пришлось открыть решение, попробуй завтра написать функцию заново.

</details>

## Разбор результатов

<details>
<summary><strong>Почему не совпала точность SVM?</strong></summary>
<p></p>

> Сверь разбиение с [блокнотом](../../lab/digits.ipynb). В обучении 1437 рисунков, в тесте 360. Параметры разбиения заданы в разделе «Одинаковый тест». Важны и `random_state=127`, и `stratify=y`.
>
> У SVM проверь `C=5`. Если всё совпало, сравни индексы ошибок. Одинаковое число промахов ещё не означает, что модели ошибаются на одних рисунках.

</details>

<details>
<summary><strong>Как описать проигрыш модели в резюме?</strong></summary>
<p></p>

> Для [учебного примера с оттоком](04_classical_ml.md#когда-важны-первые-сто-мест) подойдёт такая формулировка.
>
> «Сравнил два способа отбора клиентов на искусственных данных. В тестовом списке из 100 человек правило по давности покупки выявило 70 ушедших клиентов, модель выявила 67».
>
> Если сам повторил этот расчёт, приложи [таблицу с обеими датами](../../PROGRESS.md#пример-записи). На собеседовании объясни, почему решил оставить правило.

</details>

---

[Вернуться к списку глав](../../README.md#разделы)
