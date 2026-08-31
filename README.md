# Personal Spending Analytics Pipeline

A cloud-based data analytics project that generates synthetic bank transaction data, stores it in Amazon S3, loads it into Snowflake, and uses SQL to analyze spending patterns.

## Overview

This project demonstrates an end-to-end data pipeline using Python, AWS S3, and Snowflake.

The pipeline takes synthetic bank transaction data through the following process:

Python
   ↓
Synthetic Transaction Data
   ↓
AWS S3
   ↓
Snowflake Storage Integration
   ↓
Snowflake External Stage
   ↓
Snowflake Table
   ↓
SQL Analysis
   ↓
Spending Insights

# Features

Generated 5,000+ synthetic bank transactions using Python
Created realistic merchants, categories, transaction amounts, and payment methods
Stored transaction data in Amazon S3
Connected Snowflake to S3 using a Snowflake Storage Integration
Created an external Snowflake Stage for the S3 data
Loaded CSV data from S3 into Snowflake using COPY INTO
Queried and analyzed spending data using SQL
Analyzed spending by:
Category
Month
Merchant
Transaction count
Average transaction amount
Total spending

# Technologies
Python — Synthetic data generation
Pandas — Data manipulation and CSV generation
AWS S3 — Cloud object storage
AWS IAM — Access control and role management
Snowflake — Cloud data warehouse
Snowflake SQL — Data analysis
Boto3 — AWS SDK for Python

# Data

The dataset contains synthetic financial transactions and does not contain real financial information.

Each transaction contains:

Column	          Description
transaction_id	 Unique transaction identifier
transaction_date Date of the transaction
merchant	     Merchant where the transaction occurred
category	     Spending category
amount	         Transaction amount
payment_method	 Credit or debit card
transaction_type Type of transaction

# Snowflake Architecture

The Snowflake portion of the project uses a database, schema, external stage, storage integration, and transaction table.

SPENDING_DB
│
└── ANALYTICS
    │
    └── TRANSACTIONS
Storage Integration

The Snowflake Storage Integration provides a secure connection between Snowflake and Amazon S3 through an AWS IAM role.

Snowflake
    ↓
Storage Integration
    ↓
AWS IAM Role
    ↓
Amazon S3
External Stage

The external stage defines the S3 location containing the transaction files and uses the storage integration for authentication.

transactions_stage
        ↓
s3://bucket/cleaned/
Data Loading

Data is loaded from the S3 stage into the Snowflake table using:

COPY INTO TRANSACTIONS
FROM @transactions_stage;

# Example Analysis

- Spending by Category
SELECT
    category,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount), 2) AS total_spent,
    ROUND(AVG(amount), 2) AS avg_transaction
FROM TRANSACTIONS
GROUP BY category
ORDER BY total_spent DESC;

- Monthly Spending

SELECT
    DATE_TRUNC('MONTH', transaction_date) AS month,
    ROUND(SUM(amount), 2) AS total_spent,
    COUNT(*) AS transactions
FROM TRANSACTIONS
GROUP BY month
ORDER BY month;

The analysis focuses on questions such as:

Which categories account for the most spending?
How does spending change from month to month?
Which merchants receive the most spending?
What is the average transaction amount by category?
Which categories have the highest number of transactions?
How does transaction behavior vary over time?

# Setup

1. Generate the data

Run the Python data generation script:

python src/generate_data.py

This generates a synthetic transaction CSV.

2. Upload the data to S3

Upload the generated CSV to an Amazon S3 bucket.

The project uses AWS IAM permissions to allow the application to interact with S3.

3. Configure Snowflake

Create the database and schema:

CREATE DATABASE SPENDING_DB;

CREATE SCHEMA SPENDING_DB.ANALYTICS;

Create the TRANSACTIONS table and configure the Snowflake Storage Integration and external stage.

4. Load the data

Run:

COPY INTO TRANSACTIONS
FROM @transactions_stage;

Verify the data:

SELECT COUNT(*)
FROM TRANSACTIONS;
Security

This project uses AWS IAM roles and Snowflake Storage Integrations rather than storing permanent AWS credentials inside Snowflake.

Sensitive credentials should never be committed to GitHub.

The following should be excluded from version control:

.env
AWS access keys
AWS secret access keys
Snowflake passwords
Private keys
API keys

The transaction data used in this project is entirely synthetic.

What I Learned

Through this project, I practiced:

Generating and structuring synthetic datasets with Python
Working with Amazon S3
Understanding AWS IAM users and roles
Configuring Snowflake Storage Integrations
Creating Snowflake external stages
Loading external data into Snowflake
Writing SQL for exploratory data analysis
Aggregating and analyzing data across categories and time periods
Building an end-to-end cloud data pipeline
Future Improvements
Build an interactive spending dashboard
Add automated data ingestion
Schedule recurring pipeline runs
Add data quality checks
Transform raw data using dbt
Add additional transaction types such as transfers and refunds
Build spending trend visualizations
Add anomaly detection for unusual transactions