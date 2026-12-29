"""Replay the call list at two dates and inspect ties at the cutoff."""

from random import Random

from churn import SEED, bucket, churned, features, fit, make_orders


def ranking(rows, risk, method):
    def score(user):
        age = rows[user][0]
        if method == "recency":
            return -age, user

        probability = risk.get(bucket(rows[user]), 0.5)
        if method == "learned":
            return -probability, user
        if method == "age_tiebreak":
            return -probability, -age, user
        raise ValueError(method)

    return sorted(rows, key=score)


def boundary(rows, risk, churn, k):
    scores = {u: risk.get(bucket(row), 0.5) for u, row in rows.items()}
    cutoff = sorted(scores.values(), reverse=True)[k - 1]
    above = {u for u, score in scores.items() if score > cutoff}
    tied = {u for u, score in scores.items() if score == cutoff}
    seats = k - len(above)

    fixed = len(above & churn)
    worst = fixed + max(0, seats - len(tied - churn))
    best = fixed + min(seats, len(tied & churn))
    return len(tied), seats, worst, best


def replay(orders, day, k):
    train = features(orders, 90)
    risk = fit(train, churned(orders, 90, train))
    rows = features(orders, day)
    if day < 122 or day + 30 > 210:
        raise ValueError("Need mature training labels and a complete evaluation window")
    if not 0 < k <= len(rows):
        raise ValueError("Call capacity must fit the eligible population")

    lists = {}
    for name in ("recency", "learned", "age_tiebreak"):
        lists[name] = set(ranking(rows, risk, name)[:k])

    churn = churned(orders, day, rows)
    counts = {name: len(users & churn) for name, users in lists.items()}
    added = lists["age_tiebreak"] - lists["learned"]
    removed = lists["learned"] - lists["age_tiebreak"]
    swaps = len(added), len(added & churn), len(removed & churn)
    return counts, boundary(rows, risk, churn, k), swaps


def repeat_stores():
    rng = Random(SEED)
    make_orders(rng)  # skip the store already used to choose the rule
    differences = []
    for _ in range(20):
        counts, _, _ = replay(make_orders(rng), 180, 100)
        differences.append(counts["age_tiebreak"] - counts["recency"])
    return differences


def main():
    orders = make_orders()
    for day in (130, 180):
        for k in (50, 100, 200):
            counts, ties, swaps = replay(orders, day, k)
            size, seats, low, high = ties
            changed, gained, lost = swaps
            print(f"day={day} k={k}  {counts}")
            print(f"  tie={size} seats={seats} possible_hits={low}..{high}")
            print(f"  replacements={changed} gained={gained} lost={lost}")

    delta = repeat_stores()
    print("20 new simulated stores, day=180 k=100")
    print("  age_tiebreak minus recency:", delta)
    print(f"  mean={sum(delta) / len(delta):+.2f} wins={sum(d > 0 for d in delta)} ties={delta.count(0)}")


if __name__ == "__main__":
    main()
