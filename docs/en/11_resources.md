# 11. Free courses and books

[Chapter 11 of 11](../../README.en.md#sections) / [FAQ](notebooks.md) / [Русский](../ru/11_resources.md)

> **Books**  |  [Choose a book for your project](#free-books)

## Where to start

Pick one resource for the current topic and check your understanding with the exercise. The reading and course materials below are freely accessible. Both [repository labs](../../lab/README.en.md) run on a CPU.

| Topic | Resource | Exercise |
| --- | --- | --- |
| Python | [Python tutorial](https://docs.python.org/3/tutorial/) | Deduplicate events by ID |
| Algorithms | [Python heaps](https://docs.python.org/3/library/heapq.html) | Compare a sort and a heap for top-k |
| Math | [Dive into Deep Learning](https://d2l.ai/) | Explain the gradient of a loss |
| SQL | [Window functions](https://www.postgresql.org/docs/current/tutorial-window.html) | Find the previous purchase per customer |
| Classical ML | [scikit-learn](https://scikit-learn.org/stable/getting_started.html) and [ISLP](https://www.statlearning.com/) | Reproduce [98.61% on digits](../../lab/digits.py) |
| Neural networks | [PyTorch Basics](https://docs.pytorch.org/tutorials/beginner/basics/intro.html) | Write a training loop and save weights |
| Language models | [Hugging Face](https://huggingface.co/learn/llm-course/chapter1/1) | Compare tokenization across languages |
| ML engineering | [ML Zoomcamp](https://github.com/DataTalksClub/machine-learning-zoomcamp) | Serve one model |
| Operations | [MLOps Zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp) | Reproduce a run and add monitoring |
| Architecture | [Production ML Systems](https://developers.google.com/machine-learning/crash-course/production-ml-systems) | Map data dependencies |

For more deep learning practice, try [fast.ai](https://course.fast.ai/). Some course exercises may require extra hardware.

## Free books

For the digits lab, start with ISL chapter 5. If you are working with a database export, start with chapter 7 of Python for Data Analysis. These editions are free to read on author or publisher sites.

| Task | Book | Try this |
| --- | --- | --- |
| Linear algebra | [Математика для анализа данных](https://education.yandex.ru/handbook/math), RU | Use section 4 on linear algebra. Flatten two digits and compute the distance between their vectors. |
| Preparing data | [Python for Data Analysis](https://wesmckinney.com/book/data-cleaning), EN | Read chapter 7 on missing and duplicate data. Decide which of two purchases to keep if they share an ID but differ in amount. |
| First model | [Машинное обучение, ШАД](https://education.yandex.ru/handbook/ml), RU | Start with classification. Explain why a nearest centroid is a useful baseline for digits. |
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

---

<details>
<summary>More options. Schools, books, communities and paid courses</summary>

## 🥇 Main Sources

| Resource | About | Cost |
|---|---|:---:|
| 🔗 [Yandex School of Data Analysis ML Handbook](https://education.yandex.ru/handbook/ml) | Yandex textbook from ML to DL | 🆓 |
| 🔗 [Deep Learning School MIPT](https://dls.samcs.ru/) | Full DL course in Russian | 🆓 |
| 🔗 [mlcourse.ai (ODS)](https://mlcourse.ai/) | Classical ML | 🆓 |
| 🔗 [ODS.ai](https://ods.ai) | ML community in Russia | 🆓 |
| 🔗 [karpov.courses](https://karpov.courses/) | Paid courses: ML, MLOps, DE, A/B | 💰 |
| 🔗 [Stepik](https://stepik.org/) | Many free courses | 🆓/💰 |

---

## 🎓 Russian Schools / Master's Programs

- **Yandex School of Data Analysis** - main DS/ML school in Russia, free, offline/online
- **AI Talent Hub ITMO** - AI programs
- **AIRI** - AI Research Institute, Moscow, Skoltech
- **MIPT - DLS / FPMI**
- **HSE - Faculty of Computer Science**, Master's program in Machine Learning and High-load Systems
- **Skoltech** - CDISE
- **School 21** by Sber, free, peer-to-peer format

---

## 📺 YouTube Channels (RU)

- **Deep Learning School** - MIPT lectures
- **Computer Science Center**
- **karpov.courses**
- **Khiryanov** - Python and algorithms

## 📺 YouTube (EN)

- **3Blue1Brown** - math
- **StatQuest** - statistics
- **Andrej Karpathy** - DL/LLM from scratch
- **Yannic Kilcher** - paper reviews
- **Two Minute Papers**

---

## Further reading and code

Read [Deep Learning](https://www.deeplearningbook.org/) and [Probabilistic Machine Learning](https://probml.github.io/pml-book/) online. [Build a Large Language Model (From Scratch)](https://github.com/rasbt/LLMs-from-scratch) provides free companion code.

Look for *Hands-On Machine Learning* by Aurélien Géron, *Designing Machine Learning Systems* and *AI Engineering* by Chip Huyen or *Fluent Python* by Luciano Ramalho at your library.

---

## 📰 Where to Follow the Industry

- **Habr** - tags [machine_learning, ml, llm]
- **Telegram channels**:
  - [Сиолошная](https://t.me/seeallochnaya), Igor Kotenkov
  - [Метаверсище и ИИще](https://t.me/cgevent)
  - [AI для всех](https://t.me/nn_for_science)
  - [Speech Info](https://t.me/speechinfo)
  - [Инжиниринг Данных](https://t.me/rockyourdata)
  - [DLStories](https://t.me/dl_stories)
  - [эйай ньюз](https://t.me/ai_newz)
- **Podcasts**:
  - [Data Coffee](https://datacoffee.link)
  - Запуск завтра, by Samat Galimov
- **Conferences**:
  - **AI Journey** by Sber, November
  - **Data Fest** by ODS, summer
  - **Yandex Scale**
  - **Practical ML Conf**
  - **OpenTalks.AI**

---

## 🛠️ Cheat Sheets and Repositories

- 🔗 [Awesome MLOps](https://github.com/visenger/awesome-mlops)
- 🔗 [Eugene Yan applied-ml](https://github.com/eugeneyan/applied-ml)
- 🔗 [Yandex School of Data Analysis](https://github.com/yandexdataschool)
- 🔗 [Hugging Face cookbook](https://huggingface.co/learn)

</details>

---

> [!TIP]
> **[Start interview practice](../../interview/interview.md)**

[Back](10_projects.md) / [All chapters](../../README.en.md#sections)
