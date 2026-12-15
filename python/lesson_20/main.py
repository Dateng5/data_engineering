# Zadania praktyczne
# Utwórz folder lesson_20 i plik main.py.
# Dane testowe
# import pandas as pdimport numpy as npdata = {    "employee_id": [1, 2, 3, 4, 5, 6],    "name": [" Adam ", "ANNA", " jan", "Ewa ", "PIOTR", " marta "],    "department": ["IT", "HR", "IT", "Finance", "HR", "IT"],    "salary": [8000, 6500, 9000, 7500, 7000, 6000],    "bonus_rate": [0.10, 0.05, 0.15, 0.10, 0.05, 0.10]}df = pd.DataFrame(data)

import pandas as pd
import numpy as np

data = {
    "employee_id": [1, 2, 3, 4, 5, 6],
    "name": [" Adam ", "ANNA", " jan", "Ewa ", "PIOTR", " marta "],
    "department": ["IT", "HR", "IT", "Finance", "HR", "IT"],
    "salary": [8000, 6500, 9000, 7500, 7000, 6000],
    "bonus_rate": [0.10, 0.05, 0.15, 0.10, 0.05, 0.10]
}

df = pd.DataFrame(data)


# Zadanie 1 – apply()
# Wykonaj:
# 1. Utwórz funkcję calculate_bonus(salary), która zwraca 10% wynagrodzenia.
# 2. Wykorzystaj apply(), aby utworzyć kolumnę bonus.
# 3. Utwórz kolumnę total_salary, która będzie sumą salary i bonus.

def calculate_bonus(salary):
    return salary * 0.1

df["bonus"] = df["salary"].apply(calculate_bonus)
df["total_salary"] = df["salary"] + df["bonus"]

# Zadanie 2 – map() i replace()
# Wykonaj:
# 1. Utwórz słownik mapujący działy:
#    - IT → Technology
#    - HR → Human Resources
#    - Finance → Financial Department
# 2. Wykorzystaj map() do utworzenia nowej kolumny department_name.
# 3. W oryginalnej kolumnie department zamień "Finance" na "FIN" za pomocą replace().

department_mapping = {
    "IT": "Technology",
    "HR": "Human Resources",
    "Finance": "Financial Department"
}

df["department_name"] = df["department"].map(department_mapping)
df["department"] = df["department"].replace({
    "Finance": "FIN"
})

# Zadanie 3 – operacje tekstowe
# Wykonaj:
# 1. Usuń niepotrzebne spacje z kolumny name.
# 2. Zamień wszystkie imiona na zapis z pierwszą wielką literą.
# 3. Znajdź pracowników, których imię zawiera literę "a" (niezależnie od wielkości liter).

df["name"] = df["name"].str.strip().str.capitalize()

df[df["name"].str.contains("a", case=False)]

# Zadanie 4 – tworzenie nowych kolumn
# Wykonaj:
# 1. Utwórz kolumnę bonus_amount, mnożąc salary przez bonus_rate.
# 2. Utwórz kolumnę total_compensation, dodając salary i bonus_amount.
# 3. Utwórz kolumnę salary_category:
#    - wynagrodzenie co najmniej 8000 → "High",
#    - poniżej 8000 → "Standard".

df["bonus_amount"] = df["salary"] * df["bonus_rate"]
df["total_compensation"] = df["salary"] + df["bonus_amount"]
df["salary_category"] = np.where(
    df["salary"] >= 8000,
    "High",
    "Standard"
)

# Zadanie 5 – groupby()
# Wykonaj:
# 1. Oblicz średnie wynagrodzenie w każdym dziale.
# 2. Oblicz sumę wynagrodzeń w każdym dziale.
# 3. Policz liczbę pracowników w każdym dziale.
# 4. Dla każdego działu wyświetl jednocześnie count, mean, min, max wynagrodzeń.

# Wskazówka: możesz korzystać z poznanych metod, ale postaraj się samodzielnie zdecydować, kiedy użyć apply(), map(), replace() i zwykłych operacji na kolumnach.

df.groupby("department")["salary"].mean()
df.groupby("department")["salary"].sum()
df.groupby("department")["salary"].count()
df.groupby("department")["salary"].agg(
    ["count", "mean", "min", "max"]
)
