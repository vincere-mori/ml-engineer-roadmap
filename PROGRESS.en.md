# Experiment log

[Chapters](README.en.md#sections) / [Русский](PROGRESS.md)

Keep a copy in your project. Write enough to remember why you kept a change or decided against it.

## Example

The store can call 100 customers. I wanted to know if adding purchase count to time since last order would improve the shortlist. I used the [simulated store data](lab/README.en.md#2-churn-prediction) and counted customers who made no purchase in the following 30 days.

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

- [ ] Run the documented command in a [clean environment](docs/en/07_mlops.md#a-clean-run).
- [ ] Check that the input snapshot and split can be recovered.
- [ ] Include a failure case and your reason for choosing the final method.

After a [practice interview](interview/interview.md), record one question you'd answer differently next time.

[Back to the portfolio project](docs/en/10_projects.md)

## Before release

[Review the changed call lists](docs/en/review.md)

| Question | Your decision |
| --- | --- |
| Which data guided the change? What did you hold back? | |
| Who got a worse result? Give one example | |
| How can a teammate reproduce it from a clean checkout? | |
| What would stop the rollout? How would you revert? | |
