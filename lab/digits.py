import numpy as np
from sklearn.datasets import load_digits
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.metrics.pairwise import pairwise_distances_argmin
from sklearn.svm import SVC

SEED = 127

x, y = load_digits(return_X_y=True)
x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, stratify=y, random_state=SEED
)

print(f"train={len(y_train)}  test={len(y_test)}")
centers = np.array([x_train[y_train == digit].mean(axis=0) for digit in range(10)])
baseline = pairwise_distances_argmin(x_test, centers)
svm = SVC(C=5).fit(x_train, y_train)

for name, pred in [("Centroid", baseline), ("SVM", svm.predict(x_test))]:
    accuracy = accuracy_score(y_test, pred)
    f1 = f1_score(y_test, pred, average="macro")
    print(f"{name}: {(pred == y_test).sum()}/{len(pred)}  accuracy={accuracy:.2%}  macro-F1={f1:.4f}")

    mistakes = [f"{a} as {b}" for a, b in zip(y_test, pred) if a != b]
    print("First mistakes:", ", ".join(mistakes[:5]))
