CREATE TABLE IF NOT EXISTS TRANSACTIONS (
    transaction_id INTEGER,
    transaction_date DATE,
    merchant VARCHAR,
    category VARCHAR,
    amount DECIMAL(10,2),
    payment_method VARCHAR,
    transaction_type VARCHAR
);