import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.linear_model import BayesianRidge, LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

np.random.seed(42)

days = 200

temperature = np.random.normal(10, 8, days)
humidity = np.random.normal(60, 15, days)
wind_speed = np.random.normal(5, 2, days)

energy_consumption = (
    300
    - 6 * temperature
    + 1.5 * humidity
    + 4 * wind_speed
    + np.random.normal(0, 20, days)
)

df = pd.DataFrame({
    "temperature": temperature,
    "humidity": humidity,
    "wind_speed": wind_speed,
    "energy_consumption": energy_consumption
})

print("Перші 5 рядків даних:")
print(df.head())

X = df[["temperature", "humidity", "wind_speed"]]
y = df["energy_consumption"]

linear_model = LinearRegression()
linear_model.fit(X, y)
linear_pred = linear_model.predict(X)

bayesian_model = BayesianRidge()
bayesian_model.fit(X, y)
bayesian_pred = bayesian_model.predict(X)

linear_mae = mean_absolute_error(y, linear_pred)
bayesian_mae = mean_absolute_error(y, bayesian_pred)

linear_rmse = np.sqrt(mean_squared_error(y, linear_pred))
bayesian_rmse = np.sqrt(mean_squared_error(y, bayesian_pred))

linear_r2 = r2_score(y, linear_pred)
bayesian_r2 = r2_score(y, bayesian_pred)

print("\nРезультати класичної лінійної регресії:")
print("MAE:", linear_mae)
print("RMSE:", linear_rmse)
print("R2:", linear_r2)

print("\nРезультати байєсівської регресії:")
print("MAE:", bayesian_mae)
print("RMSE:", bayesian_rmse)
print("R2:", bayesian_r2)

print("\nКоефіцієнти лінійної регресії:")
print(linear_model.coef_)

print("\nКоефіцієнти байєсівської регресії:")
print(bayesian_model.coef_)

plt.figure(figsize=(8, 5))
plt.scatter(df["temperature"], y, label="Реальні дані")
plt.xlabel("Температура")
plt.ylabel("Енергоспоживання")
plt.title("Залежність енергоспоживання від температури")
plt.legend()
plt.grid(True)
plt.show()

plt.figure(figsize=(10, 5))
plt.plot(y.values, label="Реальні значення")
plt.plot(linear_pred, label="Лінійна регресія")
plt.plot(bayesian_pred, label="Байєсівська регресія")
plt.xlabel("Номер спостереження")
plt.ylabel("Енергоспоживання")
plt.title("Порівняння реальних і прогнозованих значень")
plt.legend()
plt.grid(True)
plt.show()

models = ["Linear Regression", "Bayesian Regression"]
mae_values = [linear_mae, bayesian_mae]
rmse_values = [linear_rmse, bayesian_rmse]

x = np.arange(len(models))
width = 0.35

plt.figure(figsize=(8, 5))
plt.bar(x - width / 2, mae_values, width, label="MAE")
plt.bar(x + width / 2, rmse_values, width, label="RMSE")
plt.xticks(x, models)
plt.ylabel("Помилка")
plt.title("Порівняння помилок моделей")
plt.legend()
plt.grid(True)
plt.show()