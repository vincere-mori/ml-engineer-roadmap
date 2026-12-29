# 2. The math behind a prediction

Chapter 2 of 11 / [Contents](../../README.en.md#sections) / [FAQ](notebooks.md) / [Русский](../ru/02_math.md)

> **Exercise**
>
> [Pick the closer digit](#which-digit-is-closer)

A grayscale image is a list of numbers. For an 8 by 8 image, you have 64 brightness values. That list is a vector. If you can average a column and measure the distance between two points, you know enough to try the first classifier.

## Which digit is closer?

Open [the notebook with the plots already drawn](../../lab/digits.en.ipynb). Find **Two ways to recognize a digit**. Each picture is the average of the training images for one digit. Look at the eight. Which strokes did most writers put in the same place? Where is the outline blurry?

The classifier measures the distance from a new image to each of the ten averages and picks the closest. Try it with two pixels first. The reference images are `(1, 2)` and `(5, 6)`. A new image has values `(2, 4)`. Which one wins?

<details>
<summary><strong>Work through the distances</strong></summary>
<p></p>

The squared distances are `(2 - 1)**2 + (4 - 2)**2 = 5` and `(2 - 5)**2 + (4 - 6)**2 = 13`. The first reference is closer. With a full image, you'd add 64 terms. Taking the square root won't change the winner.

If two features use different units, try converting just one from meters to centimeters. Its contribution to squared distance grows by a factor of 10,000. That's a good reason to check scale before using distance to find neighbors.

</details>

For the next chapter, that's enough math. The next two examples explain what happens when you change a model's weights and how to tell whether a discount worked.

## One step of gradient descent

Predict `w * x` and measure the squared error `(w * x - y) ** 2`. Set `x = 2`, `y = 6` and `w = 1`. The error is 16. The derivative with respect to the weight is `2 * x * (w * x - y)`, which gives -16.

Subtract the derivative times a step size of 0.1. The new weight is 2.6 and the error falls to 0.64. Start over with a step size of 1. You land at 17 and the error jumps to 784. A smaller step matters even when the direction is right.

## Did the discount work?

The store randomly assigns 1,000 customers to get a discount and 1,000 to keep the usual price. Over 30 days, 310 customers return in the first group and 280 in the second. The difference is three percentage points. Here's an approximate 95% confidence interval for that difference.

```python
from math import sqrt

p, q = 310 / 1000, 280 / 1000
se = sqrt(p * (1 - p) / 1000 + q * (1 - q) / 1000)
print(p - q - 1.96 * se, p - q + 1.96 * se)
```

The interval runs from about -1 to +7 percentage points. Zero is still plausible. To judge whether the discount paid for itself, compare profit per assigned customer, including everyone who bought nothing.

<details>
<summary><strong>Math to revisit as you go</strong></summary>
<p></p>

Use [3Blue1Brown](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab) for a visual explanation of matrices and [Khan Academy](https://www.khanacademy.org/math/linear-algebra) for practice. Look up partial derivatives and the chain rule when you reach [neural networks](05_deep_learning.md). For probability, try the examples in the [free books](11_resources.md#free-books).

</details>

<details>
<summary><strong>Code review. Can you treat the two percentages as independent?</strong></summary>
<p></p>

In the [call list review](review.md), 46 people appear on both model lists. Their outcomes cancel. Only the customers who moved can change the difference.

Assign +1 to a churner added to the list, -1 to a churner removed and 0 to everyone else. The sum should be 5. Repeat the comparison across stores to see how much it varies. What dependence would you lose by shuffling individual purchases instead of keeping customers together?

</details>

---

> [!TIP]
> **[Go to chapter 3. What the store knew on Monday](03_data.md)**

[Back](01_foundations.md) / [All chapters](../../README.en.md#sections)
