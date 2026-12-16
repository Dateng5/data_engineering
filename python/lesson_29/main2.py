import duckdb

connection = duckdb.connect("nyc_taxi.duckdb")

# 1. Odczyta dane z pliku Parquet.
# 2. Pogrupuje przejazdy według dnia odbioru pasażera.
# 3. Policz liczbę przejazdów w każdym dniu.
# 4. Posortuje wyniki od największej liczby przejazdów.

result1 = connection.execute("""
    SELECT 
        DATE_TRUNC('day', tpep_pickup_datetime) AS pickup_day,
        COUNT(*) AS number_of_trip
    FROM read_parquet('data/yellow_tripdata_2025-01.parquet')
    GROUP BY DATE_TRUNC('day', tpep_pickup_datetime)
    ORDER BY number_of_trip DESC
    LIMIT 10
""").fetchall()

print(result1)

# Przygotuj zapytanie, które:
# 1. Wyciągnie godzinę z tpep_pickup_datetime.
# 2. Policz liczbę przejazdów dla każdej godziny.
# 3. Pogrupuje wyniki według godziny.
# 4. Posortuje wyniki od największej liczby przejazdów.
# Oczekiwany wynik: 24 grupy (godziny od 0 do 23), jeśli każda godzina występuje w danych.

result2 = connection.execute("""
    SELECT 
        EXTRACT(HOUR FROM tpep_pickup_datetime) AS pickup_hour,
        COUNT(*) AS number_of_trip
    FROM read_parquet('data/yellow_tripdata_2025-01.parquet')
    GROUP BY EXTRACT(HOUR FROM tpep_pickup_datetime)
    ORDER BY number_of_trip DESC
    LIMIT 10
""").fetchall()

print(result2)

# Przygotuj zapytanie SQL, które dla każdej godziny pokaże:
# 1. pickup_hour – godzinę rozpoczęcia przejazdu.
# 2. number_of_trips – liczbę przejazdów.
# 3. total_revenue – sumę total_amount.
# 4. avg_revenue – średnią wartość total_amount.

result3 = connection.execute("""
    SELECT 
        EXTRACT(HOUR FROM tpep_pickup_datetime) AS pickup_hour,
        COUNT(*) AS number_of_trips,
        SUM(total_amount) AS total_revenue,
        AVG(total_amount) AS avg_revenue
    FROM read_parquet('data/yellow_tripdata_2025-01.parquet')
    GROUP BY EXTRACT(HOUR FROM tpep_pickup_datetime)
    ORDER BY total_revenue DESC
    LIMIT 10
""").fetchall()

print(result3)

# 1. Wyświetl nazwę dnia tygodnia.
# 2. Policz liczbę przejazdów.
# 3. Oblicz całkowity przychód.
# 4. Oblicz średni przychód z przejazdu.
# 5. Posortuj wyniki według całkowitego przychodu malejąco.

result4 = connection.execute("""
    SELECT 
        DAYNAME(tpep_pickup_datetime) AS pickup_day,
        COUNT(*) AS number_of_trips,
        SUM(total_amount) AS total_revenue,
        AVG(total_amount) AS avg_revenue
    FROM read_parquet('data/yellow_tripdata_2025-01.parquet')
    GROUP BY DAYNAME(tpep_pickup_datetime)
    ORDER BY total_revenue DESC
    LIMIT 10
""").fetchall()

print(result4)

# 1. Zachowaj podział na Weekday i Weekend.
# 2. Policz liczbę przejazdów.
# 3. Oblicz całkowity przychód.
# 4. Oblicz średni przychód z przejazdu.
# 5. Oblicz medianę wartości przejazdu (MEDIAN(total_amount)).

result5 = connection.execute("""
    SELECT 
        CASE
            WHEN DAYOFWEEK(tpep_pickup_datetime) BETWEEN 1 AND 5 THEN 'Weekday'
            WHEN DAYOFWEEK(tpep_pickup_datetime) IN(0, 6) THEN 'Weekend'
        END AS day_type,
        COUNT(*) AS number_of_trips,
        SUM(total_amount) as total_revenue,
        AVG(total_amount) as avg_revenue,
        MEDIAN(total_amount) as median_revenue
    FROM read_parquet('data/yellow_tripdata_2025-01.parquet')
    GROUP BY day_type
""").fetchall()

print(result5)

connection.close()