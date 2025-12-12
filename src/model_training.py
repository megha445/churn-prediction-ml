import pickle
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.ensemble import RandomForestClassifier


def train_model(X_train, y_train, n_estimators=200, random_state=42):
    """
    Train a Random Forest model.
    """
    model = RandomForestClassifier(
        n_estimators=n_estimators,
        random_state=random_state
    )
    model.fit(X_train, y_train)
    return model


def evaluate_model(model, X_test, y_test):
    """
    Return evaluation metrics.
    """
    preds = model.predict(X_test)

    return {
        "accuracy": accuracy_score(y_test, preds),
        "report": classification_report(y_test, preds),
        "confusion_matrix": confusion_matrix(y_test, preds)
    }


def save_model(model, path="models/churn_model.pkl"):
    """
    Save trained model to disk.
    """
    with open(path, "wb") as f:
        pickle.dump(model, f)
