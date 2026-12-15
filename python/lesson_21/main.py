# Zadania praktyczne
# Utwórz folder lesson_21 i plik main.py.

# Dane testowe:
# import pandas as pdemployees = pd.DataFrame({    "employee_id": [1, 2, 3, 4, 5],    "name": ["Adam", "Anna", "Jan", "Ewa", "Piotr"],    "department_id": [10, 20, 10, 30, 20]})departments = pd.DataFrame({    "department_id": [10, 20, 30, 40],    "department_name": ["IT", "HR", "Finance", "Marketing"]})salaries = pd.DataFrame({    "employee_id": [1, 2, 3, 4, 5],    "salary": [8000, 6500, 9000, 7500, 7000]})employees_january = pd.DataFrame({    "employee_id": [1, 2],    "salary": [8000, 6500]})employees_february = pd.DataFrame({    "employee_id": [3, 4],    "salary": [9000, 7500]})

import pandas as pd

employees = pd.DataFrame({
    "employee_id": [1, 2, 3, 4, 5],
    "name": ["Adam", "Anna", "Jan", "Ewa", "Piotr"],
    "department_id": [10, 20, 10, 30, 20]
})

departments = pd.DataFrame({
    "department_id": [10, 20, 30, 40],
    "department_name": ["IT", "HR", "Finance", "Marketing"]
})

salaries = pd.DataFrame({
    "employee_id": [1, 2, 3, 4, 5],
    "salary": [8000, 6500, 9000, 7500, 7000]
})

employees_january = pd.DataFrame({
    "employee_id": [1, 2],
    "salary": [8000, 6500]
})

employees_february = pd.DataFrame({
    "employee_id": [3, 4],
    "salary": [9000, 7500]
})

# Zadanie 1 – merge()
# Wykonaj:
# 1. Połącz employees i departments za pomocą inner.
merge1 = pd.merge(
    employees, 
    departments,
    on="department_id",
    how="inner" )

# 2. Połącz employees i salaries za pomocą left.
merge2 = pd.merge(
    employees,
    salaries,
    on="employee_id",
    how="left"
)

# 3. Połącz employees i departments za pomocą left.
merge3 = pd.merge(
    employees,
    departments,
    on="department_id",
    how="left"
)
# 4. Połącz employees i departments za pomocą outer.
merge4 = pd.merge(
    employees,
    departments,
    on="department_id",
    how="outer"
)

# Zadanie 2 – concat()
# Wykonaj:
# 1. Połącz employees_january i employees_february pionowo.
# 2. Ustaw ignore_index=True.
# 3. Połącz employees i salaries poziomo.
concat1 = pd.concat([employees_january, employees_february], ignore_index=True)
concat2 = pd.concat([employees, salaries], axis=1)

# Zadanie 3 – join()
# Wykonaj:
# 1. Ustaw employee_id jako indeks w employees.
# 2. Ustaw employee_id jako indeks w salaries.
# 3. Połącz oba DataFrame'y za pomocą join().
# 4. Zachowaj wszystkie rekordy z employees.

employees = employees.set_index("employee_id")
salaries = salaries.set_index("employee_id")

join = employees.join(salaries, how="left")

# Zadanie 4 – mini projekt
# Połącz trzy DataFrame'y:
# - employees,
# - departments,
# - salaries.
# Wynik powinien zawierać:
# - employee_id,
# - name,
# - department_name,
# - salary.
# Wykorzystaj merge().

employees = employees.reset_index()
salaries = salaries.reset_index()

df1 = pd.merge(
    employees,
    departments,
    on="department_id"
)

df2 = pd.merge(
    df1,
    salaries,
    on="employee_id"
)

final_df = df2[["employee_id", "name", "department_name", "salary"]]
