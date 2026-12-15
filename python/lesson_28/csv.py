import duckdb

connection = duckdb.connect("analytics.duckdb")

# 1. Odczytaj wszystkie rekordy z employees.csv.
result1 = connection.execute(
    "SELECT * " \
    "FROM read_csv_auto('data/employees.csv')"
).fetchall()

# 2. Pobierz wyłącznie pracowników z działu IT.
result2 = connection.execute(
    "SELECT *" \
    "FROM read_csv_auto('data/employees.csv')" \
    "WHERE department = 'IT'"
).fetchall()

# 3. Pobierz pracowników, których wynagrodzenie jest większe niż 7500.
result3 = connection.execute(
    "SELECT *" \
    "FROM read_csv_auto('data/employees.csv')" \
    "WHERE salary > 7500"
).fetchall()

# 4. Pobierz imiona i wynagrodzenia wszystkich pracowników, posortowane malejąco według wynagrodzenia.
result4 = connection.execute(
    "SELECT name, salary " \
    "FROM read_csv_auto('data/employees.csv')" \
    "ORDER BY salary DESC"
).fetchall()


print(result1)
print(result2)
print(result3)
print(result4)


# 1. Oblicz liczbę wszystkich pracowników.
result5 = connection.execute("""
    SELECT COUNT(*) AS total_employees
    FROM read_csv_auto('data/employees.csv') 
""").fetchall()
# 2. Oblicz średnie wynagrodzenie wszystkich pracowników.
result6 = connection.execute("""
    SELECT AVG(salary) AS salary_avg
    FROM read_csv_auto('data/employees.csv')
""").fetchall()
# 3. Oblicz sumę wynagrodzeń wszystkich pracowników.
result7 = connection.execute("""
    SELECT SUM(salary) AS salary_sum
    FROM read_csv_auto('data/employees.csv')
""").fetchall()
# 4. Oblicz średnie wynagrodzenie w każdym dziale, posortowane malejąco według średniego wynagrodzenia.
result8 = connection.execute("""
    SELECT 
        department, 
        AVG(salary) AS salary_avg
    FROM read_csv_auto('data/employees.csv')
    GROUP BY department
    ORDER BY salary_avg DESC
""").fetchall()

# 4. Zadanie dodatkowe

# Wykonaj:

# Wyświetl działy, w których średnie wynagrodzenie jest większe niż 7000.

# Wyniki posortuj malejąco według średniego wynagrodzenia.

result9 = connection.execute("""
    SELECT 
        department,
        AVG(salary) AS salary_avg
    FROM read_csv_auto('data/employees.csv')
    GROUP BY department
    HAVING AVG(salary) > 7000
    ORDER BY salary_avg DESC
""").fetchall()

print(result5)
print(result6)
print(result7)
print(result8)
print(result9)

connection.close()