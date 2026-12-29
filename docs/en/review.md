# Who gets a call tomorrow?

[Chapters](../../README.en.md#sections) / [Русский](../ru/review.md) / [Code](../../lab/review.py)

A call center gets a list of 100 customers each morning. On Friday someone reruns the job. Half the names change, even though no new orders have arrived. Where would you look first?

Use the simulated orders from [chapter 3](03_data.md). Count a hit when someone on the list makes no purchase in the next 30 days.

## Reproduce the run

From the repository root, with Python 3.11 or later and no extra packages, run the following.

```bash
python lab/churn.py
python -m unittest discover -s lab
```

The last two methods assign the same risk scores. On day 180, the new list kept 46 names. Of the 54 added customers, 40 churned. Of the 54 removed, 35 churned. How many hits should the new list have? Why did any names change?

| Selection rule for 100 calls | Day 130 | Day 180 |
| --- | ---: | ---: |
| Longest time since last purchase | 64 | 70 |
| Risk, then customer ID | 62 | 67 |
| Risk, then time since purchase, then ID | 71 | ? |

<details>
<summary><strong>Hint</strong></summary>
<p></p>

Start with the 67 hits in the second row. How many of those people left the list? Compare the sort keys in [ranking](../../lab/review.py).

</details>

<details>
<summary><strong>Check the hit count and the list</strong></summary>
<p></p>

On day 180, 265 customers tie for the highest score. Sorting that group by ID rewards smaller account numbers.

![The list kept 46 customers and added 54.](../../assets/review.en.svg)

The two model lists have 46 names in common. Of the 54 people added, 40 churned. Of the 54 removed, 35 churned. That gives us `67 + 40 - 35 = 72`.

Of those 265 customers, 173 churned. The worst possible list contains all 92 returning customers and just 8 who left. The best contains 100 who left. These are extremes over permutations of a tie, not a confidence interval. We only use future outcomes to audit the ranking.

</details>

## One operator calls in sick

Monday’s team can make only 50 calls. On day 130 the recency rule got 36 hits. The model got 30 with the ID tie-break and 35 with the recency tie-break. Which list would you send? Commit to your choice before checking day 180.

<details>
<summary><strong>Check your reasoning</strong></summary>
<p></p>

Run this from the repository root and find `day=180 k=50`.

```bash
python lab/review.py
```

On day 130, recency beats the new tie-break 36 to 35. On day 180 it loses 36 to 37. Record the rule you chose before seeing day 180. Switching to the winner on each date gives you a result you could never have achieved live.

We've already inspected day 180 here. Set aside another period before trying a new idea.

</details>

## Would you ship it?

[repeat_stores](../../lab/review.py) skips the first store and generates 20 more, each with 2,000 customers. Fit a separate model on day 90 for each store, fix capacity at 100 and compare with recency on day 180.

| New tie-break versus recency | Result |
| --- | ---: |
| Wins / ties / losses | 12 / 4 / 4 |
| Mean difference per 100 calls | +0.65 |
| Worst and best differences | -9 and +6 |

I'd keep recency for the live list and log the candidate alongside it. The average gain is small and four stores lose ground. All 20 stores come from the same simulator. We still need evidence from real customers.

**Bring this to a code review**

1. Shuffle the input rows and test that the same people make the list. Remove the final sort key and find the smallest example that breaks the test.
2. Record the cutoff, data version, call limit and list differences for both runs. If today's orders arrive late, who gets notified? How do you rerun the job without sending a second list?
3. Design a separate test of whether calls help. Randomly split eligible customers into two groups, contact one and compare 30-day return rates. A ranking metric alone can't tell you the effect of a call.

[Work through deployment](07_mlops.md) / [Record your decision](../../PROGRESS.en.md) / [Try bike rentals](10_projects.md)
