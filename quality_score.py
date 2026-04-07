def estimate_quality_score(df):

    total_cells = df.shape[0] * df.shape[1]

    missing = df.isnull().sum().sum()
    duplicates = df.duplicated().sum()

    penalty = (missing * 2) + (duplicates * 3)

    score = max(0, 100 - penalty)

    return f"{score}/100"