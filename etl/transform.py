import pandas as pd

def transform(orders, items, customers):
    # Remove duplicates
    orders = orders.drop_duplicates()
    customers = customers.drop_duplicates()

    # Fix date columns
    date_cols = ["order_purchase_timestamp", "order_delivered_customer_date",
                 "order_estimated_delivery_date"]
    for c in date_cols:
        orders[c] = pd.to_datetime(orders[c], errors="coerce")

    # Keep only delivered orders
    orders = orders[orders["order_status"] == "delivered"]

    # Standardise text
    customers["customer_city"] = customers["customer_city"].str.title()
    customers["customer_state"] = customers["customer_state"].str.upper()

    # Order-level revenue
    revenue = items.groupby("order_id").agg(
        total_price=("price", "sum"),
        total_freight=("freight_value", "sum"),
        item_count=("order_item_id", "count")
    ).reset_index()

    # Merge everything
    df = orders.merge(customers, on="customer_id", how="left") \
               .merge(revenue, on="order_id", how="left")

    # New columns
    df["delivery_days"] = (df["order_delivered_customer_date"]
                           - df["order_purchase_timestamp"]).dt.days
    df["is_late"] = (df["order_delivered_customer_date"]
                     > df["order_estimated_delivery_date"]).astype(int)

    # Drop rows with missing key values
    df = df.dropna(subset=["order_delivered_customer_date", "total_price"])
    return df
