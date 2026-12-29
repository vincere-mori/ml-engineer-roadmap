# 5. Training a neural network

[Contents](../../README.en.md#sections) / [FAQ](notebooks.md) / [Русский](../ru/05_deep_learning.md)

> **Exercise** / [Fit a network to 32 images](#one-batch-in-pytorch)

For your first PyTorch run, try to make a small network memorize 32 examples. If it can't do that, you'd rather find out now than after a long training run.

A **batch** is a group of examples the model processes together. Each digit has 64 pixel values. The network gives each image ten scores, one for every possible digit. For a quick introduction to tensors, see [PyTorch Basics](https://docs.pytorch.org/tutorials/beginner/basics/quickstart_tutorial.html).

## One batch in PyTorch

1. Open the [digit notebook in Colab](https://colab.research.google.com/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/digits.en.ipynb). Run the imports and the cell under **Split the data once**. A CPU is enough.
2. Check that the sizes are `(1437, 360)`. The training examples and labels are now in `x_train` and `y_train`.
3. Insert a code cell just below the split, then run the setup below. If you're working locally, install [PyTorch](https://docs.pytorch.org/tutorials/beginner/basics/intro.html) in the notebook environment first.

```python
import torch
from torch import nn

torch.manual_seed(127)
x = torch.tensor(x_train[:32], dtype=torch.float32) / 16
y = torch.tensor(y_train[:32], dtype=torch.long)

model = nn.Sequential(nn.Linear(64, 64), nn.ReLU(), nn.Linear(64, 10))
optimizer = torch.optim.AdamW(model.parameters(), lr=0.01)
loss_fn = nn.CrossEntropyLoss()
```

Write a loop that trains on the same 32 images for 100 steps. Print the step and loss every 20 steps. If the loss gets close to zero, what can you say about performance on new handwriting?

<details>
<summary><strong>Hint</strong></summary>
<p></p>

The optimizer has two jobs. Clear the previous gradients, then update the weights once the new gradients are ready. Between those calls, make a prediction, compute the loss and run backpropagation.

</details>

<details>
<summary><strong>Check the training run</strong></summary>
<p></p>

The loss went from about 2.299 at step 0 to 0.0017 at step 80 in our run. The network saw the same 32 images every time. To see whether it recognizes new handwriting, we'll need images it hasn't seen. Your exact numbers may vary.

</details>

<details>
<summary><strong>See the training loop</strong></summary>
<p></p>

```python
for step in range(100):
    optimizer.zero_grad()
    logits = model(x)
    loss = loss_fn(logits, y)
    loss.backward()
    optimizer.step()
    if step % 20 == 0:
        print(step, loss.item())
```

</details>

<details>
<summary><strong>My loss stays flat. Where do I look?</strong></summary>
<p></p>

Print `logits.shape`. Expect 32 rows and ten columns. Check that the labels still line up with the images. Pass the raw scores to `CrossEntropyLoss`. It already handles the transformation you need.

After `loss.backward()`, inspect `model[0].weight.grad.norm()`. If the gradients are missing, check that the loss still depends on the model's output and that you haven't detached the tensor.

</details>

## Train on more images

Reserve validation images from the training set. A `Dataset` supplies examples and a `DataLoader` groups them into batches. Keep the weights with the best validation result. Use `model.eval()` to change how layers such as dropout behave and `torch.inference_mode()` to skip gradient tracking during evaluation.

Reload the weights into a fresh model. Do you get the same predictions for one batch? To resume training after an interruption, save the optimizer state and epoch too.

## When to use a GPU

Time one batch. If most of the time goes into opening files, a faster GPU will still be waiting for data. The [PyTorch profiler](https://docs.pytorch.org/tutorials/recipes/recipes/profiler_recipe.html) helps separate loading, transfers and computation. In Colab, save checkpoints outside the temporary runtime.

Try [fast.ai](https://course.fast.ai/Lessons/lesson1.html) for a first image project or [Dive into Deep Learning](https://d2l.ai/) for more training loops.

<details>
<summary><strong>Code review</strong> / Training changes after a restart</summary>
<p></p>

Start two runs from identical weights on the same 32 images. Run 20 steps straight through. In the second run save after step 10, rebuild the network and optimizer, restore the checkpoint and finish.

Compare logits on the same batch in `eval()` using `torch.testing.assert_close`. Try restoring only the weights and then restoring AdamW's state as well. AdamW tracks moments and a step count. If you shuffle batches, you'll also need to reproduce the sampler state.

</details>

---

**[Chapter 7. Shipping a model](07_mlops.md)**

[Choose another topic](04_classical_ml.md) / [All chapters](../../README.en.md#sections)
