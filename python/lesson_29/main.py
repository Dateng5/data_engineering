import duckdb

connection = duckdb.connect("nyc_taxi.duckdb")

# 1. Wyświetl strukturę pliku Parquet za pomocą DESCRIBE.
result1 = connection.execute("""
    DESCRIBE
    SELECT *
    FROM read_parquet('data/yellow_tripdata_2025-01.parquet')
""").fetchall()

print(result1)

# 2. Pobierz pierwszych 10 rekordów za pomocą LIMIT 10.

result2 = connection.execute("""
    SELECT *
    FROM read_parquet('data/yellow_tripdata_2025-01.parquet')
    LIMIT 10
""").fetchall()

print(result2)

# 3. Oblicz całkowitą liczbę przejazdów za pomocą COUNT(*).
result3 = connection.execute("""
    SELECT COUNT(*)
    FROM read_parquet('data/yellow_tripdata_2025-01.parquet')
""").fetchall()

print(result3)

# 4. Wyświetl tylko kolumny tpep_pickup_datetime, trip_distance i total_amount dla pierwszych 10 rekordów.
result4 = connection.execute("""
    SELECT 
        tpep_pickup_datetime,
        trip_distance,
        total_amount
    FROM read_parquet('data/yellow_tripdata_2025-01.parquet')
    LIMIT 10
""").fetchall()

print(result4)

print("----------")

# 1. Oblicz sumę wszystkich wartości total_amount.
# 2. Oblicz średnią wartość total_amount.
# 3. Oblicz średni dystans przejazdu (trip_distance).
# 4. Znajdź najkrótszy i najdłuższy przejazd według trip_distance.
# 5. Znajdź najniższą i najwyższą wartość total_amount.

result5 = connection.execute("""
    SELECT 
        SUM(total_amount) AS monthly_amount,
        AVG(total_amount) AS monthly_amount_avg,
        AVG(trip_distance) AS monthly_trip_distance_avg,
        MIN(trip_distance) AS monthly_min_distance,
        MAX(trip_distance) AS monthly_max_distance,
        MIN(total_amount) AS monthly_min_amount,
        MAX(total_amount) AS monthly_max_amount
    FROM read_parquet('data/yellow_tripdata_2025-01.parquet')
""").fetchall()

print(result5)

# Przygotuj osobne zapytania SQL:
# 1. Policz rekordy, w których total_amount jest mniejsze lub równe 0.
result6 = connection.execute("""
    SELECT COUNT(*) AS invalid_amount_records
    FROM read_parquet('data/yellow_tripdata_2025-01.parquet')
    WHERE total_amount <= 0
""").fetchall()

print(result6)
# 2. Policz rekordy, w których trip_distance jest mniejsze lub równe 0.
result7 = connection.execute("""
    SELECT COUNT(*)
    FROM read_parquet('data/yellow_tripdata_2025-01.parquet')
    WHERE trip_distance <= 0
""").fetchall()

print(result7)

# 3. Policz rekordy, w których passenger_count jest równy 0.
result8 = connection.execute("""
    SELECT COUNT(*)
    FROM read_parquet('data/yellow_tripdata_2025-01.parquet')
    WHERE passenger_count = 0
""").fetchall()

print(result8)

# 4. Policz rekordy, w których total_amount jest NULL.
result9 = connection.execute("""
    SELECT COUNT(*)
    FROM read_parquet('data/yellow_tripdata_2025-01.parquet')
    WHERE total_amount IS NULL
""").fetchall()

print(result9)

# 5. Policz rekordy, w których trip_distance jest NULL.
result10 = connection.execute("""
    SELECT COUNT(*)
    FROM read_parquet('data/yellow_tripdata_2025-01.parquet')
    WHERE trip_distance IS NULL
""").fetchall()

print(result10)

result11 = connection.execute("""
    SELECT
        COUNT(*) AS total_records,
        COUNT(CASE WHEN total_amount <= 0 THEN 1 END) AS invalid_amount,
        COUNT(CASE WHEN trip_distance <= 0 THEN 1 END ) AS invalid_distance,
        COUNT(CASE WHEN passenger_count = 0 THEN 1 END) AS zero_passengers,
        COUNT(CASE WHEN total_amount IS NULL THEN 1 END) AS missing_amount,
        COUNT(CASE WHEN trip_distance is NULL THEN 1 END) AS missing_distance
    FROM read_parquet('data/yellow_tripdata_2025-01.parquet')
""").fetchall()

print(result11)

result12 = connection.execute("""
    SELECT
        VendorID,
        tpep_pickup_datetime,
        tpep_dropoff_datetime,
        passenger_count,
        trip_distance,
        total_amount
    FROM read_parquet('data/yellow_tripdata_2025-01.parquet')
    WHERE
        total_amount > 0
        AND trip_distance > 0
        AND passenger_count > 0
""").fetchall()



result13 = connection.execute("""
    SELECT 
        (SELECT COUNT(*)),
        (SELECT COUNT(*) WHERE total_amount > 0 AND trip_distance > 0 AND passenger_count > 0)
    FROM read_parquet('data/yellow_tripdata_2025-01.parquet')
""").fetchall()

print(result13)

connection.close()