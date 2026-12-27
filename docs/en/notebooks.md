# Inspecting model errors

[Roadmap](../../README.en.md) / [Lab](../../lab/README.en.md) / [Books](11_resources.md#free-books) / [Русский](../ru/notebooks.md)

The SVM misses five of 360 digits. Nearest centroid misses forty. Find the nine that the simpler model got right and the SVM read as five. Start with the last table.

## Choose a runtime

[Open in Google Colab](https://colab.research.google.com/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/digits.ipynb) / [marimo source](../../lab/explore_digits.py) / [Jupyter file](../../lab/digits.ipynb)

The exercises are in Russian. For the browser version, save a copy in Drive, keep the CPU runtime and select Runtime >> Run all. The dataset ships with scikit-learn. Select a model above the plots and rerun the cells below it.

For local use, create a Python 3.11+ environment and run these commands from the repository root.

```bash
python -m pip install marimo numpy pandas scikit-learn matplotlib
marimo edit lab/explore_digits.py
```

[marimo](https://docs.marimo.io/guides/reactivity/) keeps notebooks in a Python file. Change the selected model and dependent cells rerun automatically. Use `marimo run lab/explore_digits.py` to show only the interface. Inspect the code changes in Git.

Before sharing, restart the runtime and run every cell in order. Files in `/content` disappear when the VM is deleted. Save results to Drive or download them. Free GPU availability and [Colab limits](https://research.google.com/colaboratory/faq.html) vary.

## After the first run

1. Look at index 40. It is a position in the shuffled test set. The same index in the original array points to another sample. Keep the original ID next to each prediction in your own projects.
2. Count fixes and regressions separately. The net improvement is 35. The SVM actually fixed 36 mistakes and introduced one. Accuracy alone hides that detail.
3. Split validation out of training before tuning `C`. Fit preprocessing within each fold. If you change the model based on these test errors, collect a fresh final evaluation set.
4. Check who can appear in both splits. To measure performance on new writers, group by writer if IDs are available. For future purchases, split events by time.

## Moving into a project

Keep examples and plots in the notebook. Run training and metrics regularly in a [script](../../lab/digits.py). Record the dataset version, split, parameters and command. Repeat the result in a clean environment.

Before an hour-long training run, try a small batch. Check input shapes, labels and loss. Save the weights, load them into a fresh model and compare predictions in evaluation mode on that batch. This also tests recovery after an interruption.
