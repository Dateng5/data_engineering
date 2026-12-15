from pathlib import Path

current_dir = Path.cwd()
current_file = Path(__file__).name

print(f"Files in {current_dir}:")

for filepath in current_dir.iterdir():
    if filepath.name == current_file:
        continue

    print(f"  - {filepath.name}")

    if filepath.is_file():
        content = filepath.read_text(encoding='utf-8')
        print(f"    Content: {content}")


# Zadanie 1 – utworzenie projektu
# 1. Utwórz katalog docker-etl.
mkdir docker-etl
# 2. Przejdź do katalogu.
cd docker-etl
# 3. Utwórz plik pipeline.py.
touch pipeline.py
# 4. Utwórz plik Dockerfile.
touch Dockerfile




# Zadanie 2 – skrypt Python
# Napisz skrypt pipeline.py, który:
# 1. Importuje pandas.
# 2. Tworzy DataFrame z następującymi danymi:
# name	salary
# Adam	5000
# Jan	6000
# Anna	7000
import pandas as pd

data = {
    "name": ["Adam", "Jan", "Anna"],
    "salary": [5000, 6000, 7000]
}

df = pd.DataFrame(data)



# Zadanie 3 – Dockerfile
# Napisz Dockerfile, który:
# - korzysta z obrazu python:3.14.2-slim;
# - instaluje pandas i pyarrow;
# - ustawia katalog roboczy /code;
# - kopiuje pipeline.py do obrazu;
# - uruchamia skrypt Python za pomocą ENTRYPOINT.

FROM python:3.14.2-slim

RUN pip install pandas pyarrow

WORKDIR /code

COPY pipeline.py .

ENTRYPOINT["python", "pipeline.py"]


# Zadanie 4 – budowanie i uruchamianie
# 1. Zbuduj obraz o nazwie docker-etl i tagu v001.
docker build -t docker-etl:v001 .
# 2. Wyświetl listę obrazów.
docker images
# 3. Uruchom kontener na podstawie zbudowanego obrazu.
docker run --rm docker-etl:v001
# 4. Sprawdź, czy skrypt wyświetla prawidłowy DataFrame.
#    name  salary
# 0  Adam    5000
# 1   Jan    6000
# 2  Anna    7000
# 5. Sprawdź, czy kontener został automatycznie usunięty po zakończeniu pracy.
docker ps
# CONTAINER ID   IMAGE     COMMAND   CREATED   STATUS    PORTS     NAMES



# Zadanie 5 – argumenty i ENTRYPOINT
# Zmodyfikuj pipeline.py, aby:
# 1. Importował sys.
import sys
# 2. Wyświetlał argument przekazany z terminala.
print(sys.argv)
# 3. Jeśli argument nie został przekazany, wyświetlał komunikat Brak argumentu.
if len(sys.argv == 1):
    print("Brak argumentu")

# Następnie:
# 1. Przebuduj obraz jako docker-etl:v002.
docker build -t docker-etl:v002 .
# 2. Uruchom go z argumentem 2026.
docker run --rm docker-etl:v002 2026
# 3. Uruchom go bez argumentu.
docker run --rm docker-etl:v002
# 4. Wyjaśnij, dlaczego argument trafia do skryptu Python.
# Argument trafia do skryptu, ponieważ podałem go w komencie po spacji



# Czym jest Dockerfile?
#  Dockerfile to plik z instrukcjami opisującymi, jak zbudować obraz Dockera.

# Jaka jest różnica między RUN a CMD?
#  RUN wykonuje polecenie podczas budowania obrazu, a CMD podczas uruchamiania kontenera.

# Do czego służy WORKDIR?
#  WORKDIR ustawia katalog roboczy, w którym będą wykonywane kolejne polecenia.

# Co robi COPY?
#  COPY kopiuje pliki lub katalogi z hosta do obrazu Dockera.

# Czym różni się CMD od ENTRYPOINT?
#  CMD definiuje domyślne polecenie lub argumenty, a ENTRYPOINT określa główny proces kontenera.

# Co oznacza kropka . w komendzie docker build -t docker-etl:v001 .?
#  Kropka oznacza bieżący katalog, który jest używany jako kontekst budowania obrazu.

# Czy po usunięciu kontenera obraz również zostaje usunięty?
#  Nie, usunięcie kontenera nie powoduje usunięcia obrazu.












