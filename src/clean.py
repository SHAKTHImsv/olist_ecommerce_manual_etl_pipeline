
import pandas as pd
import extract


# --------------------------------------------------
# Helper function: ZIP code formatting
# --------------------------------------------------

def format_zip_code(series):
    return series.astype("string").str.zfill(5)


# --------------------------------------------------
# 1. Customers
# --------------------------------------------------

def clean_customers(customers):

    customers = customers.copy()

    customers["customer_zip_code_prefix"] = format_zip_code(
        customers["customer_zip_code_prefix"]
    )

    print("\nCUSTOMERS")
    print("Shape:", customers.shape)
    print("Duplicate customer IDs:",
          customers["customer_id"].duplicated().sum())
    print("Missing values:\n", customers.isna().sum())

    return customers


# --------------------------------------------------
# 2. Geolocation
# --------------------------------------------------

def clean_geolocation(geolocation):

    geolocation = geolocation.copy()

    geolocation["geolocation_zip_code_prefix"] = format_zip_code(
        geolocation["geolocation_zip_code_prefix"]
    )

    # Remove only complete duplicate records
    geolocation = geolocation.drop_duplicates()

    # Group by ZIP code prefix
    loc_group = geolocation.groupby("geolocation_zip_code_prefix")

    # Average latitude and longitude
    geo_coordinates = loc_group.agg({
        "geolocation_lat": "mean",
        "geolocation_lng": "mean"
    }).reset_index()

    # Select the most common city and state
    def get_mode(series):
        modes = series.mode()
        return modes.iloc[0] if not modes.empty else pd.NA

    geo_location = loc_group.agg({
        "geolocation_city": get_mode,
        "geolocation_state": get_mode
    }).reset_index()

    # Combine coordinates and location details
    geo_agg = geo_coordinates.merge(
        geo_location,
        on="geolocation_zip_code_prefix",
        validate="one_to_one"
    )

    print("\nGEOLOCATION")
    print("Original cleaned shape:", geolocation.shape)
    print("Aggregated shape:", geo_agg.shape)
    print("Duplicate ZIP prefixes:",
          geo_agg["geolocation_zip_code_prefix"].duplicated().sum())
    print("Missing values:\n", geo_agg.isna().sum())

    return geo_agg


# --------------------------------------------------
# 3. Order Items
# --------------------------------------------------

def clean_order_items(order_items):

    order_items = order_items.copy()

    order_items["shipping_limit_date"] = pd.to_datetime(
        order_items["shipping_limit_date"]
    )

    # Validate composite primary key
    duplicates = (
        order_items.groupby(["order_id", "order_item_id"])
        .size()
    )

    duplicates = duplicates[duplicates > 1]

    # Check invalid prices and freight
    invalid_prices = order_items[
        order_items["price"] < 0
    ]

    invalid_freight = order_items[
        order_items["freight_value"] < 0
    ]

    print("\nORDER ITEMS")
    print("Shape:", order_items.shape)
    print("Complete duplicates:", order_items.duplicated().sum())
    print("Duplicate composite keys:", len(duplicates))
    print("Negative prices:", len(invalid_prices))
    print("Negative freight:", len(invalid_freight))
    print("Zero freight:",
          (order_items["freight_value"] == 0).sum())
    print("Missing values:\n", order_items.isna().sum())

    return order_items


# --------------------------------------------------
# 4. Order Payments
# --------------------------------------------------

def clean_order_payments(order_payments):

    order_payments = order_payments.copy()

    # Validate composite primary key
    duplicates = (
        order_payments.groupby(["order_id", "payment_sequential"])
        .size()
    )

    duplicates = duplicates[duplicates > 1]

    invalid_payments = order_payments[
        order_payments["payment_value"] < 0
    ]

    zero_payments = order_payments[
        order_payments["payment_value"] == 0
    ]

    print("\nORDER PAYMENTS")
    print("Shape:", order_payments.shape)
    print("Complete duplicates:", order_payments.duplicated().sum())
    print("Duplicate composite keys:", len(duplicates))
    print("Negative payments:", len(invalid_payments))
    print("Zero payments:", len(zero_payments))
    print("Missing values:\n", order_payments.isna().sum())

    return order_payments


