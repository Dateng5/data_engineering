import requests
import json
from pathlib import Path

def process_response(status_code):
    if status_code != 200:
        raise ValueError("Błąd pobierania danych")

# Wykonaj:
# 1. Wyślij zapytanie GET do adresu API podanego wyżej.
response = requests.get("https://jsonplaceholder.typicode.com/users", timeout=30)
# 2. Sprawdź status odpowiedzi.
status_code = response.status_code
# 3. Zabezpiecz kod przed błędami HTTP.
# process_response(status_code)
response.raise_for_status()
# 4. Pobierz odpowiedź jako dane Pythona.
data = response.json()
# 5. Wyświetl liczbę pobranych użytkowników.
print(len(data))
# 6. Wyświetl imię i nazwisko pierwszego użytkownika.
first_user = data[0]
print(f"Pierwszy użytkownik: {first_user["name"]}")


# 1. Zadanie 2 – Transformacja danych
#    Data Transformation
# Użyj:
# - pętli for
# - listy
# - słowników
# - append()
# Wykonaj:

# Utwórz nową listę zawierającą tylko wybrane informacje o użytkownikach:
# - id
# - name
# - email
# - city
# Dane powinny mieć następującą strukturę:
# [    {        "id": 1,        "name": "Leanne Graham",        "email": "Sincere@april.biz",        "city": "Gwenborough"    }]



# Powyższy przykład pokazuje tylko jeden rekord. Twoja lista powinna zawierać wszystkich użytkowników.

users = []

for user in data:
    new_user = {
        "id": user["id"],
        "name": user["name"],
        "email": user["email"],
        "city": user["address"]["city"]
    }

    users.append(new_user)

# Zadanie 3 – Zapis JSON
# Data Loading
# Użyj:
# - json
# - pathlib.Path
# - mkdir()
# - json.dump()
# Wykonaj:
# 1. Utwórz katalog data, jeśli jeszcze nie istnieje.
# 2. Zapisz przetworzone dane do data/users.json.
# 3. Zastosuj indent=4, aby plik był czytelny.
# 4. Zadbaj o kodowanie polskich znaków za pomocą ensure_ascii=False.
path = Path("data")
path.mkdir(parents=True, exist_ok=True)

with open("data/users.json", "w", encoding="utf-8") as file:
    json.dump(users, file, indent=4, ensure_ascii=False)


# 1. Zadanie 4 – Weryfikacja
#    Kontrola pipeline'u
# Użyj:
# - Path.read_text()
# - json.loads()
# Wykonaj:
# 1. Odczytaj zapisany plik users.json.
# 2. Wczytaj jego zawartość jako dane Pythona.
# 3. Wyświetl liczbę rekordów.
# 4. Wyświetl nazwę miasta pierwszego użytkownika.
path = Path("data/users.json")

text = path.read_text(encoding="utf-8")

loaded_users = json.loads(text)

print(len(loaded_users))
print(loaded_users[0]["city"])


