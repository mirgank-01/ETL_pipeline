import pandas as pd

def extract():
    orders = pd.read_csv("data/raw/olist_orders_dataset.csv")
    items = pd.read_csv("data/raw/olist_order_items_dataset.csv")
    customers = pd.read_csv("data/raw/olist_customers_dataset.csv")
    return orders, items, customers 
