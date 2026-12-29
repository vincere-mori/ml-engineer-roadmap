from collections import Counter, defaultdict
from dataclasses import dataclass
from random import Random

SEED = 127


@dataclass(frozen=True)
class Purchase:
    event_id: int
    customer: int
    day: int
    received: int


def make_orders(rng=None):
    if rng is None:
        rng = Random(SEED)
    orders = []
    for customer in range(2000):
        frequency = rng.choice([0.01, 0.03, 0.09, 0.18])
        for day in range(210):
            if rng.random() < frequency:
                lag = rng.choice([0, 0, 0, 1, 2])
                orders.append(Purchase(len(orders), customer, day, day + lag))
    return orders


def features(orders, today):
    history = defaultdict(list)
    seen = set()
    for order in orders:
        if order.received >= today or order.event_id in seen:
            continue
        if today - 90 <= order.day < today:
            history[order.customer].append(today - order.day)
            seen.add(order.event_id)

    return {user: (min(ages), len(ages)) for user, ages in history.items()}


def churned(orders, today, customers):
    buyers = {o.customer for o in orders if today <= o.day < today + 30}
    return set(customers) - buyers


def bucket(row):
    recency, count = row
    return recency > 14, min(count, 6)


def fit(rows, churn):
    totals = Counter(bucket(row) for row in rows.values())
    losses = Counter(bucket(rows[user]) for user in churn)
    return {group: (losses[group] + 1) / (total + 2) for group, total in totals.items()}


def precision_at_k(scores, churn, k=100):
    top = sorted(scores, key=lambda user: (-scores[user], user))[:k]
    return len(set(top) & churn) / len(top)


def main():
    orders = make_orders()
    train = features(orders, 90)
    risk = fit(train, churned(orders, 90, train))

    for today in (130, 180):
        rows = features(orders, today)
        churn = churned(orders, today, rows)
        baseline = {user: row[0] for user, row in rows.items()}
        model = {user: risk.get(bucket(row), 0.5) for user, row in rows.items()}

        print(f"day={today}  customers={len(rows)}  churn={len(churn) / len(rows):.1%}")
        for name, scores in [("recency", baseline), ("learned", model)]:
            print(f"  {name}  precision@100={precision_at_k(scores, churn):.0%}")


if __name__ == "__main__":
    main()
