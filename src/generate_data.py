import random
from datetime import datetime, timedelta

import numpy as np
import pandas as pd


MERCHANTS = {
    "Groceries": [
        "Trader Joe's",
        "Albertson's",
        "Walmart",
        "Costco"
    ],
    "Dining": [
        "Chipotle",
        "Starbucks",
        "KFC",
        "Round Table Pizza",
        "Panda express",
        "Panera"
    ],
    "Gas" : [
        "Shell",
        "Arco",
        "76"
    ],
    "Transportation": [
        "Uber",
        "Lyft",
        "BART"
    ],
    "Shopping": [
        "Target",
        "Amazon",
        "Old Navy",
        "Ross",
        "Walmart"
    ],
    "Subscriptions": [
        "Claude",
        "Netflix",
        "Spotify"
    ],
    "Entertainment": [
        "AMC",
        "Apple"
    ],
    "Utilities": [
        "PG&E",
        "AT&T"
    ],
    "Healthcare":
    [
        "CVS",
        "Walgreens"
    ],
    "Travel": [
        "Southwest Airlines",
        "Hilton"
    ],
}

AMOUNT_RANGES = {
    "Groceries": (15, 200),
    "Dining": (5, 80),
    "Gas": (30, 100),
    "Transportation": (5, 60),
    "Shopping": (10, 300),
    "Subscriptions": (5, 30),
    "Entertainment": (10, 150),
    "Utilities": (40, 200),
    "Healthcare": (10, 250),
    "Travel": (50, 800),
}

TRANSACTION_TYPES = {
    "Groceries": ["Purchase"],
    "Dining": ["Purchase"],
    "Gas": ["Purchase"],
    "Transportation": ["Purchase"],
    "Shopping": ["Purchase"],
    "Subscriptions": ["Purchase"],
    "Entertainment": ["Purchase"],
    "Utilities": ["Payment"],
    "Healthcare": ["Purchase"],
    "Travel": ["Purchase"],
}

def generate_transactions(num_transactions = 5000):
    start_date = datetime(2025, 1, 1)
    end_date = datetime(2026, 8, 25)

    categories = list(MERCHANTS.keys())
    transactions = []

    for i in range(num_transactions):
        category = random.choice(categories)
        merchant = random.choice(MERCHANTS[category])

        amount_min, amount_max = AMOUNT_RANGES[category]
        amount = round(
            random.uniform(amount_min, amount_max),
            2
        )

        days_between = (end_date - start_date).days

        transaction_date = start_date + timedelta(days = random.randint(0, days_between))

        transactions.append({
            "transaction_id": i + 1,
            "transaction_date": transaction_date,
            "merchant": merchant,
            "category": category, 
            "amount": amount,
            "payment_method": random.choice([
                "Credit card",
                "Debit card",
            ]),
            "transaction_type": random.choice(TRANSACTION_TYPES[category])
        })
    return pd.DataFrame(transactions)

if __name__ == "__main__":
    df = generate_transactions(5000)
    df.to_csv(
        "data/transactions.csv",
        index = False
    )
    print(f"Generated {len(df)} transactions")
    print(df.head())


