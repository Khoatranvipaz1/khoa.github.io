import pandas as pd
import yaml
import os

class DataIngestion:
    def __init__(self, config):
        self.config = config

    def load_data(self):
        url = self.config['external_data_source']
        df = pd.read_csv(url)
        return df

    def save_data(self, df):
        save_path = self.config['raw_data_path']

        if os.path.exists(save_path):
            print(f"⏩ File {save_path} đã tồn tại. Bỏ qua.")
            return

        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        df.to_csv(save_path, index=False)
        
if __name__ == "__main__":
    ingestor = DataIngestion()

    # Lấy đường dẫn từ config để kiểm tra trước
    raw_path = ingestor.config['raw_data_path']
    
    if not os.path.exists(raw_path):
        data = ingestor.load_data()
        ingestor.save_data(data)
    else:
        print(f"📦 Dữ liệu đã sẵn sàng tại {raw_path}, bắt đầu Pipeline thôi!")