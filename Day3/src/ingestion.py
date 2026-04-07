import pandas as pd
import yaml
import os

class DataIngestion:
    def __init__(self, config_path):
        # Đọc file cấu hình YAML
        with open(config_path, 'r', encoding='utf-8') as f:
            self.config = yaml.safe_load(f)

    def load_data(self):
        # Lấy link từ file YAML
        url = self.config['external_data_source']
        print(f"📡 Đang tải dữ liệu từ: {url}")
        
        # Tải dữ liệu từ URL
        df = pd.read_csv(url)
        return df

    def save_data(self, df):
        # Lấy đường dẫn lưu file từ YAML
        save_path = self.config['raw_data_path']
        
        # Kiểm tra nếu file đã tồn tại thì dừng lại luôn
        if os.path.exists(save_path):
            print(f"⏩ File {save_path} đã tồn tại. Bỏ qua bước tải dữ liệu.")
            return # Thoát hàm, không làm gì thêm

        # Nếu chưa có thì mới tạo thư mục và lưu
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        df.to_csv(save_path, index=False)
        print(f"✅ Đã tải và lưu dữ liệu mới tại: {save_path}")

if __name__ == "__main__":
    ingestor = DataIngestion()

    # Lấy đường dẫn từ config để kiểm tra trước
    raw_path = ingestor.config['raw_data_path']
    
    if not os.path.exists(raw_path):
        data = ingestor.load_data()
        ingestor.save_data(data)
    else:
        print(f"📦 Dữ liệu đã sẵn sàng tại {raw_path}, bắt đầu Pipeline thôi!")