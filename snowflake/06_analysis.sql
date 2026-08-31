-- Spending by category and specific month
SELECT
    category,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount), 2) AS total_spent,
    ROUND(AVG(amount), 2) AS avg_transaction 
FROM TRANSACTIONS WHERE DATE_TRUNC('MONTH', transaction_date) = '2026-04-01'
GROUP BY category
ORDER BY total_spent DESC;

-- Spending by category
SELECT
    category,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount), 2) AS total_spent,
    ROUND(AVG(amount), 2) AS avg_transaction
FROM TRANSACTIONS
GROUP BY category
ORDER BY total_spent DESC;


--Monthly spending
SELECT 
DATE_TRUNC('MONTH', transaction_date) AS month,
ROUND(SUM(amount), 2) AS total_spent,
COUNT(*) AS transactions
FROM TRANSACTIONS
GROUP BY month
ORDER BY month;

-- Top merchants
SELECT
    merchant,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount), 2) AS total_spent
FROM TRANSACTIONS
GROUP BY merchant
ORDER BY total_spent DESC
LIMIT 10;