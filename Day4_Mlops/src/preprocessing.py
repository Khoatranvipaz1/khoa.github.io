# src/preprocessing.py
import yaml
from sklearn.model_selection import train_test_split

class DataPreprocessing:
    def __init__(self, config):
        self.config = config

    def process(self, df):
        target_col = self.config.get('target_column', 'target')
        test_size = self.config.get('test_size', 0.2)
        random_state = self.config.get('random_state', 42)

        X = df.drop(target_col, axis=1)
        y = df[target_col]

        return train_test_split(
            X, y,
            test_size=test_size,
            random_state=random_state
        )