# Zadanie 1 – instalacja

# W terminalu GitHub Codespaces zainstaluj python-dotenv za pomocą uv add python-dotenv. Sprawdź, czy biblioteka została dodana do pyproject.toml.


# [ ] Zadanie 2 – plik .env

# Utwórz plik .env w głównym katalogu projektu. Dodaj DB_HOST=localhost, DB_PORT=5432, DB_USER=root, DB_PASSWORD=secret123 i DB_NAME=ny_taxi.


# [ ] Zadanie 3 – odczyt konfiguracji

# Utwórz main.py. Zaimportuj os i load_dotenv. Wczytaj plik .env i pobierz wszystkie pięć zmiennych za pomocą os.getenv(). Wyświetl host, port, user i database. Nie wyświetlaj hasła.
import os
from dotenv import load_dotenv
load_dotenv()

db_host = os.getenv("DB_HOST")
db_port = os.getenv("DB_PORT", "5432")
db_user = os.getenv("DB_USER")
db_password = os.getenv("DB_PASSWORD")
db_name = os.getenv("DB_NAME")

print(db_host)
print(db_port)
print(db_user)
print(db_name)

# [ ] Zadanie 4 – konwersja typów

# Pobierz DB_PORT i przekonwertuj go na int. Wyświetl wartość i typ zmiennej.
db_port = int(os.getenv("DB_PORT", "5432"))
print(db_port)
print(type(db_port))


# [ ] Zadanie 5 – walidacja

# Sprawdź, czy DB_HOST, DB_USER i DB_PASSWORD mają wartości. Jeśli którejkolwiek brakuje, zgłoś ValueError z komunikatem Missing database configuration. W przeciwnym razie wyświetl Configuration loaded successfully.

if not db_host or not db_user or not db_password:
    raise ValueError("Missing database configuration")

print("Configuration loaded successfully")

# [ ] Zadanie 6 – Mini Data Engineering

# Utwórz słownik db_config zawierający host, port, user i database. Wartości pobierz z .env, port przekonwertuj na int. Następnie wykonaj walidację wymaganych danych i wyświetl konfigurację bez hasła.

db_config = {
    "host": os.getenv("DB_HOST"),
    "port": int(os.getenv("DB_PORT")),
    "user": os.getenv("DB_USER"),
    "database": os.getenv("DB_NAME")
}

for value in db_config.values():
    if not value:
        raise ValueError("Missing database configuration")
print("Configuration loaded successfully")

# [ ] Zadanie 7 – Git

# Utwórz lub uzupełnij .gitignore, dodając wpis .env. Utwórz .env.example z tymi samymi nazwami zmiennych, ale bez prawdziwego hasła. Nie umieszczaj rzeczywistych danych dostępowych w repozytorium.










