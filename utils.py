import logging
from pathlib import Path
from typing import Tuple, List

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

logger = logging.getLogger(__name__)


def load_and_validate_data(filepath: Path) -> pd.DataFrame:
    """
    Load CSV and validate required columns exist.

    Args:
        filepath: Path to the CSV file

    Returns:
        Loaded DataFrame

    Raises:
        FileNotFoundError: If filepath does not exist
        ValueError: If required columns are missing
    """
    if not filepath.exists():
        raise FileNotFoundError(f"Data file not found: {filepath}")
    try:
        df = pd.read_csv(filepath)
        logger.info(f"Loaded {len(df):,} rows × {df.shape[1]} columns from {filepath.name}")
        return df
    except Exception as e:
        logger.error(f"Failed to load data: {e}")
        raise


def clean_data(df: pd.DataFrame, columns_to_drop: List[str]) -> Tuple[pd.DataFrame, dict]:
    """
    Remove duplicates, nulls, and drop specified columns.

    Returns:
        Tuple of (cleaned_df, change_log dict)
    """
    change_log = {}

    # Drop columns
    cols_present = [c for c in columns_to_drop if c in df.columns]
    df = df.drop(columns=cols_present)
    change_log["columns_dropped"] = cols_present

    # Duplicates
    before = len(df)
    df = df.drop_duplicates()
    change_log["duplicates_removed"] = before - len(df)

    # Nulls
    before = len(df)
    df = df.dropna()
    change_log["null_rows_removed"] = before - len(df)
    change_log["final_rows"] = len(df)

    if len(df) == 0:
        raise ValueError("DataFrame is empty after cleaning — check raw data.")

    logger.info(f"Cleaning complete: {change_log}")
    return df, change_log


def add_age_group(df: pd.DataFrame, age_col: str,
                  bins: list, labels: list) -> pd.DataFrame:
    """Create AgeGroup column using pd.cut with clipping to avoid NaN."""
    df = df.copy()
    df[age_col] = df[age_col].clip(lower=bins[0], upper=bins[-1] - 1)
    df["AgeGroup"] = pd.cut(df[age_col], bins=bins, labels=labels, right=False)
    logger.info(f"AgeGroup distribution:\n{df['AgeGroup'].value_counts().to_string()}")
    return df


def add_spend_tiers(df: pd.DataFrame, spend_col: str,
                    labels: list) -> pd.DataFrame:
    """Bin users into spend tiers using quartiles."""
    df = df.copy()
    df["SpendTier"] = pd.qcut(df[spend_col], q=len(labels),
                               labels=labels, duplicates="drop")
    logger.info(f"Spend tier distribution:\n{df['SpendTier'].value_counts().to_string()}")
    return df


def compute_arpu(df: pd.DataFrame, segment_col: str,
                 spend_col: str) -> pd.DataFrame:
    """
    Compute Average Revenue Per User by segment, sorted descending.

    Returns:
        DataFrame with columns [segment_col, 'arpu', 'user_count']
    """
    result = (
        df.groupby(segment_col, observed=False)[spend_col]
        .agg(arpu="mean", user_count="count")
        .reset_index()
        .sort_values("arpu", ascending=False)
        .round({"arpu": 2})
    )
    return result


def save_plot(fig: plt.Figure, filename: str, plots_dir: Path,
              dpi: int = 150) -> None:
    """Save matplotlib figure to images/ directory."""
    plots_dir.mkdir(parents=True, exist_ok=True)
    filepath = plots_dir / filename
    fig.savefig(filepath, dpi=dpi, bbox_inches="tight")
    logger.info(f"Plot saved to {filepath}")
    plt.close(fig)