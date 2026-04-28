# Gaming User Analytics & Revenue Drivers: Python-Only Project

This project provides an end-to-end data analysis solution for understanding key user segments, engagement behaviors, and revenue drivers in the gaming industry. Leveraging Python for data wrangling, EDA, visualization, and regression, the notebook guides stakeholders from raw data to business strategy and action.

---

## Project Overview

This project analyzes user-level gaming data to understand what drives in-app purchase revenue. It covers data cleaning, exploratory analysis, and revenue driver identification to inform product and marketing strategy.

**Business Question:** Which user attributes and behaviors most strongly influence in-app spending?

---

## Project Structure

```
Gaming-Business-Insights/
├── Data Set.csv              # User-level gaming dataset (2,669 records after cleaning)
├── main.ipynb                # Full analysis notebook (21 cells, 10 plots)
├── config.py                 # Project configuration (paths, columns, model params)
├── utils.py                  # Data processing utilities (load, clean, segment, compute ARPU)
├── tests/
│   └── test_utils.py        # Test suite (9 tests covering utils.py)
├── gaming_analysis.sql       # SQL analysis for 6 business questions
├── images/                   # Generated visualization outputs
├── requirements.txt          # Python dependencies
└── README.md                 # Project documentation
```

---

## Requirements

- Python 3.8+
- pandas
- numpy
- matplotlib
- seaborn
- scikit-learn

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Analysis Workflow

### Step 1 — Environment Setup

Import required libraries and configure display settings.

### Step 2 — Obtain & Place the Dataset

The dataset (`Data Set.csv`) is already included in the repository. It contains user-level gaming data with 2,669 records after cleaning, covering:

- **Demographics:** Age, Gender
- **Platform:** Device (Android/iOS)
- **Game Content:** GameGenre (15 genres including Battle Royale, Simulation, Racing, etc.)
- **Engagement Metrics:** SessionCount, AverageSessionLength
- **Transaction Data:** InAppPurchaseAmount, PaymentMethod (7 methods), FirstPurchaseDaysAfterInstall, LastPurchaseDate

### Step 3 — Data Cleaning

- Dropped `UserID` and `SpendingSegment` (identifiers/not useful)
- Removed 355 rows with missing values → 2,669 clean records
- Verified zero duplicate rows

### Step 4 — Exploratory Data Analysis

Visualized distributions across Gender, Device, GameGenre, and PaymentMethod. Analyzed average spend by device, session count vs. spend, top genres by revenue, total revenue by age group, and average time to first purchase by genre.

---

## Results and Insights

**1. Age Group 45–59 spends 1.8× more per user than the 18–24 segment ($115 vs $64 average)** — The 35–59 demographic dominates total revenue generation, with 35–44 contributing $74,650 and 45–59 contributing $71,783. Combined, these two segments account for the vast majority of in-app purchase revenue.

**2. iOS users show 22% higher ARPU than Android ($115 vs $94)** — Despite Android having a larger user base, iOS users convert at a higher average purchase value. This premium behavior suggests iOS users represent a high-value segment worth targeted engagement.

**3. Battle Royale, Racing, and Strategy are the top revenue-generating genres** — Battle Royale leads with $165 average spend per user, followed by Racing ($151) and Strategy ($149). These three genres significantly outpace the average across all genres.

**4. The 18–24 segment is the smallest revenue contributor despite being digitally active** — Users under 24 show the lowest average spend ($64–$121), indicating either price sensitivity, limited payment access, or different play-to-pay conversion patterns. This segment represents an opportunity for targeted pricing experiments.

**5. Payment methods are evenly distributed, but Debit Card users spend the most** — No single payment method dominates usage (all between 12–15%), but Debit Card users average $132 per purchase vs. $73 for Apple Pay users. Supporting carrier billing and PayPal expansions may capture higher-spend users.

**6. Nearly half (49%) of all first purchases occur within 15 days of install** — This establishes a critical two-week conversion window for onboarding and early monetization. Genres like Strategy and Puzzle show the fastest conversion, while Casual and Racing take longer.

---

## Business Recommendations

**1. Target the 35–59 demographic with premium content and VIP programs**
The 35–59 age group generates over 75% of total revenue and spends 1.8× more per user than the 18–24 segment. Develop age-targeted campaigns, loyalty tiers, and premium in-game items specifically designed for this group's preferences and spending capacity.

**2. Invest disproportionately in iOS monetization experiences**
iOS ARPU is 22% higher than Android. Allocate more resources to iOS-exclusive content, in-app purchases, and VIP treatment (early access, exclusive skins) to maximize revenue from this high-value segment while maintaining Android as a volume channel.

**3. Prioritize Battle Royale, Racing, and Strategy for new game launches and content drops**
These three genres yield the highest average spend ($149–$165 per user). Concentrate marketing budget, live events, and exclusive item releases in these genres to maximize ARPPU and attract high-spend players.

**4. Design a dedicated first-15-days onboarding monetization flow**
With 49% of first purchases happening within two weeks, the onboarding window is the single highest-leverage moment for revenue conversion. Implement time-limited offers, personalized prompts, and genre-specific milestones in the first two weeks post-install.

**5. Expand Debit Card, PayPal, and Carrier Billing payment infrastructure**
Debit Card users spend nearly twice as much as Apple Pay users ($132 vs $73). Ensure these payment rails are seamless, fast, and prominently offered at checkout. Carrier billing growth (14.6% share) suggests opportunity to further invest in mobile carrier partnerships.

