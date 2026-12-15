# Utwórz folder lesson_19 i plik main.py.
# Dane testowe
# import pandas as pddata = {    "employee_id": [1, 2, 3, 4, 5, 5, 7],    "name": ["Adam", "Anna", None, "Ewa", "Piotr", "Piotr", "Marta"],    "department": ["IT", "HR", "IT", None, "IT", "IT", "HR"],    "salary": [8000, 6500, None, 7500, 6000, 6000, 7000],    "age": [28, 32, 25, None, 29, 29, 35]}df = pd.DataFrame(data)

import pandas as pd

data = {
    "employee_id": [1, 2, 3, 4, 5, 5, 7],
    "name": ["Adam", "Anna", None, "Ewa", "Piotr", "Piotr", "Marta"],
    "department": ["IT", "HR", "IT", None, "IT", "IT", "HR"],
    "salary": [8000, 6500, None, 7500, 6000, 6000, 7000],
    "age": [28, 32, 25, None, 29, 29, 35]
}

df = pd.DataFrame(data)

# Zadanie 1 – wykrywanie braków
# Wykonaj:
# 1. Wyświetl wszystkie brakujące wartości za pomocą isna().
# 2. Policz braki w każdej kolumnie.
# 3. Policz wszystkie brakujące wartości w całym DataFrame.
# 4. Wyświetl wiersze, w których kolumna salary nie zawiera brakujących wartości.
na_values = df.isna()
na_counts = df.isna().sum()
all_na_counts = na_couts.sum()
salary_not_na = df[df["salary"].notna()]

print(na_values)
print(na_counts)
print(all_na_counts)
print(salary_not_na)

# Zadanie 2 – usuwanie i uzupełnianie braków
# Wykonaj:
# 1. Utwórz nowy DataFrame bez wierszy zawierających jakiekolwiek braki.
# 2. Utwórz nowy DataFrame bez wierszy, w których brakuje salary.
# 3. Uzupełnij brakujące wynagrodzenia medianą wynagrodzeń.
# 4. Uzupełnij brakujące wartości w kolumnie department tekstem "Unknown".

not_na_rows = df.dropna()
not_salary_rows = df.dropna(subset=["salary"])
fill_salary_median = df["salary"].fillna(df["salary"].median())
fill_na_department = df["department"].fillna("Unknown")

print(not_na_rows)
print(not_salary_rows)
print(fill_salary_median)
print(fill_na_department)



# Zadanie 3 – duplikaty
# Wykonaj:
# 1. Sprawdź, czy występują duplikaty całych wierszy.
# 2. Policz duplikaty.
# 3. Usuń duplikaty całych wierszy.
# 4. Sprawdź duplikaty na podstawie employee_id.
# 5. Usuń duplikaty na podstawie employee_id, zachowując pierwsze wystąpienie.
# Wskazówka: duplikaty całych wierszy i duplikaty identyfikatorów to dwie różne rzeczy. W naszych danych pracownik o ID 5 występuje dwa razy, ale oba rekordy nie są identyczne z powodu różnicy w employee_id względem pozostałych rekordów.
duplicates = df.duplicated()
total_duplicates = duplicates.sum()
drop_duplicates = df.drop_duplicates()
employee_duplicates = df.duplicated(subset=["employee_id"])
drop_employee_duplicated = df.drop_duplicates(subset=["employee_id"])
drop_employee_duplicated_keep_fist = df.drop_duplicates(subset=["employee_id"], keep="first")


print(duplicates)
print(total_duplicates)
print(drop_duplicates)
print(employee_duplicates)
print(drop_employee_duplicated)
print(drop_employee_duplicated_keep_fist)


# Zadanie 4 – zmiana typów danych
# Utwórz drugi DataFrame:
# data_types = {    "employee_id": ["1", "2", "3", "4"],    "salary": ["8000", "6500", "invalid", "9000"]}df_types = pd.DataFrame(data_types)



# Wykonaj:
# 1. Wyświetl typy danych.
# 2. Zmień employee_id na typ int.
# 3. Spróbuj przekonwertować salary na typ numeryczny z wykorzystaniem errors="coerce".
# 4. Wyświetl ponownie typy danych.
# 5. Sprawdź, ile brakujących wartości powstało po konwersji.

data_types = {
    "employee_id": ["1", "2", "3", "4"],
    "salary": ["8000", "6500", "invalid", "9000"]
}

df_types = pd.DataFrame(data_types)
print(df_types.dtypes)

df_types["employee_id"] = df_types["employee_id"].astype(int)
df_types["salary"] =  pd.to_numeric(df_types["salary"], errors="coerce")

print(df_types.dtypes)

print(df_types.isna().sum().sum())