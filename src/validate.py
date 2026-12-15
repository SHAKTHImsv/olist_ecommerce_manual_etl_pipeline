
from clean import clean_all


def validate_all():

    cleaned_data = clean_all()

    customers = cleaned_data["customers"]
    orders = cleaned_data["orders"]
    order_items = cleaned_data["order_items"]
    order_payments = cleaned_data["order_payments"]
    order_reviews = cleaned_data["order_reviews"]
    products = cleaned_data["products"]
    sellers = cleaned_data["sellers"]
    product_category = cleaned_data["product_category"]

    print("\n========== REFERENTIAL INTEGRITY VALIDATION ==========\n")

    # 1. Orders -> Customers
    invalid_customers = orders[
        ~orders["customer_id"].isin(customers["customer_id"])
    ]
    print("Orders with invalid customer IDs:", len(invalid_customers))

    # 2. Order Items -> Orders
    invalid_orders = order_items[
        ~order_items["order_id"].isin(orders["order_id"])
    ]
    print("Order items with invalid order IDs:", len(invalid_orders))

    # 3. Order Items -> Products
    invalid_products = order_items[
        ~order_items["product_id"].isin(products["product_id"])
    ]
    print("Order items with invalid product IDs:", len(invalid_products))

    # 4. Order Items -> Sellers
    invalid_sellers = order_items[
        ~order_items["seller_id"].isin(sellers["seller_id"])
    ]
    print("Order items with invalid seller IDs:", len(invalid_sellers))

    # 5. Order Payments -> Orders
    invalid_payment_orders = order_payments[
        ~order_payments["order_id"].isin(orders["order_id"])
    ]
    print("Payments with invalid order IDs:", len(invalid_payment_orders))

    # 6. Order Reviews -> Orders
    invalid_review_orders = order_reviews[
        ~order_reviews["order_id"].isin(orders["order_id"])
    ]
    print("Reviews with invalid order IDs:", len(invalid_review_orders))

    # 7. Products -> Product Categories
    # Ignore null category values because they are allowed in the source data.
    valid_categories = product_category["product_category_name"]

    invalid_categories = products[
        products["product_category_name"].notna()
        & ~products["product_category_name"].isin(valid_categories)
    ]

    print("Products with invalid category names:", len(invalid_categories))

    print("\nUnmatched product categories:")

    print(
    invalid_categories["product_category_name"]
    .value_counts()
    )

    print("\n========== VALIDATION COMPLETED ==========")


if __name__ == "__main__":
    validate_all()
