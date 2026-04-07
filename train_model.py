import pandas as pd
import joblib
from sklearn.tree import DecisionTreeClassifier

df = pd.read_csv("../data/training_data.csv")

print("Training samples:", len(df))


X = df[
[
"missing_values",
"duplicates",
"inconsistent_case",
"missing_ratio",
"duplicate_ratio",
"row_count",
"column_count"
]
]

y = df["cleaning_action"]


model = DecisionTreeClassifier(
    max_depth=5,
    random_state=42
)

model.fit(X, y)

print("Model trained successfully")


joblib.dump(model, "../models/cleaning_model.pkl")

print("Model saved to models/cleaning_model.pkl")