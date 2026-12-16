import random
from pathlib import Path

import pandas as pd
from faker import Faker

# =====================================================
# Configuration
# =====================================================

fake = Faker()

random.seed(42)
Faker.seed(42)

from src.config import RAW_DATA_PATH as RAW_PATH
RAW_PATH.mkdir(parents=True, exist_ok=True)

CITIES = [
    "Jeddah",
    "Riyadh",
    "Makkah",
    "Madinah",
    "Dammam",
    "Khobar",
    "Taif",
    "Abha",
    "Tabuk",
    "Jazan"
]

CATEGORIES = [
    "Laptop",
    "Phone",
    "Tablet",
    "Accessory",
    "Monitor"
]

PRODUCTS = {
    "Laptop": [
        "MacBook Air",
        "Dell XPS",
        "HP Spectre",
        "Lenovo ThinkPad",
        "ASUS Zenbook"
    ],
    "Phone": [
        "iPhone 15",
        "Galaxy S24",
        "Pixel 8",
        "Honor 200",
        "Xiaomi 14"
    ],
    "Tablet": [
        "iPad Air",
        "Galaxy Tab S9",
        "Huawei MatePad",
        "Lenovo Tab"
    ],
    "Accessory": [
        "Keyboard",
        "Mouse",
        "Headset",
        "Power Bank",
        "Charger"
    ],
    "Monitor": [
        "LG UltraWide",
        "Dell 27",
        "Samsung Odyssey",
        "ASUS ProArt"
    ]
}

RETURN_REASONS = [
    "Damaged",
    "Wrong Item",
    "Customer Changed Mind",
    "Late Delivery",
    "Defective Product"
]

# =====================================================
# Customers
# =====================================================

def generate_customers(num_customers=1000):

    customers = []

    for customer_id in range(1, num_customers + 1):

        customers.append({

            "customer_id": customer_id,

            "full_name": fake.name(),

            "email": fake.email(),

            "city": random.choice(CITIES),

            "gender": random.choice(["Male", "Female"]),

            "registration_date": fake.date_between(
                start_date="-3y",
                end_date="today"
            )

        })

    customers_df = pd.DataFrame(customers)

    customers_df.to_csv(
        RAW_PATH / "customers.csv",
        index=False
    )

    print(f"Generated {len(customers_df)} customers.")

# =====================================================
# Products
# =====================================================

def generate_products():

    products = []

    product_id = 1

    for category in PRODUCTS:

        for product in PRODUCTS[category]:

            products.append({

                "product_id": product_id,

                "product_name": product,

                "category": category,

                "price": random.randint(50,7000)

            })

            product_id += 1

    products_df = pd.DataFrame(products)

    products_df.to_csv(
        RAW_PATH / "products.csv",
        index=False
    )

    print(f"Generated {len(products_df)} products.")

# =====================================================
# Orders
# =====================================================

def generate_orders(num_orders=5000):

    orders = []

    for order_id in range(1, num_orders + 1):

        customer_id = random.randint(1, 1000)
        product_id = random.randint(1, 23)

        quantity = random.randint(1, 5)

        order_date = fake.date_between(
            start_date="-2y",
            end_date="today"
        )

        orders.append({

            "order_id": order_id,

            "customer_id": customer_id,

            "product_id": product_id,

            "quantity": quantity,

            "order_date": order_date

        })

    orders_df = pd.DataFrame(orders)

    # =====================================================
    # Add Data Quality Issues (Intentional)
    # =====================================================

    # Duplicate rows
    duplicates = orders_df.sample(50, random_state=42)
    orders_df = pd.concat([orders_df, duplicates], ignore_index=True)

    # Missing values
    missing_rows = random.sample(range(len(orders_df)), 40)
    orders_df.loc[missing_rows, "customer_id"] = None

    # Invalid quantity
    invalid_rows = random.sample(range(len(orders_df)), 20)
    orders_df.loc[invalid_rows, "quantity"] = -1

    orders_df.to_csv(
        RAW_PATH / "orders.csv",
        index=False
    )

    print(f"Generated {len(orders_df)} orders.")


# =====================================================
# Returns
# =====================================================

def generate_returns(num_returns=300):

    returns = []

    selected_orders = random.sample(
        range(1, 5001),
        num_returns
    )

    return_id = 1

    for order_id in selected_orders:

        returns.append({

            "return_id": return_id,

            "order_id": order_id,

            "reason": random.choice(RETURN_REASONS)

        })

        return_id += 1

    returns_df = pd.DataFrame(returns)

    returns_df.to_csv(
        RAW_PATH / "returns.csv",
        index=False
    )

    print(f"Generated {len(returns_df)} returns.")


# =====================================================
# Main
# =====================================================

def main():

    print("=" * 50)
    print("Generating Smart Retail Dataset...")
    print("=" * 50)

    generate_customers()
    generate_products()
    generate_orders()
    generate_returns()

    print()
    print("=" * 50)
    print("Dataset generated successfully!")
    print("=" * 50)

    print(f"Location: {RAW_PATH.resolve()}")


if __name__ == "__main__":
    main()
