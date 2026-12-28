# FAQ

[Chapters](../../README.en.md) / [Русский](../ru/notebooks.md)

**[View the notebook with outputs](../../lab/digits.ipynb)** or [open in Colab](https://colab.research.google.com/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/digits.ipynb). The notebook text is in Russian.

<details>
<summary>Where does the notebook fit?</summary>

Follow the numbered chapters. The exercise on image distances uses the saved results. You can read the tables on GitHub without installing anything.

</details>

<details>
<summary>How do I run this in Colab?</summary>

In [Google Colab](https://colab.research.google.com/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/digits.ipynb), choose Runtime, then Run all. A CPU is enough. Copy the notebook to your own Drive to save edits.

</details>

<details>
<summary>Why does GitHub show Python code? How do I run marimo?</summary>

GitHub shows the [marimo source](../../lab/explore_digits.py) as plain Python. For the interactive notebook use Git and Python 3.11+. If you already cloned the repository, run just the last two commands from its root.

```bash
git clone https://github.com/vincere-mori/ml-engineer-roadmap.git
cd ml-engineer-roadmap
python -m pip install marimo numpy pandas scikit-learn matplotlib
marimo run lab/explore_digits.py
```

Use `marimo edit` to modify cells. If the command is missing, run `python -m marimo run lab/explore_digits.py` in the environment where you installed the packages. Keep the entire lab directory together.

</details>

**[Return to chapter 2](02_math.md)**
