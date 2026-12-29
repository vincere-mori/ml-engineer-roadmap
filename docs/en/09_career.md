# 9. Your first ML job

[Contents](../../README.en.md#sections) / [FAQ](notebooks.md) / [Русский](../ru/09_career.md)

> **Exercise** / [Describe a project in two sentences](#writing-a-resume-entry)

Open five listings you'd actually apply for. Highlight the tasks that turn up more than once. For each one, find something you could show an interviewer. A link to a query that catches late purchases says more than a list of database products.

| The role mentions | Evidence you could bring |
| --- | --- |
| Time-dependent features | [A query and a leakage test](03_data.md#try-the-filter-in-sql) |
| Model selection | [Two scores on a held-out period](04_classical_ml.md#who-gets-a-call) |
| Reproducibility | [A clean run](07_mlops.md#a-clean-run) with the input snapshot |
| RAG | [A reply that got the right document but the wrong answer](06_modern_ai.md#check-the-evidence) |

## Writing a resume entry

Pick an experiment you ran yourself. In the first sentence, name the decision. In the second, say what you compared and how it turned out. Label simulated data as such.

<details>
<summary><strong>Check your two sentences</strong></summary>
<p></p>

Show the two sentences to someone who hasn’t seen the project. Can they identify the data, the measurement and your decision? If you wrote “retained customers,” where did you measure the effect of the calls?

</details>

<details>
<summary><strong>Example for the churn lab</strong></summary>
<p></p>

I compared two ways to prioritize 100 customers for a call using simulated order histories. On the test date, a rule based on time since purchase identified 70 customers who made no further purchases in 30 days, compared with 67 for the model.

You can explain why you kept the rule. You'd need a separate experiment to claim the calls prevented churn.

</details>

If you need a project, try [forecasting bike rentals](10_projects.md#forecast-the-next-day). Be ready to explain which facts you could have known the evening before the forecast.

## Preparing for an interview

Pick a topic in the [question bank](../../interview/questions.md). Answer aloud before opening the notes. For a design round, ask a friend to change a constraint halfway through a [case](../../interview/interview.md#ml-system-design-cases). For coding practice, choose a [task](../../interview/interview.md#ml-coding-tasks) and write a small example with the expected output first.

## Looking for work in Russia

[Habr Career](https://career.habr.com/vacancies), [hh.ru](https://hh.ru), [getmatch](https://getmatch.ru) and [ODS](https://ods.ai) are starting points. For internships, check dates, hours and eligibility on the program page, such as [Yandex internships](https://yandex.ru/yaintern/internship). Compare base pay, bonus rules, taxes and on-call duties over the same period.

## Salaries

<details>
<summary><strong>Historical salary ranges in Russia</strong></summary>
<p></p>

These ranges are historical figures for 2025-2026, in thousands of RUB.

| Location | Junior | Middle |
| --- | ---: | ---: |
| Moscow | 104-181 | 200-300 |
| St Petersburg | 90-147 | 180-250 |
| Regions | 70-122 | 128-200 |
| Remote | 61-150 | 150-260 |

| Location | Senior | Lead / Architect |
| --- | ---: | ---: |
| Moscow | 290-400 | 375-550 |
| St Petersburg | 300-420 | 380-442 |
| Regions | 296-346 | 365-528 |
| Remote | 275-400 | 320-460 |

From the [Habr Education ML engineer profile](https://edu.habr.com/professions/ml-inzhener). The source table does not specify whether the figures are before or after tax and has no separate intern row.

To compare an offer, check listings for your role, city and work arrangement on [Habr Career](https://career.habr.com/vacancies), [getmatch](https://getmatch.ru) and [hh.ru](https://hh.ru).

</details>

<details>
<summary><strong>Code review</strong> / How many customers did you retain?</summary>
<p></p>

Use the [experiment](review.md) to explain what 72 out of 100 measures, who wasn't contacted and what you still don't know.

If your résumé says “retained 72 customers”, rewrite it. We know who stopped buying in the simulation. We haven't measured the effect of a call. Design a follow-up that would let you make a retention claim.

</details>

---

**[Interview questions](../../interview/questions.md)**

[Back](08_system_design.md) / [All chapters](../../README.en.md#sections) / [Another project](10_projects.md)
