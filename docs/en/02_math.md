# 📐 2. Math for ML

[Chapter 2 of 11](../../README.en.md#sections) / [FAQ](notebooks.md) / [Русский](../ru/02_math.md)

> **Exercise**  |  [Measure the effect of an offer](#practice-measuring-retention)

> Start with vectors, derivatives and probability. Revisit constrained optimization after linear models.

---

## Linear Algebra

[View the ten average digit images](../../lab/digits.ipynb) and compare pixel distances. The notebook includes the plots.

- [ ] Vectors, matrices, operations
- [ ] Dot product / cross product, norms
- [ ] Rank, determinant, inverse matrix
- [ ] Systems of linear equations, Gaussian elimination
- [ ] Eigenvalues and eigenvectors, SVD, PCA
- [ ] Positive definite matrices

📚 **Resources:**
- [Khan Academy - Linear Algebra](https://www.khanacademy.org/math/linear-algebra)
- [3Blue1Brown - Essence of Linear Algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab) (Russian subtitles)
- [Yandex School of Data Analysis - ML Handbook](https://education.yandex.ru/handbook/ml)
- Kostrikin, "Introduction to Algebra"

---

## Calculus

- [ ] Derivatives, partial derivatives, gradient
- [ ] Chain rule (the basis of backprop!)
- [ ] Jacobian, Hessian
- [ ] Taylor series
- [ ] Multidimensional optimization, Lagrangian
- [ ] Convexity, convex functions

📚 **Resources:**
- [Math for data analysis, RU](https://education.yandex.ru/handbook/math)
- 3Blue1Brown - Essence of Calculus

---

## Probability and Statistics

- [ ] Probability spaces, conditional probability, Bayes
- [ ] Random variables, distributions (normal, Bernoulli, Poisson, exponential)
- [ ] Expected value, variance, covariance, correlation
- [ ] CLT, law of large numbers
- [ ] Point and interval estimates, MLE, MAP
- [ ] Hypothesis testing: t-test, χ², Mann-Whitney
- [ ] A/B tests: design, power, MDE, bootstrap
- [ ] Causal inference (introduction)

📚 **Resources:**
- [Karpov course - A/B tests](https://karpov.courses/simulator-ab)
- [Yandex School of Data Analysis - Probability and Statistics](https://education.yandex.ru/handbook/ml)
- Wasserman, "All of Statistics"
- [Stepik - Fundamentals of Statistics (Anatoly Karpov)](https://stepik.org/course/76)

---

## Optimization

- [ ] Gradient descent (SGD, Momentum, Adam, AdamW)
- [ ] Stochastic GD vs batch GD
- [ ] Learning rate schedules
- [ ] L1/L2 regularization
- [ ] Newton method, quasi-Newton methods
- [ ] Constrained optimization

---

## Practice. Measuring retention

Randomly assign high-risk customers to two groups by `user_id`. Offer a discount to the first group and leave the second unchanged. Set a 30-day observation window in advance.

If 310 out of 1,000 customers return in the first group and 280 out of 1,000 return in the second, the difference is 3 percentage points. Calculate a confidence interval for the difference in proportions. Explain why this alone cannot establish profitability.

---

## What you should be able to do by the end

- Explain **in simple words** what SVD is and why it is used in ML
- **Derive** linear regression through least squares by yourself
- Explain how **backpropagation** works through the chain rule
- Design an **A/B test** for a given product case

---

> [!TIP]
> **[Go to chapter 3. Data Engineering for ML](03_data.md)**

[Back](01_foundations.md) / [All chapters](../../README.en.md#sections)
