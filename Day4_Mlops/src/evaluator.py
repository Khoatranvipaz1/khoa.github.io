# src/evaluator.py
from sklearn.metrics import accuracy_score

class ModelEvaluator:
    def evaluate(self, model, X_test, y_test):
        preds = model.predict(X_test)
        acc = accuracy_score(y_test, preds)

        return {
            "accuracy": acc
        }