SELECT COUNT(*) AS churned_customers
FROM customers
WHERE churn_date IS NOT NULL;