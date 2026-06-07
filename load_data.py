import pandas as pd
from sqlalchemy import create_engine
from datetime import datetime, timedelta
import random
import os

os.makedirs("data", exist_ok=True)

#kategorie i statusy przykładowych transakcji
categories = ["books", "electronics", "clothes", "beauty", "sport", "food"]
statuses = ["paid", "paid", "paid", "cancelled", "pending"]

#przykładowe dane
data = []
start_date = datetime(2026, 5, 1, 10, 0, 0)

for i in range(100):
    event_time = start_date + timedelta(hours=random.randint(0, 240))
    user_id = f"u{random.randint(1, 20):03d}"
    category = random.choice(categories)
    amount = round(random.uniform(10, 500), 2)
    status = random.choice(statuses)

    data.append({
        "event_time": event_time,
        "user_id": user_id,
        "category": category,
        "amount": amount,
        "status": status
    })

df = pd.DataFrame(data)
df.to_csv("data/transactions.csv", index=False)

print("Utworzono plik data/transactions.csv")
print(df.head())

#połączenie z bazą PostgreSQL uruchomioną w Dockerze
engine = create_engine("postgresql+psycopg2://bi:bi@localhost:5432/ntpd")

#załadowanie danych do tabeli transactions
df.to_sql("transactions", engine, if_exists="replace", index=False)

print("Załadowano dane do tabeli transactions")
print("Liczba załadowanych wierszy:", len(df))