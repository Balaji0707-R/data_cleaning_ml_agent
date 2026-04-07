import joblib
import pandas as pd
import logging

from src.data_loader import load_dataset
from src.feature_extractor import extract_features
from src.issue_detector import detect_issues
from src.strategy_mapper import strategy_to_steps
from src.quality_score import estimate_quality_score

DATA_PATH = "data/sample_dataset.csv"
MODEL_PATH = "models/cleaning_model.pkl"

FEATURE_COLUMNS = [
    "missing_values",
    "duplicates",
    "inconsistent_case",
    "missing_ratio",
    "duplicate_ratio",
    "row_count",
    "column_count"
]

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def run_agent():

    try:

        logging.info("Loading dataset...")
        df = load_dataset(DATA_PATH)

        logging.info("Detecting data quality issues...")
        issues = detect_issues(df)

        logging.info("Extracting dataset features...")
        features = extract_features(df)

        logging.info("Preparing features for ML model...")

        X = pd.DataFrame([features], columns=FEATURE_COLUMNS)

        logging.info("Loading trained ML model...")
        model = joblib.load(MODEL_PATH)

        logging.info("Predicting cleaning strategy using ML model...")
        strategy = model.predict(X)[0]

        logging.info(f"Predicted cleaning strategy: {strategy}")

        logging.info("Mapping strategy to cleaning steps...")
        cleaning_steps = strategy_to_steps(strategy, issues)

        logging.info("Estimating dataset quality score...")
        quality_score = estimate_quality_score(df)

        result = {
            "data_issues": issues,
            "cleaning_steps": cleaning_steps,
            "estimated_data_quality_score": quality_score
        }

        return result

    except Exception as e:

        logging.error("Agent execution failed")
        logging.error(str(e))

        return {
            "data_issues": [],
            "cleaning_steps": [],
            "estimated_data_quality_score": "Error"
        }


if __name__ == "__main__":

    output = run_agent()

    print("\n===== DATA CLEANING STRATEGY AGENT OUTPUT =====\n")
    print(output)