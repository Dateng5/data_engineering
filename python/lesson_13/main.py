# [ ] Zadanie 1 – bieżący katalog


# Zaimportuj os. Wykorzystaj os.getcwd(). Zapisz wynik do zmiennej current_directory i wyświetl go.

import os

current_directory = os.getcwd()
print(current_directory)


# [ ] Zadanie 2 – zawartość katalogu


# Wykorzystaj os.listdir(), aby wyświetlić zawartość folderu data. Następnie wyświetl każdy element osobno za pomocą pętli for.

files = os.listdir("data")
print(files)

for file in files:
    print(file)

# [ ] Zadanie 3 – tworzenie katalogów


# Utwórz strukturę data/reports/2026 za pomocą os.makedirs(). Zastosuj exist_ok=True. Sprawdź, czy katalog istnieje, wykorzystując os.path.exists().

os.makedirs("data/reports/2026", exist_ok=True)
print(os.path.exists("data/reports/2026"))


# [ ] Zadanie 4 – zmienne środowiskowe


# Ustaw DB_HOST na localhost i DB_USER na root za pomocą os.environ. Odczytaj obie wartości za pomocą os.getenv() i wyświetl je.
os.environ["DB_HOST"] = "localhost"
os.environ["DB_USER"] = "root"

db_host = os.getenv("DB_HOST")
db_user = os.getenv("DB_USER")

print(db_host)
print(db_user)


# [ ] Zadanie 5 – wartości domyślne


# Odczytaj DB_PORT za pomocą os.getenv(). Jeśli zmienna nie istnieje, zastosuj domyślną wartość 5432. Następnie przekonwertuj wynik na int i wyświetl jego typ.

db_port = int(os.getenv("DB_PORT", 5432))

print(type(db_port))

# [ ] Zadanie 6 – Mini Data Engineering


# Ustaw zmienne DB_HOST, DB_PORT, DB_USER i DB_NAME. Następnie utwórz słownik db_config, który pobiera te wartości przez os.getenv(). Port powinien być typu int. Wyświetl konfigurację bez hasła.

os.environ["DB_HOST"] = "localhost"
os.environ["DB_PORT"] = "5321"
os.environ["DB_USER"] = "root"
os.environ["DB_NAME"] = "my_db"

db_config = {
    "host": os.getenv("DB_HOST"),
    "port": int(os.getenv("DB_PORT")),
    "user": os.getenv("DB_USER"),
    "database": os.getenv("DB_NAME")
}

for key, value in db_config.items():
    print(f"{key}: {value}")