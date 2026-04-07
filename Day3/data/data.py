# src/data.py
from dataclasses import dataclass
from typing import List

@dataclass
class DataSchema:
    feature_columns: List[str]
    target_column: str

IRIS_SCHEMA = DataSchema(
    feature_columns=[
        "sepal length (cm)",
        "sepal width (cm)",
        "petal length (cm)",
        "petal width (cm)"
    ],
    target_column="target"
)