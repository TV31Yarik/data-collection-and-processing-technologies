import pandas as pd

data = {
    "order_id": [1, 2, 3, 4, 5, 3, 6, 7, 8, 5],
    "city": ["Kyiv", "Lviv", "Kyiv", "Odesa", "Lviv", "Kyiv", "Odesa", "Kyiv", "Lviv", "Lviv"],
    "product": ["Phone", "Laptop", "Mouse", "Keyboard", "Phone", "Mouse", "Laptop", "Phone", "Mouse", "Phone"],
    "quantity": [1, 1, 2, 1, 3, 2, 1, 2, 4, 3],
    "price": [12000, 30000, 500, 1500, 12000, 500, 30000, 12000, 500, 12000],
    "discount": [0.1, 0.05, 0, 0.1, 0.15, 0, 0.05, 0.1, 0, 0.15]
}

df = pd.DataFrame(data)

df["total"] = df["quantity"] * df["price"] * (1 - df["discount"])

print("Початкові дані:")
print(df)

revenue_before = df.groupby("city")["total"].sum()

duplicates = df[df.duplicated(subset="order_id", keep=False)]

print("\nДублікати за order_id:")
print(duplicates)

df_clean = df.drop_duplicates(subset="order_id", keep="first")

print("\nДані після видалення дублікатів:")
print(df_clean)

revenue_after = df_clean.groupby("city")["total"].sum()

comparison = pd.DataFrame({
    "Виручка до очищення": revenue_before,
    "Виручка після очищення": revenue_after
})

comparison["Різниця"] = comparison["Виручка до очищення"] - comparison["Виручка після очищення"]

comparison["Зміна у %"] = (
    comparison["Різниця"] / comparison["Виручка до очищення"] * 100
)

print("\nПорівняння виручки по містах:")
print(comparison)