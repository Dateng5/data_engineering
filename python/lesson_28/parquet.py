import duckdb

connection = duckdb.connect("analytics.duckdb")

connection.execute("""
    COPY(
        SELECT *
        FROM read_csv_auto('data/employees.csv')
    )
    TO 'data/employees.parquet'
    (FORMAT PARQUET)
""")


# Wykonaj:
# 1. Oblicz liczbę pracowników w pliku Parquet.
result = connection.execute("""
    SELECT COUNT(employee_id) AS total_employees
    FROM read_parquet('data/employees.parquet')
""").fetchall()

# 2. Oblicz średnie wynagrodzenie pracowników z działu IT.
resul2 = connection.execute("""
    SELECT 
        department,
        AVG(salary) AS salary_avg
    FROM read_parquet('data/employees.parquet')
    WHERE department = 'IT'
    GROUP BY department
""").fetchall()
# 3. Oblicz sumę wynagrodzeń dla każdego działu.
result3 = connection.execute("""
    SELECT
        department,
        SUM(salary) as salary_sum
    FROM read_parquet('data/employees.parquet')
    GROUP BY department
""").fetchall()
# 4. Wyświetl pracowników zarabiających powyżej 7000, ale pobierz tylko kolumny name, department i salary.
result4 = connection.execute("""
    SELECT 
        name,
        department,
        salary
    FROM read_parquet('data/employees.parquet')
    WHERE salary > 7000
""").fetchall()


print(result)
print(resul2)
print(result3)
print(result4)


connection.close()