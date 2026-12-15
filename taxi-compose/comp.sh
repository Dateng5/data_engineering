# Zadanie 1 – utworzenie projektu
# 1. Utwórz katalog taxi-compose.
mkdir taxi-compose
# 2. Przejdź do niego.
cd taxi-compose
# 3. Utwórz plik compose.yaml.
# touch compose.yaml

# Zadanie 2 – konfiguracja PostgreSQL
# Utwórz plik compose.yaml, który uruchomi PostgreSQL z następującymi parametrami:
# - Usługa: postgres.
# - Obraz: postgres:18.
# - Nazwa kontenera: taxi-db.
# - Użytkownik: root.
# - Hasło: root.
# - Baza danych: ny_taxi.
# - Named Volume: taxi-data.
# - Ścieżka Volume w kontenerze: /var/lib/postgresql.
# - Port hosta: 5432.
# - Port kontenera: 5432.

services:
  postgres:
    image: postgres:18
    container_name: taxi-db
    environment:
      POSTGRES_USER: root
      POSTGRES_PASSWORD: root
      POSTGRES_DB: ny_taxi
    volumes:
      - taxi-data:/var/lib/postgresql
    ports:
      - "5432:5432"

volumes:
  taxi-data:
# Zadanie 3 – uruchomienie i diagnostyka
# Wykonaj:
# 1. Uruchom projekt w trybie detached.
docker compose up -d
# 2. Wyświetl kontenery projektu.
docker compose ps
# 3. Wyświetl logi usługi PostgreSQL.
docker compose logs postgres
# 4. Połącz się z bazą przez docker exec.
docker exec -it taxi-db psql -U root -d ny_taxi
# 5. Wykonaj SELECT current_database();.
SELECT current_database();

# Zadanie 4 – test trwałości danych
# 1. Utwórz tabelę:
CREATE TABLE test_data(
    ID INTEGER,
    name VARCHAR(50)
);

# 2. Dodaj rekord:
INSERT INTO test_data VALUES(1, 'Docker Compose');

# Sprawdź zawartość tabeli.

SELECT * FROM test_data;

# Wyjdź z PostgreSQL.

\q

# Wykonaj docker compose down.

docker compose down

# Ponownie uruchom projekt.

docker compose up -d
docker exec -it taxi-db psql -U root -d ny_taxi

# Sprawdź, czy tabela i rekord nadal istnieją.
SELECT * FROM test_data;