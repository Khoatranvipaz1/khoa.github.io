from src.pipeline import TrainingPipeline

if __name__ == "__main__":
    CONFIG_FILE = "configs/day3_params.yaml" # Chỉ sửa 1 chỗ duy nhất tại file thực thi chính

    pipeline = TrainingPipeline(config_path=CONFIG_FILE)
    pipeline.run_pipeline()