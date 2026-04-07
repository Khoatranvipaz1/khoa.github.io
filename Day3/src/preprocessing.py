# src/preprocessing.py
from sklearn.model_selection import train_test_split

class DataPreprocessing:
    def __init__(self, df):
        self.df = df

    def split_data(self):
        X = self.df.drop("target", axis=1)
        y = self.df["target"]

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        return X_train, X_test, y_train, y_test