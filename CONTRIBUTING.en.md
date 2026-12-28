# Suggest a change

[Русский](CONTRIBUTING.md) / **English**

[Open an issue](https://github.com/vincere-mori/ml-engineer-roadmap/issues/new/choose) with the chapter, the part that caused trouble and your suggested fix. If an example failed, include the command, Python version and error message. Remove personal details first.

## Suggest a resource

Link to the author, publisher or course page. Tell readers which section to open and what they can try. If only the sample chapters or code are free, say so next to the link. Skip referral links and unauthorized copies of paid books.

## Change a lab

Keep the baseline, describe the split and give a command that reproduces the result. From the repository root, run the tests and the example you changed.

```bash
python -m unittest discover -s lab
python lab/churn.py
```

For the [digit experiment](lab/README.en.md#1-digit-recognition), check the [marimo source](lab/explore_digits_en.py) and [Colab notebook](lab/digits.en.ipynb) if you change the split. Compare the results with the Russian versions as well.

## Send a pull request

Create a branch in your fork. Explain what changes for the reader and how you checked it. Update both language versions for shared changes, or flag the passage that needs translation.

For [interview questions](interview/questions.md), include a level and keep the answer notes inside a collapsible section. [Design cases and coding tasks](interview/interview.md) have their own page.

Contributions use the repository's [CC BY-SA 4.0 license](LICENSE).
