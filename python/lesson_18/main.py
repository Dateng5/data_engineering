import pandas as pd

data = {
    "employee_id": [1, 2, 3, 4, 5, 6],
    "name": ["Adam", "Anna", "Jan", "Ewa", "Piotr", "Marta"],
    "department": ["IT", "HR", "IT", "Finance", "IT", "HR"],
    "salary": [8000, 6500, 9000, 7500, 6000, 7000],
    "age": [28, 32, 25, 40, 29, 35]
}

df = pd.DataFrame(data)

# Zadanie 1 – podstawowa analiza
# Wykonaj:
# 1. Wyświetl pierwsze 3 wiersze.
# 2. Wyświetl ostatnie 2 wiersze.
# 3. Wyświetl liczbę wierszy i kolumn.
# 4. Wyświetl nazwy wszystkich kolumn.
# 5. Wyświetl typy danych.
# 6. Wyświetl statystyki opisowe.

print(df.head(3))
print(df.tail(2))
print(df.shape)
print(df.columns)
print(df.dtypes)
print(df.describe())

# Zadanie 2 – wybieranie kolumn
# Wykonaj:
# 1. Wyświetl wyłącznie kolumnę salary.
# 2. Wyświetl kolumny name i department.
# 3. Utwórz nowy DataFrame zawierający employee_id, name i salary.

print(df["salary"])
print(df[["name", "department"]])

new_df = df[["employee_id", "name", "salary"]]
print(new_df)

# Zadanie 3 – filtrowanie
# Wykonaj:
# 1. Znajdź pracowników zarabiających więcej niż 7000.
# 2. Znajdź pracowników z działu IT.
# 3. Znajdź pracowników w wieku powyżej 30 lat.
# 4. Znajdź pracowników z działu IT zarabiających co najmniej 8000.
# 5. Znajdź pracowników z działu HR lub Finance.

df[df["salary"] > 7000]
df[df["department"] == "IT"]
df[df["age"] > 30]
df[(df["department"] == "IT") & (df["salary"] >= 8000)]
df[(df["department"] == "HR") | (df["department"] == "Finance")]

# Zadanie 4 – sortowanie
# Wykonaj:
# 1. Posortuj pracowników według wynagrodzenia rosnąco.
# 2. Posortuj pracowników według wynagrodzenia malejąco.
# 3. Posortuj pracowników według wieku rosnąco, a następnie wynagrodzenia malejąco.

df.sort_values("salary")
df.sort_values("salary", ascending=False)
df.sort_values(
    by=["age", "salary"], 
    ascending=[True, False]
    )