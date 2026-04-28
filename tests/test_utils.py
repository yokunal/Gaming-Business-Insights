import pytest
import pandas as pd
import numpy as np
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from utils import clean_data, add_age_group, add_spend_tiers, compute_arpu


@pytest.fixture
def sample_df():
    return pd.DataFrame({
        "UserID": [1, 2, 3, 4, 4],
        "Age": [22, 35, 17, 50, 50],
        "Gender": ["Male", "Female", "Male", None, None],
        "Device": ["iOS", "Android", "iOS", "iOS", "iOS"],
        "GameGenre": ["RPG", "Strategy", "RPG", "Action", "Action"],
        "PaymentMethod": ["Card", "UPI", "Card", "Wallet", "Wallet"],
        "SessionCount": [10, 25, 5, 40, 40],
        "InAppPurchaseAmount": [500.0, 1200.0, 200.0, None, None],
        "DaysToFirstPurchase": [7, 3, 15, 20, 20],
        "SpendingSegment": ["Low", "High", "Low", "Mid", "Mid"],
    })


def test_clean_data_removes_duplicates(sample_df):
    cleaned, log = clean_data(sample_df, ["UserID", "SpendingSegment"])
    assert log["duplicates_removed"] == 1


def test_clean_data_removes_nulls(sample_df):
    cleaned, log = clean_data(sample_df, ["UserID", "SpendingSegment"])
    assert cleaned.isnull().sum().sum() == 0
    assert log["null_rows_removed"] >= 1


def test_clean_data_drops_columns(sample_df):
    cleaned, log = clean_data(sample_df, ["UserID", "SpendingSegment"])
    assert "UserID" not in cleaned.columns
    assert "SpendingSegment" not in cleaned.columns


def test_add_age_group_no_nan(sample_df):
    cleaned, _ = clean_data(sample_df, ["UserID", "SpendingSegment"])
    from config import AGE_BINS, AGE_LABELS
    result = add_age_group(cleaned, "Age", AGE_BINS, AGE_LABELS)
    assert result["AgeGroup"].isna().sum() == 0


def test_add_spend_tiers_correct_labels(sample_df):
    cleaned, _ = clean_data(sample_df, ["UserID", "SpendingSegment"])
    result = add_spend_tiers(cleaned, "InAppPurchaseAmount",
                             ["Low Spender", "High Spender"])
    assert set(result["SpendTier"].dropna()) <= {"Low Spender", "High Spender"}


def test_compute_arpu_returns_sorted(sample_df):
    cleaned, _ = clean_data(sample_df, ["UserID", "SpendingSegment"])
    result = compute_arpu(cleaned, "Device", "InAppPurchaseAmount")
    assert result["arpu"].is_monotonic_decreasing


def test_empty_dataframe_raises(sample_df):
    empty_df = sample_df.iloc[0:0]
    with pytest.raises(ValueError, match="empty after cleaning"):
        clean_data(empty_df, [])


def test_load_and_validate_data_raises_on_missing_file():
    from utils import load_and_validate_data
    with pytest.raises(FileNotFoundError, match="not found"):
        load_and_validate_data(Path("nonexistent_file.csv"))


def test_numerical_columns_exist_in_dataset():
    from config import RAW_DATA_PATH, NUMERICAL_COLUMNS, COLUMNS_TO_DROP
    df = pd.read_csv(RAW_DATA_PATH)
    df = df.drop(columns=[c for c in COLUMNS_TO_DROP if c in df.columns])
    missing = [c for c in NUMERICAL_COLUMNS if c not in df.columns]
    assert missing == [], f"NUMERICAL_COLUMNS references columns not in dataset: {missing}"