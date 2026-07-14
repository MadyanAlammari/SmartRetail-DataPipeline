from pathlib import Path
import pandas as pd

PROCESSED_PATH = Path("data/processed")
PROCESSED_PATH.mkdir(parents=True, exist_ok=True)


def transform_data(datasets):

    print("\nStarting Data Transformation...\n")

    transformed = {}

    # ==============================
    # Customers
    # ==============================

    customers = datasets["customers"].copy()

    before = len(customers)

    customers = customers.drop_duplicates()

    customers = customers.dropna()

    customers["registration_date"] = pd.to_datetime(
        customers["registration_date"]
    )

    customers.to_csv(
        PROCESSED_PATH / "customers.csv",
        index=False
    )

    print(f"Customers : {before} -> {len(customers)}")

    transformed["customers"] = customers

    # ==============================
    # Products
    # ==============================

    products = datasets["products"].copy()

    before = len(products)

    products = products.drop_duplicates()

    products = products.dropna()

    products = products[products["price"] > 0]

    products.to_csv(
        PROCESSED_PATH / "products.csv",
        index=False
    )

    print(f"Products : {before} -> {len(products)}")

    transformed["products"] = products

    # ==============================
    # Orders
    # ==============================

    orders = datasets["orders"].copy()

    before = len(orders)

    duplicate_count = orders.duplicated().sum()

    orders = orders.drop_duplicates()

    missing_count = orders["customer_id"].isnull().sum()

    orders = orders.dropna(subset=["customer_id"])

    negative_count = (orders["quantity"] <= 0).sum()

    orders = orders[orders["quantity"] > 0]

    orders["customer_id"] = orders["customer_id"].astype(int)

    orders["order_date"] = pd.to_datetime(
        orders["order_date"]
    )

    orders = orders.sort_values("order_date")

    orders.to_csv(
        PROCESSED_PATH / "orders.csv",
        index=False
    )

    print(f"\nOrders Report")
    print("-" * 30)
    print(f"Before Cleaning : {before}")
    print(f"Duplicates Removed : {duplicate_count}")
    print(f"Missing Customers : {missing_count}")
    print(f"Negative Quantity : {negative_count}")
    print(f"After Cleaning : {len(orders)}")

    transformed["orders"] = orders

    # ==============================
    # Returns
    # ==============================

    returns = datasets["returns"].copy()

    before = len(returns)

    returns = returns.drop_duplicates()

    returns = returns.dropna()

    returns.to_csv(
        PROCESSED_PATH / "returns.csv",
        index=False
    )

    print(f"\nReturns : {before} -> {len(returns)}")

    transformed["returns"] = returns

    print("\nTransformation Completed Successfully.\n")

    return transformed