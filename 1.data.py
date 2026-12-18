import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

SEED = 14
TEST_SIZE = 0.20
CSV_PATH = "heart.csv"
TARGET = "HeartDisease"

def _load_csv(path=CSV_PATH, target=TARGET):
    df = pd.read_csv(path)
    y = df[target].to_numpy()
    X = pd.get_dummies(df.drop(columns=[target]), dtype=int)
    return X.to_numpy(dtype=float), y, list(X.columns)
