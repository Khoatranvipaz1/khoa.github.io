# src/pipeline.py
from src.ingestion import DataIngestion
from src.preprocessing import DataPreprocessing
from src.trainer import ModelTrainer
from src.evaluator import ModelEvaluator

class TrainingPipeline:
    def __init__(self, config_path):
        # Nhận đường dẫn config từ main.py và lưu lại
        self.config_path = config_path

    def run_pipeline(self):
        # Step 1: Ingestion
        # Truyền config_path để Ingestion biết chỗ lấy URL và chỗ lưu file
        ingestion = DataIngestion(config_path=self.config_path)
        df = ingestion.load_data()
        ingestion.save_data(df) 

        # Step 2: Preprocessing
        # Truyền config_path để Preprocessing biết tên cột target_column
        preprocessing = DataPreprocessing(df, config_path=self.config_path)
        X_train, X_test, y_train, y_test = preprocessing.split_data()

        # Step 3: Training
        # Trainer cũng nên nhận config_path nếu bạn muốn điều chỉnh Hyperparameters (learning_rate, v.v.)
        trainer = ModelTrainer() 
        model = trainer.train(X_train, y_train)

        # Step 4: Evaluation
        evaluator = ModelEvaluator(model)
        evaluator.evaluate(X_test, y_test)