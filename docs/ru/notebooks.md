# FAQ

[Все главы](../../README.md) / [English](../en/notebooks.md)

**[Посмотреть блокнот с результатами](../../lab/digits.ipynb)** или [запустить в Google Colab](https://colab.research.google.com/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/digits.ipynb).

<details>
<summary>В каком порядке проходить главы и практику?</summary>

Начни с [первой главы](01_foundations.md). В начале каждой главы есть ссылка на задание, в конце переход к следующей теме. Блокнот понадобится в разделе про рисунки. Список [примеров кода](../../lab/README.md) можно открывать по мере надобности.

</details>

<details>
<summary>Что посмотреть в блокноте?</summary>

Сравни средние рисунки цифр, затем посмотри, какие цифры путает SVM. В последней таблице индекс относится к тестовой выборке.

В Colab поменяй значение `model` и выполни ячейки ниже. В marimo выбери другую модель над матрицей ошибок.

</details>

<details>
<summary>Как запустить без установки Python?</summary>

Открой [Google Colab](https://colab.research.google.com/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/digits.ipynb). В меню «Среда выполнения» выбери «Выполнить все». Для этого примера хватит CPU. Если хочешь сохранить правки, сделай копию на Google Диске. [FAQ Colab](https://research.google.com/colaboratory/faq.html)

</details>

<details>
<summary>Почему на GitHub виден только код? Как открыть marimo?</summary>

GitHub показывает [файл marimo](../../lab/explore_digits.py) как обычный Python-код. Для чтения с выводом ячеек открой [версию .ipynb](../../lab/digits.ipynb). Если предпросмотр GitHub не загрузился, есть [Colab](https://colab.research.google.com/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/digits.ipynb).

Для локального запуска нужны Git и Python 3.11+. Если репозиторий уже есть, открой терминал в его корне и пропусти первые две команды.

```bash
git clone https://github.com/vincere-mori/ml-engineer-roadmap.git
cd ml-engineer-roadmap
python -m pip install marimo numpy pandas scikit-learn matplotlib
marimo run lab/explore_digits.py
```

Чтобы менять код, замени `marimo run` на `marimo edit`. [Как работает пересчёт ячеек](https://docs.marimo.io/guides/reactivity/)

</details>

<details>
<summary>Что делать, если команда marimo не найдена?</summary>

Установи библиотеки из предыдущего пункта в том же окружении, из которого запускаешь Python. Вместо `marimo run` можно вызвать `python -m marimo run lab/explore_digits.py` из корня проекта.

</details>

**[Вернуться к заданию главы 2](02_math.md#на-что-похож-рисунок)**
