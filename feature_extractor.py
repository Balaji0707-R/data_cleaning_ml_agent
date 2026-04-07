def extract_features(df):

    features = {}

    total_cells = df.shape[0] * df.shape[1]

    missing_count = df.isnull().sum().sum()

    duplicate_count = df.duplicated().sum()

    features["missing_values"] = int(missing_count > 0)
    features["duplicates"] = int(duplicate_count > 0)

    features["missing_ratio"] = missing_count / total_cells
    features["duplicate_ratio"] = duplicate_count / len(df)

    features["row_count"] = df.shape[0]
    features["column_count"] = df.shape[1]

    inconsistent = False

    for col in df.select_dtypes(include=["object"]).columns:

        if df[col].str.lower().nunique() != df[col].nunique():

            inconsistent = True

    features["inconsistent_case"] = int(inconsistent)

    return features