# --------------------------------------------------
# 5. Order Reviews
# --------------------------------------------------

def clean_order_reviews(order_reviews):

    order_reviews = order_reviews.copy()

    # Convert review timestamps
    order_reviews["review_creation_date"] = pd.to_datetime(
        order_reviews["review_creation_date"]
    )

    order_reviews["review_answer_timestamp"] = pd.to_datetime(
        order_reviews["review_answer_timestamp"]
    )

    # Validate composite key
    duplicates = (
        order_reviews.groupby(["review_id", "order_id"])
        .size()
    )

    duplicates = duplicates[duplicates > 1]

    # Validate review scores
    invalid_scores = order_reviews[
        ~order_reviews["review_score"].between(1, 5)
    ]

    print("\nORDER REVIEWS")
    print("Shape:", order_reviews.shape)
    print("Complete duplicates:", order_reviews.duplicated().sum())
    print("Duplicate composite keys:", len(duplicates))
    print("Invalid review scores:", len(invalid_scores))
    print("Missing values:\n", order_reviews.isna().sum())

    return order_reviews


# --------------------------------------------------
# 6. Orders
# --------------------------------------------------

def clean_orders(orders):

    orders = orders.copy()

    date_columns = [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]

    for column in date_columns:
        orders[column] = pd.to_datetime(orders[column])

    print("\nORDERS")
    print("Shape:", orders.shape)
    print("Duplicate order IDs:",
          orders["order_id"].duplicated().sum())
    print("Complete duplicates:", orders.duplicated().sum())
    print("Data types:\n", orders.dtypes)
    print("Missing values:\n", orders.isna().sum())

    return orders


# --------------------------------------------------
# 7. Products
# --------------------------------------------------

def clean_products(products):

    products = products.copy()

    print("\nPRODUCTS")
    print("Shape:", products.shape)
    print("Duplicate product IDs:",
          products["product_id"].duplicated().sum())
    print("Missing values:\n", products.isna().sum())

    # Preserve missing product information.
    # Do not fill or delete values without investigation.

    missing_category = products[
        products["product_category_name"].isna()
    ]

    missing_measurements = products[
        products["product_weight_g"].isna()
    ]

    print("Products with missing category:",
          len(missing_category))

    print("Products with missing weight:",
          len(missing_measurements))

    return products


# --------------------------------------------------
# 8. Sellers
# --------------------------------------------------

def clean_sellers(sellers):

    sellers = sellers.copy()

    sellers["seller_zip_code_prefix"] = format_zip_code(
        sellers["seller_zip_code_prefix"]
    )

    print("\nSELLERS")
    print("Shape:", sellers.shape)
    print("Duplicate seller IDs:",
          sellers["seller_id"].duplicated().sum())
    print("Complete duplicates:", sellers.duplicated().sum())
    print("Missing values:\n", sellers.isna().sum())

    return sellers


# --------------------------------------------------
# 9. Product Category Translation
# --------------------------------------------------

def clean_product_category(category):

    category = category.copy()

    print("\nPRODUCT CATEGORY")
    print("Shape:", category.shape)
    print("Duplicate category names:",
          category["product_category_name"].duplicated().sum())
    print("Missing values:\n", category.isna().sum())
    print("Unique categories:",
          category["product_category_name"].nunique())

    return category


# --------------------------------------------------
# Main execution
# --------------------------------------------------

def clean_all():

    # Extract all datasets once
    datasets = extract.extract_files()

    # Clean all datasets
    cleaned_data = {
        "customers": clean_customers(datasets["customers"]),
        "geolocation": clean_geolocation(datasets["geolocation"]),
        "order_items": clean_order_items(datasets["order_items"]),
        "order_payments": clean_order_payments(datasets["order_payments"]),
        "order_reviews": clean_order_reviews(datasets["order_reviews"]),
        "orders": clean_orders(datasets["orders"]),
        "products": clean_products(datasets["products"]),
        "sellers": clean_sellers(datasets["sellers"]),
        "product_category": clean_product_category(
            datasets["product_category"]
        )
    }

    print("\nALL DATASETS CLEANED SUCCESSFULLY")

    return cleaned_data


if __name__ == "__main__":

    cleaned_data = clean_all()
