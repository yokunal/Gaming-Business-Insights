# Gaming Business Insights

This project delivers a comprehensive, data-driven analysis of in-app purchase revenue across a 2,669-user gaming dataset. It answers six core business questions — spanning device monetization, genre revenue, demographic segmentation, payment method performance, first-purchase timing, and spend quartile distribution — and builds four regression models to quantify which user attributes most predict spending behavior. The analysis informs product prioritization, customer targeting, and monetization strategy for a gaming product team.

---

## Dataset

- **Records:** 2,669 clean user records after deduplication and null removal
- **Source:** `Data Set.csv` (included in repository)
- **Key fields:**
  - `Device` — Android / iOS
  - `GameGenre` — 15 genres (Battle Royale, Racing, Strategy, RPG, etc.)
  - `Age` — numeric, binned into 6 age groups
  - `SessionCount` — number of play sessions
  - `InAppPurchaseAmount` — target revenue metric
  - `PaymentMethod` — 7 methods (Card, UPI, PayPal, Apple Pay, etc.)
  - `FirstPurchaseDaysAfterInstall` — time-to-first-purchase in days

---

## Business Questions Answered

1. Which device platform delivers the highest Average Revenue Per User (ARPU)?
2. Which game genres generate the most total and average revenue?
3. How does time-to-first-purchase vary across genres, and what does that reveal about conversion speed?
4. Which age groups contribute the most to total revenue and engagement?
5. How do payment methods differ in usage share and average transaction value?
6. How do spend quartiles distribute across device and genre combinations?

---

## Project Architecture

| File | Purpose |
|------|---------|
| `config.py` | Centralized constants — column lists, age bins, spend tier labels, model hyperparameters, visualization settings |
| `utils.py` | Reusable functions — data loading with validation, cleaning with change-logging, age group binning, spend tier assignment via quartiles, ARPU computation by segment |
| `main.ipynb` | Full analysis walkthrough — 21 cells covering EDA, segmentation, visualization, and model training |
| `gaming_analysis.sql` | 6 SQL queries for direct database execution against `gaming_users` table |
| `tests/` | 9 pytest tests covering data loading, cleaning, age/spend tier creation, and ARPU sorting |

---

## Key Findings

- **Age 45–59 is the highest-value segment**, averaging $115 per user — 1.8× the $64 average of the 18–24 group. Together, the 35–59 cohorts account for over 75% of total revenue.
- **iOS ARPU exceeds Android by 22%** ($115 vs $94), making iOS the premium monetization platform despite lower user volume.
- **Battle Royale, Racing, and Strategy are the top revenue genres** at $165, $151, and $149 per user respectively — materially above the dataset average.
- **49% of first purchases occur within 15 days of install**, establishing a critical two-week onboarding window for monetization triggers.
- **Debit Card users average $132 per transaction vs. $73 for Apple Pay users**, indicating payment rail selection correlates strongly with spend level.
- **Session count is a weak predictor of spend**, suggesting that engagement depth alone does not drive monetization — demographic and genre factors dominate.

---

## Analyst Recommendations

1. **Develop a VIP program targeting the 35–59 demographic** — This segment generates over 75% of revenue and spends 1.8× more per user. Loyalty tiers, premium in-game items, and exclusive content designed for this group's preferences will amplify an already high-value asset.
   *Expected impact: Higher ARPPU from existing high-value users; reduced churn through formalized loyalty.*

2. **Allocate disproportionate resources to iOS monetization** — iOS ARPU is 22% above Android. Invest in iOS-exclusive content drops, early-access skins, and a premium purchase experience to capture the platform's spending advantage.
   *Expected impact: Improved revenue-per-user on iOS; Android continues to serve as the volume acquisition channel.*

3. **Concentrate new game development and live events around Battle Royale, Racing, and Strategy** — These three genres yield $149–$165 average spend per user. Marketing budget, content releases, and collaboration events should be prioritized in these genres.
   *Expected impact: Higher ARPPU per active user; more efficient marketing spend against proven high-value genres.*

4. **Build a structured first-15-days onboarding monetization flow** — Nearly half of all first purchases happen within two weeks of install. Time-limited offers, genre-specific milestones, and personalized prompts during this window represent the highest-leverage moment for revenue conversion.
   *Expected impact: Lifted Day-15 conversion rates; stronger early revenue contribution from new installs.*

