# 11. Free courses and books

Chapter 11 of 11 / [Contents](../../README.en.md#sections) / [FAQ](notebooks.md) / [Русский](../ru/11_resources.md)

> **Reading**
>
> [Find a chapter to read next](#free-books)

If you'd like a course to follow alongside the exercises, try [Inria's scikit-learn course](https://inria.github.io/scikit-learn-mooc/). If you prefer to work through one problem at a time, find the subject below and try the exercise before reading further.

## Where to start

| Topic | Resource | Exercise |
| --- | --- | --- |
| Python | [Python tutorial](https://docs.python.org/3/tutorial/) | Deduplicate events by ID |
| Algorithms | [Python heaps](https://docs.python.org/3/library/heapq.html) | Compare a sort and a heap for top-k |
| Math | [Dive into Deep Learning](https://d2l.ai/) | Explain the gradient of a loss |
| SQL | [Window functions](https://www.postgresql.org/docs/current/tutorial-window.html) | Find the previous purchase per customer |
| Classical ML | [scikit-learn](https://scikit-learn.org/stable/getting_started.html) and [ISLP](https://www.statlearning.com/) | [Compare the errors on digits](../../lab/digits.en.ipynb) |
| Neural networks | [PyTorch Basics](https://docs.pytorch.org/tutorials/beginner/basics/intro.html) | Write a training loop and save weights |
| Language models | [Hugging Face](https://huggingface.co/learn/llm-course/chapter1/1) | Compare tokenization across languages |
| ML engineering | [ML Zoomcamp](https://github.com/DataTalksClub/machine-learning-zoomcamp) | Serve one model |
| Operations | [MLOps Zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp) | Reproduce a run and add monitoring |
| Architecture | [Production ML Systems](https://developers.google.com/machine-learning/crash-course/production-ml-systems) | Map data dependencies |

For more deep learning practice, try [fast.ai](https://course.fast.ai/). Some course exercises may require extra hardware.

## Free books

New to Python? Read [Think Python](https://allendowney.github.io/ThinkPython/) for free. Once you can write a function that loops over a list of dictionaries, try [the first exercise](01_foundations.md).

Pick a book for the problem in front of you. If duplicate purchases keep turning up in your data, start with chapter 7 of *Python for Data Analysis*. If you keep checking the test score while tuning, go to chapter 5 of *An Introduction to Statistical Learning*. The links below go to free reading material from the authors or publishers.

| Task | Book | Try this |
| --- | --- | --- |
| Linear algebra | [Mathematics for Data Analysis](https://education.yandex.ru/handbook/math), RU | Use section 4 on linear algebra. Flatten two digits and compute the distance between their vectors. |
| Preparing data | [Python for Data Analysis](https://wesmckinney.com/book/data-cleaning), EN | Read chapter 7 on missing and duplicate data. Decide which of two purchases to keep if they share an ID but differ in amount. |
| First model | [Yandex ML Handbook](https://education.yandex.ru/handbook/ml), RU | Start with classification. Explain why a nearest centroid is a useful baseline for digits. |
| Validation | [An Introduction to Statistical Learning](https://www.statlearning.com/), EN | Download ISL with Python. Use chapter 5 to examine variation across five training folds. Keep the test set aside. |
| Model math | [Mathematics for Machine Learning](https://mml-book.github.io/), EN | See chapter 12 on the SVM margin. Sketch a two-class boundary and mark the support vectors. |
| Overfitting | [Dive into Deep Learning](https://classic.d2l.ai/chapter_multilayer-perceptrons/underfit-overfit.html), EN | Use section 4.4 to compare training and validation curves. Which checkpoint would you keep? |
| Feature analysis | [Interpretable Machine Learning](https://christophm.github.io/interpretable-ml-book/feature-importance.html), EN | Shuffle recency on validation data and measure the drop. Repeat to check variation. |
| Monitoring | [Site Reliability Engineering](https://sre.google/sre-book/monitoring-distributed-systems/), EN | Add the age of the newest purchase to the four service signals. What happens if ingestion stops? |

## Project references

| Question | Resource |
| --- | --- |
| How do I avoid future data in features? | [Feast, point-in-time joins](https://docs.feast.dev/getting-started/concepts/point-in-time-joins) |
| How do I pick a classification cutoff? | [scikit-learn, decision threshold](https://scikit-learn.org/stable/modules/classification_threshold.html) |
| Why did training slow down? | [PyTorch Profiler](https://docs.pytorch.org/tutorials/recipes/recipes/profiler_recipe.html) |
| How do I restore a previous model? | [MLflow Model Registry](https://mlflow.org/docs/latest/ml/model-registry/) |

<details>
<summary><strong>More books and examples from working systems</strong></summary>
<p></p>

Read [Deep Learning](https://www.deeplearningbook.org/) and [Probabilistic Machine Learning](https://probml.github.io/pml-book/) online. [Build a Large Language Model (From Scratch)](https://github.com/rasbt/LLMs-from-scratch) provides free companion code.

Look for *Hands-On Machine Learning* by Aurélien Géron, *Designing Machine Learning Systems* and *AI Engineering* by Chip Huyen or *Fluent Python* by Luciano Ramalho at your library.

- [Awesome MLOps](https://github.com/visenger/awesome-mlops)
- [Eugene Yan applied-ml](https://github.com/eugeneyan/applied-ml)
- [Yandex School of Data Analysis](https://github.com/yandexdataschool)
- [Hugging Face cookbook](https://huggingface.co/learn)

</details>

<details>
<summary><strong>Russian-language courses and communities</strong></summary>
<p></p>

[HSE's ML course](https://github.com/esokolov/ml-course-hse) includes lecture notes, seminars and assignments. [Deep Learning School](https://dls.samcs.ru/) covers neural networks. For practice in Python and algorithms, see [Stepik](https://stepik.org/) and the [Yandex algorithms handbook](https://education.yandex.ru/handbook/algorithms).

[ODS](https://ods.ai) is a place to discuss projects. When you ask for help, share a small example, what you expected and what actually happened.

</details>

---

> [!TIP]
> **[Practise with the interview questions](../../interview/questions.md)**

[Back](10_projects.md) / [All chapters](../../README.en.md#sections)
