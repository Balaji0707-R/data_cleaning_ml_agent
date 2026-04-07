import pandas as pd
import random

data = []

for _ in range(1000):

    missing_values = random.choice([0,1])
    duplicates = random.choice([0,1])
    inconsistent_case = random.choice([0,1])

    missing_ratio = round(random.uniform(0,0.5),2) if missing_values else 0
    duplicate_ratio = round(random.uniform(0,0.3),2) if duplicates else 0

    row_count = random.randint(50,5000)
    column_count = random.randint(2,20)

    # decide strategy
    if missing_values and duplicates and inconsistent_case:
        action = "full_cleaning"

    elif missing_values and duplicates:
        action = "fill_missing_remove_duplicates"

    elif missing_values and inconsistent_case:
        action = "fill_missing_normalize_case"

    elif duplicates and inconsistent_case:
        action = "remove_duplicates_normalize_case"

    elif missing_values:
        action = "fill_missing"

    elif duplicates:
        action = "remove_duplicates"

    elif inconsistent_case:
        action = "normalize_case"

    else:
        action = "no_cleaning"

    data.append([
        missing_values,
        duplicates,
        inconsistent_case,
        missing_ratio,
        duplicate_ratio,
        row_count,
        column_count,
        action
    ])

df = pd.DataFrame(data,columns=[
    "missing_values",
    "duplicates",
    "inconsistent_case",
    "missing_ratio",
    "duplicate_ratio",
    "row_count",
    "column_count",
    "cleaning_action"
])

df.to_csv("../data/training_data.csv",index=False)

print("Training dataset generated:",len(df))