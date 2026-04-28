from pathlib import Path

# Project root
ROOT_DIR = Path(__file__).parent

# Data
RAW_DATA_PATH = ROOT_DIR / "Data Set.csv"

# Features
COLUMNS_TO_DROP = ["UserID", "SpendingSegment", "LastPurchaseDate"]
CATEGORICAL_COLUMNS = ["Gender", "Device", "GameGenre", "PaymentMethod", "AgeGroup"]
NUMERICAL_COLUMNS = ["Age", "SessionCount", "AverageSessionLength", "FirstPurchaseDaysAfterInstall"]
TARGET_COLUMN = "InAppPurchaseAmount"

# Age segmentation
AGE_BINS = [10, 18, 25, 35, 45, 60, 100]
AGE_LABELS = ["<18", "18-24", "25-34", "35-44", "45-59", "60+"]

# Spending tiers (quartile-based)
SPEND_TIER_LABELS = ["Low Spender", "Mid Spender", "High Spender", "Top Spender"]

# Model
TEST_SIZE = 0.2
RANDOM_STATE = 42
TOP_N_FEATURES = 7

# Visualization
FIGURE_PALETTE = "Set2"
DEFAULT_DPI = 150
PLOTS_DIR = ROOT_DIR / "images"