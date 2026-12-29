# Experiment log

[Chapters](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/README.en.md#sections) / [Русский](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/PROGRESS.md)

Copy this file into your project. Check off what you can do without hints. For each experiment, write down what you decided and why.

<details>
<summary><strong>What I can do</strong></summary>
<p></p>

- [ ] [01. Python and tests](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/en/01_foundations.md). Tell a duplicate order from a correction.
- [ ] [02. Math for ML](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/en/02_math.md). Find the nearest digit template and explain why it won.
- [ ] [03. Training data](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/en/03_data.md). Match SQL and pandas on a late order.
- [ ] [04. Model selection](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/en/04_classical_ml.md). Choose a call list and explain the metric.

After chapter 4, pick one branch. You can go straight to the bike rental project in chapter 10. All three paths lead to chapter 7.

- [ ] [05. Neural nets](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/en/05_deep_learning.md). Check whether a network can memorize a single batch.
- [ ] [06. NLP and RAG](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/en/06_modern_ai.md). Tell a retrieval miss from a bad answer.
- [ ] [10. Bike rentals](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/en/10_projects.md). Compare two rental forecasts and explain the worst miss.

- [ ] [07. MLOps](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/en/07_mlops.md). Repeat a run and compare the names on both lists.
- [ ] [08. System design](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/en/08_system_design.md). Decide whether to send the list to the call center.
- [ ] [09. Interviews](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/en/09_career.md). Describe your work and the result in two lines.

</details>

## Coding exercises

- [ ] [The same order arrived twice](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/en/03_data.md#the-same-order-arrived-twice)
- [ ] [A call list with opt-outs](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/en/04_classical_ml.md#a-call-list-with-opt-outs)
- [ ] [Retraining before each shift](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/en/07_mlops.md#retraining-before-each-shift)

For each exercise, keep one test that caught a bug in your first attempt.

## Example

The store can call 100 customers. I wanted to know if adding purchase count to time since last order would improve the shortlist. I used the [simulated store data](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/lab/README.en.md#2-churn-prediction) and counted customers who made no purchase in the following 30 days.

| Date | Recency rule | Model using groups |
| --- | ---: | ---: |
| Day 130, validation | 64/100 | 62/100 |
| Day 180, test | 70/100 | 67/100 |

I'd keep the rule for now. The model ties customers who last ordered 15 and 80 days ago if their order counts are the same. Next I'd inspect ties around position 100. I'd reserve a new date for evaluating any change.

## My experiment

| Question | Notes |
| --- | --- |
| What decision am I trying to improve? | |
| Which data, cutoff and code revision did I use? | |
| What did I change compared with the baseline? | |
| How did the validation and final results differ? | |
| Which example got worse? | |
| What will I keep, and what will I test next? | |

## Before sharing

- [ ] Run the documented command in a [clean environment](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/en/07_mlops.md#a-clean-run).
- [ ] Check that the input snapshot and split can be recovered.
- [ ] Include a failure case and your reason for choosing the final method.
- [ ] Check what happens if a daily file is missing and how to restore the previous version.

After a [practice interview](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/interview/interview.md), record one question you'd answer differently next time.

[Back to the portfolio project](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/en/10_projects.md)

## Before release

[Review the changed call lists](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/en/review.md)

| Question | Your decision |
| --- | --- |
| Which data guided the change? What did you hold back? | |
| Who got a worse result? Give one example | |
| How can a teammate reproduce it from a clean checkout? | |
| What would stop the rollout? How would you revert? | |