---

## Revenue Driver Analysis

Rather than treating spending as unpredictable, this analysis quantifies which user attributes have the greatest impact on in-app purchase amounts. Using regression-derived impact scores, we identify the features most associated with higher or lower spend.

**Methodology:** Categorical variables (Gender, Device, GameGenre, PaymentMethod, AgeGroup) were one-hot encoded. Each feature's coefficient represents its impact score — the dollar change in average in-app purchase associated with that attribute holding all others constant.

**Top Revenue Drivers (Impact Scores):**

| Rank | Feature | Impact Score |
|------|---------|-------------|
| 1 | AgeGroup_45-59 | +$118 |
| 2 | GameGenre_Battle Royale | +$112 |
| 3 | GameGenre_Strategy | +$111 |
| 4 | GameGenre_Racing | +$99 |
| 5 | AgeGroup_35-44 | +$85 |
| 6 | GameGenre_MOBA | +$72 |
| 7 | GameGenre_MMORPG | +$56 |

**Negative Associations:**

| Feature | Impact Score |
|---------|-------------|
| Age (raw variable) | -$4 per year |
| AgeGroup_18-24 | -$32 |
| Gender_Other | -$27 |

**Interpretation:** Being in the 45–59 age group adds approximately $118 to expected spending versus the baseline. Playing Battle Royale, Strategy, or Racing genres each adds $99–$112 versus lower-monetizing genres. Younger age groups (18–24) and non-binary gender profiles are associated with notably lower spend — these segments may need differentiated product or pricing approaches.

---

## SQL Analysis

The following queries replicate key findings from the Python analysis against the raw dataset.

**1. Revenue by Game Genre (identifying top-monetizing genres)**
```sql
SELECT
    GameGenre,
    COUNT(*) AS total_users,
    AVG(InAppPurchaseAmount) AS avg_spend,
    SUM(InAppPurchaseAmount) AS total_revenue
FROM gaming_data
GROUP BY GameGenre
ORDER BY avg_spend DESC;
```

**2. ARPU by Device Platform (iOS vs Android)**
```sql
SELECT
    Device,
    COUNT(*) AS total_users,
    AVG(InAppPurchaseAmount) AS avg_spend
FROM gaming_data
GROUP BY Device
ORDER BY avg_spend DESC;
```

**3. First Purchase Timing Distribution (conversion window analysis)**
```sql
SELECT
    CASE
        WHEN FirstPurchaseDaysAfterInstall <= 7 THEN 'Week 1'
        WHEN FirstPurchaseDaysAfterInstall <= 14 THEN 'Week 2'
        WHEN FirstPurchaseDaysAfterInstall <= 30 THEN 'Month 1'
        ELSE 'After Month 1'
    END AS purchase_window,
    COUNT(*) AS users,
    AVG(InAppPurchaseAmount) AS avg_spend
FROM gaming_data
WHERE InAppPurchaseAmount IS NOT NULL
GROUP BY purchase_window
ORDER BY MIN(FirstPurchaseDaysAfterInstall);
```

**4. Top Spending Age Groups (demographic revenue contribution)**
```sql
SELECT
    CASE
        WHEN Age < 18 THEN '<18'
        WHEN Age BETWEEN 18 AND 24 THEN '18-24'
        WHEN Age BETWEEN 25 AND 34 THEN '25-34'
        WHEN Age BETWEEN 35 AND 44 THEN '35-44'
        WHEN Age BETWEEN 45 AND 59 THEN '45-59'
        ELSE '60+'
    END AS age_group,
    COUNT(*) AS total_users,
    AVG(InAppPurchaseAmount) AS avg_spend,
    SUM(InAppPurchaseAmount) AS total_revenue
FROM gaming_data
GROUP BY age_group
ORDER BY total_revenue DESC;
```

**5. Payment Method Breakdown (preference and spend by method)**
```sql
SELECT
    PaymentMethod,
    COUNT(*) AS total_users,
    AVG(InAppPurchaseAmount) AS avg_spend,
    SUM(InAppPurchaseAmount) AS total_revenue
FROM gaming_data
GROUP BY PaymentMethod
ORDER BY avg_spend DESC;
```

---

## Conclusion

Analysis of 2,669 user records reveals clear patterns in gaming revenue. The 35–59 demographic is the dominant revenue generator, spending 1.8× more than younger segments. iOS users show meaningfully higher ARPU than Android despite lower volume. Battle Royale, Racing, and Strategy genres drive the highest per-user spend, while payment method data shows Debit Card and PayPal users are the most valuable.

The critical conversion window is the first 15 days post-install — nearly half of all paying users make their first purchase within this period. Product and marketing teams should align onboarding experiences, early offers, and genre-specific incentives around this window.

The regression-based revenue driver analysis confirms that demographic factors (age group, device) and game genre are the strongest predictors of user spend — more so than raw session count or session length. This suggests monetization strategy should be guided by user segment and genre affinity, not engagement depth alone.

---

## Getting Started

```bash
git clone https://github.com/yokunal/Gaming-Business-Insights.git
cd Gaming-Business-Insights
pip install -r requirements.txt
```

Open `main.ipynb` in Jupyter Notebook to follow the full analysis step-by-step.

---

## License

This project is MIT licensed.

## 📫 Contact

For questions or collaboration, contact: jhakunal471@gmail.com