import pandas as pd
import time

data = {
    "city": ["Kyiv", "Kyiv", "Lviv", "Lviv", "Odesa", "Odesa", "Kyiv", "Lviv"],
    "product": ["Phone", "Laptop", "Phone", "Laptop", "Phone", "Laptop", "Mouse", "Mouse"],
    "month": ["January", "January", "January", "January", "February", "February", "February", "February"],
    "sales": [12000, 30000, 15000, 28000, 14000, 32000, 5000, 6000]
}

df = pd.DataFrame(data)

print("Початковий DataFrame:")
print(df)

df_multi = df.set_index(["city", "product"])

print("\nDataFrame з MultiIndex:")
print(df_multi)

start_time = time.time()
result_loc = df_multi.loc["Kyiv"]
loc_time = time.time() - start_time

print("\nВибірка через loc для міста Kyiv:")
print(result_loc)

start_time = time.time()
result_xs = df_multi.xs("Kyiv", level="city")
xs_time = time.time() - start_time

print("\nВибірка через xs для міста Kyiv:")
print(result_xs)

print("\nЧас виконання:")
print("loc:", loc_time)
print("xs:", xs_time)

if xs_time < loc_time:
    print("\nМетод xs спрацював швидше.")
else:
    print("\nМетод loc спрацював швидше або різниця дуже мала.")