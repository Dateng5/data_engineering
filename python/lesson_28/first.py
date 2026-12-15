import duckdb

# Wykonaj:
# 1. Utwórz bazę danych analytics.duckdb.
connection = duckdb.connect("analytics.duckdb")
# 2. Wykonaj zapytanie SQL zwracające liczbę 100.
result1 = connection.execute(
    "SELECT 100 AS number"
).fetchall()
# 3. Wykonaj zapytanie zwracające tekst Data Engineering.
result2 = connection.execute(
    "SELECT 'Data Engineering' AS text"
).fetchall()
# 4. Wykonaj zapytanie zwracające wynik mnożenia 25 * 4.
result3 = connection.execute(
    "SELECT 25 * 4 AS result"
).fetchall()
# 5. Zapisz wyniki do zmiennych i wyświetl je za pomocą print()
print(result1)
print(result2)
print(result3)


connection.close()