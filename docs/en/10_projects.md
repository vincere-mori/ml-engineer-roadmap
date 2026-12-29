# 10. A portfolio project

[Contents](../../README.en.md#sections) / [FAQ](notebooks.md) / [Русский](../ru/10_projects.md)

> **Exercise** / [Predict tomorrow's bike rentals](#forecast-the-next-day)

A bike rental operator wants tomorrow's trip count by the end of today. A simple forecast for next Monday is the number of rides last Monday. Before training a model, find out how often that rule gets you into trouble.

## Forecast the next day

Open a fresh [Colab notebook](https://colab.research.google.com/) or use Python with pandas. This first cell reads `day.csv` directly from the [UCI Bike Sharing dataset](https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset). It contains 731 daily observations from Washington, D.C., in 2011 and 2012.

```python
from urllib.request import urlopen
from zipfile import ZipFile
from io import BytesIO
import pandas as pd

url = "https://archive.ics.uci.edu/static/public/275/bike+sharing+dataset.zip"
with urlopen(url, timeout=30) as response:
    archive = ZipFile(BytesIO(response.read()))

with archive.open("day.csv") as file:
    rides = pd.read_csv(file, parse_dates=["dteday"])

rides = rides.set_index("dteday").sort_index()
```

The `cnt` column holds the number of rides. In a second cell, shift that series by seven days and compare the forecast with the observed count. Using `asfreq("D")` keeps the dates aligned even if a row goes missing.

```python
daily = rides["cnt"].asfreq("D")
forecast = daily.shift(7)

errors = (daily - forecast).abs().loc["2012-11-01":]
print(errors.mean().round(1))
print(errors.nlargest(3))
```

The mean absolute error (MAE) for November and December is 1,486.7 rides per day. Now replace `shift(7)` with `shift(1)`. This time, tomorrow's forecast is today's count. Which rule wins?

<details>
<summary><strong>Check the two forecasts</strong></summary>
<p></p>

Over the same 61 days, yesterday's count gives an MAE of 783.5 rides. The gap is big enough to investigate. Switch back to the weekly rule and look at the three largest errors.

</details>

## What happened on November 5?

| Monday | Rides |
| --- | ---: |
| October 22 | 7,058 |
| October 29 | 22 |
| November 5 | 5,259 |
| November 12 | 6,269 |

The weekly rule predicted just 22 trips for November 5. A week earlier, [Capital Bikeshare had suspended service during Hurricane Sandy](https://www.arlnow.com/2012/10/31/bikeshare-fares-well-but-cyclists-cautioned-of-hazards/). Repeating that unusually quiet Monday cost the forecast 5,237 rides in a single day.

Try the median of several previous Mondays. The November error gave you that idea, so test it on other periods before drawing a conclusion.

## Add a model

Start with day of week, month and a holiday flag. For a forecast indexed by the day you're predicting, use `daily.shift(1)` for the last known count and `daily.shift(1).rolling(7).mean()` for the trailing average.

Two columns are particularly tempting. For the day you're predicting, `casual` and `registered` add up to the answer. Leave them out. The recorded weather also comes from the future. Use archived forecasts available the previous evening or start with calendar features and ride history alone.

Use [successive time windows](https://scikit-learn.org/stable/auto_examples/applications/plot_time_series_lagged_features.html), training on earlier dates each time. Publish a small table of monthly errors and a chart of the forecasts against actual rides. The four Mondays would make a useful caption. Keep a [record of your experiments](../../PROGRESS.en.md).

<details>
<summary><strong>Four other projects to try</strong></summary>
<p></p>

| Project | First comparison | Cases to inspect |
| --- | --- | --- |
| [MovieLens](https://grouplens.org/datasets/movielens/latest/) recommendations | Popular films from the previous period | Users with two ratings |
| [Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail) repeat purchases | Days since last order | Returns and cancellations |
| [CLINC150](https://github.com/clinc/oos-eval) support routing | TF-IDF and a linear classifier | Unknown topics |
| Documentation search | Word overlap with page titles | Old pages and version numbers |

</details>

<details>
<summary><strong>Code review</strong> / Is the forecast ready for the rental team?</summary>
<p></p>

Choose three non-overlapping 28-day windows. Each evening, predict the next day using only what you knew that evening. Freeze the model selection rule before the last window.

For each window, compare model MAE and the weekly baseline on the same dates. Remove tomorrow's actual weather. If the gain disappears, look for archived weather forecasts with issue times. Document the worst week and what the rental team should do when a file is late.

</details>

---

**[Chapter 7. Shipping a model](07_mlops.md)**

[Choose another topic](04_classical_ml.md) / [All chapters](../../README.en.md#sections) / [Books and courses](11_resources.md)
