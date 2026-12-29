# 8. ML system design

[Contents](../../README.en.md#sections) / [FAQ](notebooks.md) / [Русский](../ru/08_system_design.md)

> **Exercise** / [Decide whether to send the morning list](#the-morning-batch)

“Build a churn model” leaves out the most useful design question. Who will act on the prediction, and when? A call center needs a list at the beginning of each shift. A customer looking at a checkout page might leave before a slow prediction arrives.

For the call center, a scheduled job is a reasonable starting point. Draw the data flow before choosing any infrastructure.

```text
orders >> input checks >> customer features >> scores >> call list
```

## The morning batch

The list goes out at 9 a.m. It's 8:40. Usually 4% of customers have no recorded purchases in the last week. Today it's 70%. The job finished successfully.

Would you send the list? Write down the first two numbers you'd check and how you'd prevent a second call to the same customer after a rerun.

<details>
<summary><strong>Hint</strong></summary>
<p></p>

Suppose customers really did stop buying. How would the order database look different from a day when only the export failed?

</details>

<details>
<summary><strong>One way to handle the incident</strong></summary>
<p></p>

Pause delivery and tell the shift lead. Save the prediction date, model version and input counts. Compare the newest order timestamp and the row count per day in the source and the feature table.

If the source looks right, check the load schedule, time zone and recent SQL changes. If the source itself is empty, investigate ingestion before touching the model.

After recovery, recompute for the original date. Remove duplicates, exclude anyone already contacted and replace the old list. Check the ID of the published batch before resuming calls.

</details>

## Sketch the system on one page

Mark where data can arrive late, where you decide to stop the job and who gets notified. Add a deadline for each step, then trace a single order through the diagram. How would you explain a customer's rank a month later?

For an interview, start with the action and constraints, define the target and a simple baseline, then explain validation, deployment and monitoring. Finish by changing one assumption.

<details>
<summary><strong>What changes if the team needs a live score?</strong></summary>
<p></p>

The call list can wait for a batch. A live request needs a latency budget, an available set of features and a fallback for timeouts. Identify which values can be computed in advance. Then think through what the customer sees when a real-time feature is missing.

</details>

Try one of the [eight design cases](../../interview/interview.md#ml-system-design-cases). For worked examples, see [Production ML Systems](https://developers.google.com/machine-learning/crash-course/production-ml-systems) and [Eugene Yan's applied ML collection](https://github.com/eugeneyan/applied-ml).

<details>
<summary><strong>Code review</strong> / Will the list be ready for the morning shift?</summary>
<p></p>

A file with six million rows arrives at 08:48. The job handles 10,000 rows per second. Delivery takes a minute. How much slack do you have before 09:00?

The job crashes at 08:56. The last checkpoint covers 4,200,000 rows. Recovery takes 20 seconds. Can you still deliver on time? Find the minimum number of checkpointed rows and name the versions you need to verify.

<details>
<summary><strong>Check the numbers</strong></summary>
<p></p>

A clean run finishes at 08:59. After the crash, recovery and delivery leave `240 - 20 - 60 = 160` seconds for processing. That covers 1.6 million rows. The checkpoint needs at least 4.4 million. With the one you have, delivery is 20 seconds late.

Verify the input snapshot, row order, scoring code and model. If they changed, the old offset may no longer be safe. Offer the shift lead a fallback.

</details>

</details>

---

**[Chapter 9. Your first ML job](09_career.md)**

[Back](07_mlops.md) / [All chapters](../../README.en.md#sections)
