# Zadanie 1 – utworzenie Volume
# 1. Utwórz Volume o nazwie ny_taxi_data.
docker volume create ny_taxi_data
# 2. Wyświetl listę Volume.
docker volume ls
# 3. Sprawdź szczegóły utworzonego Volume.
docker volume inspect ny_taxi_data

# Zadanie 2 – PostgreSQL z Volume
# Uruchom kontener o nazwie pg-volume z następującymi parametrami:
# - Obraz postgres:18.
# - Użytkownik root.
# - Hasło root.
# - Baza danych ny_taxi.
# - Volume ny_taxi_data.
# - Tryb detached.
# Podłącz Volume do odpowiedniej ścieżki danych PostgreSQL.
docker run -d \
    --name pg-volume \
    -e POSTGRES_USER=root \
    -e POSTGRES_PASSWORD=root \
    -e POSTGRES_DB=ny_taxi \
    -v ny_taxi_data:/var/lib/postgresql \
    postgres:18

# Podłącz Volume do odpowiedniej ścieżki danych PostgreSQL.
# Zadanie 3 – zapis danych
# 1. Wejdź do PostgreSQL.
docker exec -it pg-volume bash
psql -U root -d ny_taxi
# 2. Utwórz tabelę test_data.
CREATE TABLE test_data (
    id INTEGER,
    name VARCHAR(50)
);
# 3. Dodaj do niej jeden rekord.
INSERT INTO test_data VALUES (1, 'Docker');
# 4. Sprawdź, czy rekord został zapisany.
SELECT * FROM test_data;

# Zadanie 4 – sprawdzenie trwałości danych
\q
exit
# Zatrzymaj kontener
docker stop pg-volume

# Usuń zatrzymany kontener
docker rm pg-volume
# 3. Uruchom nowy kontener PostgreSQL o nazwie pg-volume-2, używając tego samego Volume i tych samych parametrów bazy.
docker run -d \
    --name pg-volume-2 \
    -e POSTGRES_USER=root \
    -e POSTGRES_PASSWORD=root \
    -e POSTGRES_DB=ny_taxi \
    -v ny_taxi_data:/var/lib/postgresql \
    postgres:18
# 4. Połącz się z bazą.
docker exec -it pg-volume-2 bash
psql -U root -d ny_taxi
# 5. Sprawdź, czy tabela test_data i jej rekord nadal istnieją.
SELECT * FROM test_data;

# Zadanie 5 – pytania kontrolne
# 1. Czym różni się Volume od warstwy zapisywalnej kontenera?
# W Warstwie zapisywalna kontenera dane przepadaja gdy kontener zostanie usunięty natomiast Volume umożliwia na trwałe zapisanie danych. 
# 2. Czy usunięcie kontenera automatycznie usuwa Named Volume?
# Usunięcie kontenera nie usuwa named volume.
# 3. Czym różni się Named Volume od Bind Mount?
# Named Volume:
# - Jest zarządzany przez Dockera.
# - Docker decyduje o jego fizycznej lokalizacji.
# - Przechowuje dane niezależnie od kontenera.
# Bind Mount:
# - Udostępnia konkretny plik lub katalog z hosta.
# - Sam wskazujesz ścieżkę na hoście.
# - Zmiany plików są widoczne zarówno na hoście, jak i w kontenerze.
# 4. Do czego przyda Ci się Bind Mount podczas pracy z plikami CSV?
# Blind Mount udostępni kontenerowi katalog z plikami CSV.
# 5. Dlaczego Volume jest ważny w przypadku PostgreSQL?
# Volume jest ważny w przypadku PostgresSQL, ponieważ nie usuwa danych w momencie gdy kontener zostanie zatrzymany.
#Volume zapewnia trwałość danych niezależnie od cyklu życia kontenera. Dzięki temu możesz usunąć kontener PostgreSQL, utworzyć nowy i podłączyć do niego ten sam Volume, zachowując bazę danych.