def detect_issues(df):

    issues = []

    missing_counts = df.isnull().sum()

    for col, count in missing_counts.items():
        if count > 0:
            issues.append({
                "issue_type": "missing_values",
                "column": col,
                "count": int(count)
            })

    duplicate_count = df.duplicated().sum()

    if duplicate_count > 0:
        issues.append({
            "issue_type": "duplicate_rows",
            "count": int(duplicate_count)
        })

    for col in df.select_dtypes(include=["object"]).columns:

        unique_original = df[col].nunique()
        unique_lower = df[col].str.lower().nunique()

        if unique_lower < unique_original:

            issues.append({
                "issue_type": "inconsistent_format",
                "column": col,
                "description": "mixed capitalization"
            })

    return issues