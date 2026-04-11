# src/preprocessing.py
import yaml
from sklearn.model_selection import train_test_split

class DataPreprocessing:
    def __init__(self, df, config_path="configs/day3_params.yaml"):
        self.df = df
        with open(config_path, 'r') as f:
            self.config = yaml.safe_load(f)

    def split_data(self):
        # Lấy tên cột từ file YAML, nếu không có thì mặc định là 'target'
        target_col = self.config.get('target_column', 'target')
        test_size = self.config.get('test_size', 0.2)
        random_state = self.config.get('random_state', 42)

        # Tách X và y dựa trên cấu hình
        X = self.df.drop(target_col, axis=1)
        y = self.df[target_col]

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=random_state
        )
        return X_train, X_test, y_train, y_test