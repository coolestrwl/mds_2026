from pathlib import Path
import pickle
import sqlite3

import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

def train_one_model(X_train, X_test, y_train, y_test, model_type: str, model_name: str):

    if model_type == "logistic_regression":
        model = LogisticRegression(max_iter=1000)
    elif model_type == "knn":
        n_samples = len(y_train)
        n_neighbors = min(5, n_samples) 
        model = KNeighborsClassifier(n_neighbors=n_neighbors)
    
 
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    
    acc = accuracy_score(y_test, pred)
    
    n_classes = len(np.unique(y_test))
    average_type = 'binary' if n_classes == 2 else 'weighted'
    
    prec = precision_score(y_test, pred, average=average_type, zero_division=0)
    rec = recall_score(y_test, pred, average=average_type, zero_division=0)
    f1 = f1_score(y_test, pred, average=average_type, zero_division=0)
    
    Path("models").mkdir(exist_ok=True)
    model_path = Path("models") / f"{model_name}_{model_type}.pkl"
    with open(model_path, "wb") as f:
        pickle.dump(model, f)
    
    return {
        "model_type": model_type,
        "accuracy": acc,
        "precision": prec,
        "recall": rec,
        "f1_score": f1,
        "model_path": str(model_path)
    }


def train_model(filename: str, model_name: str, train_size: float):
    path = Path("data") / filename
    df = pd.read_csv(path)

    target = df.columns[-1]
    X = pd.get_dummies(df.drop(columns=[target]), drop_first=True)
    y = df[target]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, train_size=train_size, random_state=42
    )

    logreg_res = train_one_model(
        X_train, X_test, y_train, y_test, 
        "logistic_regression", model_name
    )
    
    knn_res = train_one_model(
        X_train, X_test, y_train, y_test, 
        "knn", model_name
    )

    conn = sqlite3.connect("models.db")

    conn.execute(
        "INSERT INTO training_results (model_name, model_type, accuracy, precision, recall, f1_score, model_path) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (f"{model_name}_logreg", "logistic_regression", logreg_res['accuracy'], logreg_res['precision'], logreg_res['recall'], logreg_res['f1_score'], logreg_res['model_path'])
    )
    conn.execute(
        "INSERT INTO training_results (model_name, model_type, accuracy, precision, recall, f1_score, model_path) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (f"{model_name}_knn", "knn", knn_res['accuracy'], knn_res['precision'], knn_res['recall'], knn_res['f1_score'], knn_res['model_path'])
    )

    conn.commit()
    conn.close()

    return {
        "logistic_regression": {
            "accuracy": logreg_res['accuracy'],
            "precision": logreg_res['precision'],
            "recall": logreg_res['recall'],
            "f1_score": logreg_res['f1_score'],
            "model_path": logreg_res['model_path']
        },
        "knn": {
            "accuracy": knn_res['accuracy'],
            "precision": knn_res['precision'],
            "recall": knn_res['recall'],
            "f1_score": knn_res['f1_score'],
            "model_path": knn_res['model_path']
        }
    }
