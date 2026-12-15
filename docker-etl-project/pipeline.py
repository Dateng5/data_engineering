
import pandas as pd
from sqlalchemy import create_engine, MetaData, Table
from sqlalchemy.dialects.postgresql import insert
import os

# 1. Extract – odczyt danych z CSV
df = pd.read_csv("data/customers.csv")

print("Dane źródłowe:")
print(df)

# 2. Transform – przekształcenie danych
df["name"] = df["name"].str.strip()
df["city"] = df["city"].str.upper()

print("\nDane po transformacji:")
print(df)

# 3. Load – połączenie z PostgreSQL
engine = create_engine(
    f"postgresql+psycopg://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@"
    f"{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
)

metadata = MetaData()

customers = Table(
    "customers",
    metadata,
    autoload_with=engine
)

records = df.to_dict(orient="records")

stmt = insert(customers).values(records)

stmt = stmt.on_conflict_do_nothing(
    index_elements=["customer_id"]
)

with engine.begin() as connection:
    connection.execute(stmt)
