# Zadanie 1 – Tworzenie ścieżek
# Wykonaj:
# 1. Zaimportuj Path z modułu pathlib.
# 2. Utwórz ścieżkę customers.csv.
# 3. Wyświetl ścieżkę.
# 4. Sprawdź typ zmiennej.
# 5. Utwórz ścieżkę data/raw/orders.csv za pomocą operatora /.
# 6. Wyświetl wynik.

from pathlib import Path

file_path = Path('customers.csv')
print(file_path)
print(type(file_path))

order_path = Path("data") / "raw" / "orders.csv"
print(order_path)



# Zadanie 2 – Sprawdzanie plików i folderów
# Przygotuj folder data i plik customers.csv.

# Wykonaj:
# 1. Utwórz obiekt Path wskazujący data.
# 2. Sprawdź, czy folder istnieje.
# 3. Sprawdź, czy jest folderem.
# 4. Utwórz obiekt Path wskazujący customers.csv.
# 5. Sprawdź, czy plik istnieje.
# 6. Sprawdź, czy jest plikiem.

data_path = Path("data")
print(data_path.exists())
print(data_path.is_dir())

customers_path = Path("customers.csv")
print(customers_path.exists())
print(customers_path.is_file())



# Zadanie 3 – Tworzenie folderów
# Wykonaj:
# 1. Utwórz ścieżkę data/raw/customers.
# 2. Utwórz wszystkie foldery za pomocą mkdir().
# 3. Zastosuj parents=True i exist_ok=True.
# 4. Sprawdź, czy folder końcowy istnieje.

file_path = Path("data/raw/customers")
file_path.mkdir(parents=True, exist_ok=True)

print(file_path.exists())



# Zadanie 4 – Informacje o pliku
# Utwórz ścieżkę:
# file_path = Path("data/customers.csv")



# Wykonaj:
# 1. Wyświetl nazwę pliku.
# 2. Wyświetl nazwę bez rozszerzenia.
# 3. Wyświetl rozszerzenie.
# 4. Wyświetl folder nadrzędny.

file_path = Path("data/customers.csv")

print(file_path.name)
print(file_path.stem)
print(file_path.suffix)
print(file_path.parent)

# Zadanie 5 – Odczyt i zapis plików
# Wykonaj:
# 1. Utwórz folder data.
# 2. Utwórz ścieżkę data/customers.txt.
# 3. Zapisz do pliku imiona: Adam, Anna, Piotr – każde w osobnej linii.
# 4. Odczytaj plik za pomocą read_text().
# 5. Wyświetl zawartość.

file_path= Path("data/customers.txt")
file_path.write_text("Adam\nAnna\nPiotr", "utf-8")
content = file_path.read_text("utf-8")
print(content)


# Zadanie 6 – Mini Data Engineering
# Przygotuj strukturę:
# data/
#     raw/
#         customers.csv
#         orders.csv
#     processed/


# Wykonaj:
# 1. Utwórz foldery data/raw i data/processed za pomocą pathlib.
# 2. Utwórz ścieżki do customers.csv i orders.csv w folderze raw.
# 3. Utwórz oba pliki i zapisz w nich przykładową zawartość CSV.
# 4. Sprawdź, czy oba pliki istnieją.
# 5. Wyświetl ich nazwy i rozszerzenia.
# 6. Wyszukaj wszystkie pliki CSV w folderze data za pomocą rglob().
# 7. Wyświetl znalezione ścieżki.
# Wskazówka: możesz użyć write_text() do utworzenia plików z przykładową zawartością.

file_path = Path("data/raw")
file_path2 = Path("data/processed")
file_path.mkdir(parents=True, exist_ok=True)
file_path2.mkdir(parents=True, exist_ok=True)

customers_path = Path("data/raw/customers.csv")

customers_path.write_text(
    "id,name,city\n"
    "1,Adam,Warszawa\n"
    "2,Anna,Krakow\n"
    "3,Piotr,Gdansk\n",
    encoding="utf-8"
)

orders_path = Path("data/raw/orders.csv")

orders_path.write_text(
    "id,customer,amount\n"
    "1,Adam,250\n"
    "2,Anna,500\n"
    "3,Piotr,150\n",
    encoding="utf-8"
)

print(customers_path.exists())
print(customers_path.name)
print(customers_path.suffix)

print(orders_path.exists())
print(orders_path.name)
print(orders_path.suffix)


data_path = Path("data")

for file in data_path.rglob("*.csv"):
    print(file)
