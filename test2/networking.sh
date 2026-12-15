# Zadanie 1 – utworzenie sieci
# 1. Utwórz sieć o nazwie taxi-network.
docker network create taxi-network
# 2. Wyświetl listę dostępnych sieci.
docker network ls
# 3. Sprawdź szczegóły taxi-network.
docker network inspect taxi-network

# Zadanie 2 – uruchomienie PostgreSQL
# Uruchom kontener z następującymi parametrami:
# - Nazwa: taxi-db
# - Obraz: postgres:18
# - Użytkownik: root
# - Hasło: root
# - Baza: ny_taxi
# - Sieć: taxi-network
# - Tryb: detached.

docker run -d \
    --name taxi-db \
    --network=taxi-network \
    -e POSTGRES_USER=root \
    -e POSTGRES_PASSWORD=root \
    -e POSTGRES_DB=ny_taxi \
    postgres:18

# Zadanie 3 – uruchomienie Pythona
# Uruchom drugi kontener:
# - Nazwa nie jest wymagana.
# - Obraz: python:3.14.2-slim
# - Sieć: taxi-network
# - Tryb interaktywny.
# - Powłoka: bash.
# - Kontener ma zostać automatycznie usunięty po zakończeniu pracy.

docker run -it --rm \
    --network=taxi-network \
    python:3.14.2-slim \
    bash

# Zadanie 4 – połączenie z PostgreSQL
# W kontenerze Python:
# 1. Zainstaluj psycopg[binary].
pip install psycopg[binary]
# 2. Uruchom interpreter Python.
python
# 3. Połącz się z PostgreSQL, używając:
#    - host: taxi-db
#    - port: 5432
#    - baza: ny_taxi
#    - użytkownik: root
#    - hasło: root
# 4. Wykonaj zapytanie SELECT 1;.
# 5. Wyświetl wynik.

