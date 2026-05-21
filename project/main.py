import pandas as pd
import numpy as np

from sklearn.cluster import KMeans
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

np.random.seed(42)

households = pd.DataFrame({
    "daily_consumption": np.random.normal(12, 3, 100),
    "peak_load": np.random.normal(4, 1, 100),
    "night_consumption": np.random.normal(3, 1, 100),
    "weekend_consumption": np.random.normal(14, 3, 100),
    "consumer_type": "household"
})

business = pd.DataFrame({
    "daily_consumption": np.random.normal(55, 10, 100),
    "peak_load": np.random.normal(18, 4, 100),
    "night_consumption": np.random.normal(8, 2, 100),
    "weekend_consumption": np.random.normal(25, 6, 100),
    "consumer_type": "business"
})

df = pd.concat([households, business], ignore_index=True)

numeric_columns = [
    "daily_consumption",
    "peak_load",
    "night_consumption",
    "weekend_consumption"
]

df[numeric_columns] = df[numeric_columns].clip(lower=0)

print("Перші 5 рядків даних:")
print(df.head())

X = df[numeric_columns]

kmeans = KMeans(n_clusters=2, random_state=42, n_init=10)
df["cluster"] = kmeans.fit_predict(X)

print("\nКількість споживачів у кожному кластері:")
print(df["cluster"].value_counts())

y = df["consumer_type"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42
)

model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\nТочність Random Forest:")
print(accuracy)

print("\nЗвіт класифікації:")
print(classification_report(y_test, predictions))



def classify_consumer(daily_consumption, peak_load, night_consumption, weekend_consumption):
    new_data = pd.DataFrame({
        "daily_consumption": [daily_consumption],
        "peak_load": [peak_load],
        "night_consumption": [night_consumption],
        "weekend_consumption": [weekend_consumption]
    })

    consumer_type = model.predict(new_data)[0]
    cluster = kmeans.predict(new_data)[0]

    if consumer_type == "household":
        recommendation = "Рекомендація: побутовий тариф та перенесення частини споживання на нічний час."
    else:
        recommendation = "Рекомендація: бізнес-тариф та оптимізація пікових навантажень."

    return consumer_type, cluster, recommendation



consumer_type, cluster, recommendation = classify_consumer(
    daily_consumption=48,
    peak_load=16,
    night_consumption=7,
    weekend_consumption=22
)

print("\nНовий споживач:")
print("Тип споживача:", consumer_type)
print("Кластер:", cluster)
print(recommendation)

df.to_csv("classified_consumers.csv", index=False)

print("\nРезультат збережено у файл classified_consumers.csv")