import yaml
import mlflow
import mlflow.sklearn
from src.ingestion import DataIngestion
from src.preprocessing import DataPreprocessing
from src.trainer import ModelTrainer
from src.evaluator import ModelEvaluator

class TrainingPipeline:
    def __init__(self, config_path):
        """
        Initialize the pipeline by loading the YAML configuration.
        """
        self.config_path = config_path
        with open(self.config_path, 'r') as f:
            self.config = yaml.safe_load(f)
        
    def run_pipeline(self):
        """
        Execute the full modular MLOps workflow.
        """
        # Set the experiment name in MLflow
        mlflow.set_experiment(self.config['mlflow']['experiment_name'])

        # Start an MLflow run to track this specific execution
        with mlflow.start_run(run_name=self.config['mlflow']['run_name']):
            
            # Step 1: Data Ingestion
            # Initialize ingestion with path from config
            ingestion = DataIngestion(self.config['data'])
            df = ingestion.load_data()
            print("--- Step 1: Data Ingested Successfully ---")

            # Step 2: Data Preprocessing
            # Handle scaling, encoding, or splitting
            preprocessing = DataPreprocessing(self.config['data'])
            X_train, X_test, y_train, y_test = preprocessing.process(df)
            print("--- Step 2: Data Preprocessed and Split ---")
            
            # Step 3: Logging Hyperparameters
            # Log params from YAML so we can compare different runs later
            params = self.config['model']['params']
            mlflow.log_params(params)
            print(f"--- Step 3: Logged Parameters: {params} ---")
            
            # Step 4: Model Training
            # Pass the params directly to the trainer
            trainer = ModelTrainer(params)
            model = trainer.train(X_train, y_train)
            print("--- Step 4: Model Training Complete ---")
            
            # Step 5: Evaluation
            # Calculate metrics like Accuracy, Precision, Recall
            evaluator = ModelEvaluator()
            metrics = evaluator.evaluate(model, X_test, y_test)
            
            # Log metrics to MLflow
            mlflow.log_metrics(metrics)
            print(f"--- Step 5: Metrics Logged: {metrics} ---")
            
            # Step 6: Model Versioning (Artifacts)
            # Save the model object into MLflow storage
            mlflow.sklearn.log_model(
                model,
                name="iris_random_forest_model",
                serialization_format="skops"
            )
            
            print("🚀 MLOps Experiment Tracking Completed Successfully!")