
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, URL


# -----------------------------------
# 1. PostgreSQL connection
# -----------------------------------

DB_USER = "postgres"
DB_PASSWORD = "Shakthivishwa"
DB_HOST = "localhost"
DB_PORT = 5432
DB_NAME = "olist_dw"

connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME
)

engine = create_engine(connection_url)


# -----------------------------------
# 2. Processed CSV folder
# -----------------------------------

data_folder = Path("../data/processed")


# -----------------------------------
# 3. Read all datasets
# -----------------------------------

datasets = {
    "customers": pd.read_csv(data_folder / "customers.csv"),
    "geolocation": pd.read_csv(data_folder / "geolocation.csv"),
    "sellers": pd.read_csv(data_folder / "sellers.csv"),
    "product_category": pd.read_csv(data_folder / "product_category.csv"),
    "products": pd.read_csv(data_folder / "products.csv"),
    "orders": pd.read_csv(data_folder / "orders.csv"),
    "order_items": pd.read_csv(data_folder / "order_items.csv"),
    "order_payments": pd.read_csv(data_folder / "order_payments.csv"),
    "order_reviews": pd.read_csv(data_folder / "order_reviews.csv")
}


# -----------------------------------
# 4. Convert timestamp columns
# -----------------------------------

order_date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for column in order_date_columns:
    datasets["orders"][column] = pd.to_datetime(
        datasets["orders"][column],
        errors="coerce"
    )

datasets["order_items"]["shipping_limit_date"] = pd.to_datetime(
    datasets["order_items"]["shipping_limit_date"],
    errors="coerce"
)

review_date_columns = [
    "review_creation_date",
    "review_answer_timestamp"
]

for column in review_date_columns:
    datasets["order_reviews"][column] = pd.to_datetime(
        datasets["order_reviews"][column],
        errors="coerce"
    )


# -----------------------------------
# 5. Add unmatched product categories
# -----------------------------------

categories = datasets["product_category"]
products = datasets["products"]

existing_categories = set(
    categories["product_category_name"].dropna()
)

product_categories = set(
    products["product_category_name"].dropna()
)

missing_categories = product_categories - existing_categories

if missing_categories:

    additional_categories = pd.DataFrame({
        "product_category_name": sorted(missing_categories),
        "product_category_name_english": [None] * len(missing_categories)
    })

    datasets["product_category"] = pd.concat(
        [categories, additional_categories],
        ignore_index=True
    )

    print("Additional categories:", sorted(missing_categories))


# -----------------------------------
# 6. Load datasets into PostgreSQL
# -----------------------------------

load_order = [
    "customers",
    "geolocation",
    "sellers",
    "product_category",
    "products",
    "orders",
    "order_items",
    "order_payments",
    "order_reviews"
]

try:
    print("\n========== POSTGRESQL DATA LOADING ==========\n")

    for table_name in load_order:

        dataframe = datasets[table_name]

        dataframe.to_sql(
            name=table_name,
            con=engine,
            if_exists="append",
            index=False,
            chunksize=1000,
            method="multi"
        )

        print(
            f"{table_name}: {len(dataframe)} records loaded"
        )

    print("\nALL DATASETS LOADED SUCCESSFULLY!")

except Exception as error:
    print("\nDATA LOADING FAILED!")
    print(error)

finally:
    engine.dispose()
