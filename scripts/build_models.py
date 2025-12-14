import os
import joblib

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


def train_v1():
    data = load_iris()
    X_train, _, y_train, _ = train_test_split(
        data.data, data.target, test_size=0.2, random_state=42, stratify=data.target
    )
    model = LogisticRegression(max_iter=200, random_state=42)
    model.fit(X_train, y_train)
    return model


def train_v1_1():
    data = load_iris()
    X_train, _, y_train, _ = train_test_split(
        data.data, data.target, test_size=0.2, random_state=42, stratify=data.target
    )
    model = Pipeline(
        [
            ("scaler", StandardScaler()),
            ("clf", LogisticRegression(max_iter=300, random_state=42, C=0.8)),
        ]
    )
    model.fit(X_train, y_train)
    return model


if __name__ == "__main__":
    os.makedirs("models", exist_ok=True)
    joblib.dump(train_v1(), "models/model_v1.pkl")
    joblib.dump(train_v1_1(), "models/model_v1_1.pkl")
    print("saved models/model_v1.pkl, models/model_v1_1.pkl")
