-- =============================================================
-- Project  : Gaming Business Insights
-- Author   : Kunal Jha
-- Purpose  : Business intelligence queries for gaming user
--            revenue, engagement, and segmentation analysis
-- Note     : Assumes table name 'gaming_users' loaded from
--            the cleaned dataset
-- =============================================================

-- Business Question: What is the Average Revenue Per User (ARPU) by device?
-- Expected Output  : device, avg_spend, user_count — shows which platform monetizes best
SELECT
    device,
    ROUND(AVG(inapp_purchase_amount)::numeric, 2) AS avg_spend,
    COUNT(*) AS user_count
FROM gaming_users
GROUP BY device
ORDER BY avg_spend DESC;


-- Business Question: Which game genres generate the highest total and average revenue?
-- Expected Output  : game_genre, total_revenue, avg_spend, user_count
SELECT
    game_genre,
    ROUND(SUM(inapp_purchase_amount)::numeric, 2)  AS total_revenue,
    ROUND(AVG(inapp_purchase_amount)::numeric, 2)  AS avg_spend,
    COUNT(*)                                        AS user_count
FROM gaming_users
GROUP BY game_genre
ORDER BY total_revenue DESC;


-- Business Question: How does time-to-first-purchase vary by genre?
-- Expected Output  : game_genre, avg_days — shorter = faster monetization
SELECT
    game_genre,
    ROUND(AVG(days_to_first_purchase)::numeric, 1) AS avg_days_to_first_purchase,
    COUNT(*) AS user_count
FROM gaming_users
WHERE days_to_first_purchase IS NOT NULL
GROUP BY game_genre
ORDER BY avg_days_to_first_purchase ASC;


-- Business Question: Which age groups have the highest spend and engagement?
-- Expected Output  : age_group, avg_spend, avg_sessions, user_count
SELECT
    CASE
        WHEN age < 18             THEN '<18'
        WHEN age BETWEEN 18 AND 24 THEN '18-24'
        WHEN age BETWEEN 25 AND 34 THEN '25-34'
        WHEN age BETWEEN 35 AND 44 THEN '35-44'
        WHEN age BETWEEN 45 AND 59 THEN '45-59'
        ELSE '60+'
    END AS age_group,
    ROUND(AVG(inapp_purchase_amount)::numeric, 2) AS avg_spend,
    ROUND(AVG(session_count)::numeric, 1)         AS avg_sessions,
    COUNT(*)                                       AS user_count
FROM gaming_users
GROUP BY age_group
ORDER BY avg_spend DESC;


-- Business Question: What is the revenue breakdown by payment method?
-- Expected Output  : payment_method, total_revenue, avg_spend, pct_of_total
WITH totals AS (
    SELECT SUM(inapp_purchase_amount) AS grand_total FROM gaming_users
)
SELECT
    g.payment_method,
    ROUND(SUM(g.inapp_purchase_amount)::numeric, 2)                          AS total_revenue,
    ROUND(AVG(g.inapp_purchase_amount)::numeric, 2)                          AS avg_spend,
    ROUND(100.0 * SUM(g.inapp_purchase_amount) / t.grand_total, 2)           AS pct_of_total
FROM gaming_users g, totals t
GROUP BY g.payment_method, t.grand_total
ORDER BY total_revenue DESC;


-- Business Question: How do spend tiers differ by device and genre? (segmentation)
-- Expected Output  : spend_tier, device, game_genre, user_count
SELECT
    NTILE(4) OVER (ORDER BY inapp_purchase_amount) AS spend_quartile,
    device,
    game_genre,
    COUNT(*) AS user_count
FROM gaming_users
GROUP BY spend_quartile, device, game_genre
ORDER BY spend_quartile DESC, user_count DESC;