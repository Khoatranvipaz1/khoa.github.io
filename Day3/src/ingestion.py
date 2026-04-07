# src/ingestion.py
import pandas as pd
from sklearn.datasets import load_iris

class DataIngestion:
    def __init__(self):
        pass

    def load_data(self):
        iris = load_iris(as_frame=True)
        df = iris.frame
        return df