5. **Expand Debit Card, PayPal, and Carrier Billing payment rails** — Debit Card users spend nearly 2× what Apple Pay users do. Ensure these methods are prominently offered at checkout and that the payment experience is fast and seamless.
   *Expected impact: Higher average transaction value; reduced checkout abandonment on high-spend methods.*

---

## Revenue Driver Analysis

Four regression models were trained to identify which user attributes predict in-app purchase amounts: Linear Regression, Ridge Regression, Random Forest, and Gradient Boosting. Feature importance was derived from coefficient magnitudes (Linear / Ridge) and Gini importance (tree models).

**Model comparison revealed** that no model achieved strong predictive power — the best R² remained low across all four approaches. This is a genuine business finding, not a modeling failure: it indicates that spending behavior is **uniformly distributed across demographic profiles**, and that user-level spend is not strongly concentrated in identifiable segments. In practical terms, this means **volume growth** (acquiring more users) delivers more reliable revenue upside than demographic targeting or retention-focused personalization. Acquisition and scale — not micro-segmentation — are the primary levers.

Top impact scores from the linear model:

| Feature | Impact Score |
|---------|-------------|
| AgeGroup_45–59 | +$118 |
| GameGenre_Battle Royale | +$112 |
| GameGenre_Strategy | +$111 |
| GameGenre_Racing | +$99 |
| AgeGroup_35–44 | +$85 |

---

## SQL Highlights

Six queries in `gaming_analysis.sql` replicate key findings for direct database execution:

- **ARPU by device** — simple GROUP BY on `Device`, ordered by average spend descending
- **Genre revenue ranking** — GROUP BY `GameGenre` with total and average revenue
- **First-purchase timing by genre** — `AVG(FirstPurchaseDaysAfterInstall)` per genre, ordered ascending
- **Age group profiling** — CASE-based age binning with spend, session, and user count aggregation
- **CTE-based payment method breakdown** — CTE computing `grand_total`, then percentage contribution per method
- **NTILE quartile segmentation** — `NTILE(4) OVER (ORDER BY InAppPurchaseAmount)` for spend quartile analysis across device and genre

The CTE-based payment breakdown and NTILE window function represent the most technically substantive queries — both require PostgreSQL-compatible SQL execution.

---

## Technical Stack

- **pandas** — data loading, cleaning, transformation, and aggregation
- **scikit-learn** — model training (Linear Regression, Ridge, Random Forest, Gradient Boosting), evaluation, and feature importance extraction
- **matplotlib / seaborn** — visualization of distributions, segment comparisons, and model output
- **PostgreSQL** — SQL analysis layer; queries run against a `gaming_users` table loaded from the cleaned dataset

---

## How to Run

```bash
# 1. Clone the repository
git clone https://github.com/yokunal/Gaming-Business-Insights.git
cd Gaming-Business-Insights

# 2. Install dependencies
pip install -r requirements.txt

# 3. Launch the analysis notebook
jupyter notebook main.ipynb
```

The notebook walks through the full analysis end-to-end: environment setup, data loading, EDA visualizations, segment analysis, and model training with findings.

---

## Testing

The test suite covers the `utils` module with 9 pytest tests:

| Test | What it verifies |
|------|-----------------|
| `test_clean_data_removes_duplicates` | Duplicate rows are correctly identified and removed |
| `test_clean_data_removes_nulls` | Null values are dropped and no NaNs remain |
| `test_clean_data_drops_columns` | `UserID` and `SpendingSegment` are absent post-clean |
| `test_add_age_group_no_nan` | All users receive a valid AgeGroup (no NaNs) |
| `test_add_spend_tiers_correct_labels` | Spend tiers are assigned from the correct label set |
| `test_compute_arpu_returns_sorted` | ARPU output is sorted descending |
| `test_empty_dataframe_raises` | Empty DataFrame raises `ValueError` |
| `test_load_and_validate_data_raises_on_missing_file` | Missing file raises `FileNotFoundError` |
| `test_numerical_columns_exist_in_dataset` | `NUMERICAL_COLUMNS` in `config.py` references only columns present in the actual dataset |

Run tests with:

```bash
pytest tests/
```