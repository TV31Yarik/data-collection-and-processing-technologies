import pandas as pd
import sqlite3
import json


csv_data = pd.DataFrame({
    "customer_id": [1, 2, 3, 4],
    "name": ["Ivan", "Petro", "Oleh", "Anna"],
    "city": [" Kyiv ", "lviv", "ODESA", "Kyiv"]
})

csv_data.to_csv("customers.csv", index=False)

orders_data = [
    {"order_id": 101, "customer_id": 1, "product": "Laptop", "quantity": 1},
    {"order_id": 102, "customer_id": 2, "product": "Phone", "quantity": 2},
    {"order_id": 103, "customer_id": 3, "product": "Mouse", "quantity": 3},
    {"order_id": 104, "customer_id": 4, "product": "Keyboard", "quantity": 1}
]

with open("orders.json", "w") as file:
    json.dump(orders_data, file)


connection = sqlite3.connect("products.db")

products_data = pd.DataFrame({
    "product": ["Laptop", "Phone", "Mouse", "Keyboard"],
    "price": [30000, 15000, 500, 1200]
})

products_data.to_sql("products", connection, if_exists="replace", index=False)

connection.close()

customers = pd.read_csv("customers.csv")

with open("orders.json", "r") as file:
    orders = pd.DataFrame(json.load(file))

connection = sqlite3.connect("products.db")
products = pd.read_sql("SELECT * FROM products", connection)
connection.close()

print("Дані з CSV:")
print(customers)

print("\nДані з JSON:")
print(orders)

print("\nДані з SQL:")
print(products)

customers["city"] = customers["city"].str.strip().str.title()

orders["product"] = orders["product"].str.strip().str.title()
products["product"] = products["product"].str.strip().str.title()

customers = customers.drop_duplicates()
orders = orders.drop_duplicates()
products = products.drop_duplicates()

merged_data = pd.merge(customers, orders, on="customer_id", how="inner")

merged_data = pd.merge(merged_data, products, on="product", how="inner")

merged_data["total"] = merged_data["quantity"] * merged_data["price"]

print("\nОб'єднаний DataFrame:")
print(merged_data)

merged_data.to_csv("merged_data.csv", index=False)

print("\nРезультат збережено у файл merged_data.csv")