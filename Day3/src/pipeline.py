# src/pipeline.py
from src.ingestion import DataIngestion
from src.preprocessing import DataPreprocessing
from src.trainer import ModelTrainer
from src.evaluator import ModelEvaluator

class TrainingPipeline:
    def __init__(self):
        pass

    def run_pipeline(self):
        # Step 1: Ingestion
        ingestion = DataIngestion()
        df = ingestion.load_data()

        # Step 2: Preprocessing
        preprocessing = DataPreprocessing(df)
        X_train, X_test, y_train, y_test = preprocessing.split_data()

        # Step 3: Training
        trainer = ModelTrainer()
        model = trainer.train(X_train, y_train)

        # Step 4: Evaluation
        evaluator = ModelEvaluator(model)
        evaluator.evaluate(X_test, y_test)