def strategy_to_steps(strategy, issues):

    steps = []

    for issue in issues:

        if issue["issue_type"] == "missing_values":

            column = issue["column"]

            steps.append(
                f"Fill missing values in '{column}' using median or mode"
            )

        if issue["issue_type"] == "duplicate_rows":

            steps.append(
                "Remove duplicate rows using dataframe.drop_duplicates()"
            )

        if issue["issue_type"] == "inconsistent_format":

            column = issue["column"]

            steps.append(
                f"Normalize '{column}' column to lowercase"
            )

    return steps