# src/trainer.py
from sklearn.ensemble import RandomForestClassifier

class ModelTrainer:
    def __init__(self, params):
        self.params = params
        self.model = RandomForestClassifier(**self.params)

    def train(self, X_train, y_train):
        self.model.fit(X_train, y_train)
        return self.model