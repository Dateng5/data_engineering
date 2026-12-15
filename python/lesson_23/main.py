# Zadanie 1 – Obsługa błędów HTTP

# Użyj:
# - requests.get()
# - try
# - except
# - response.raise_for_status()
# Wykonaj:
# 1. Wyślij zapytanie do poprawnego endpointu:
   
#    https://jsonplaceholder.typicode.com/users
# 2. Obsłuż wyjątek requests.exceptions.RequestException.
# 3. Jeżeli wystąpi błąd, wyświetl komunikat.
# 4. Jeżeli zapytanie się powiedzie, wyświetl liczbę użytkowników.

# Zadanie 2 – Obsługa różnych błędów

# Użyj:
# - requests.exceptions.Timeout
# - requests.exceptions.ConnectionError
# - requests.exceptions.HTTPError
# - try / except
# Wykonaj:

# Napisz kod, który obsłuży trzy sytuacje:
# 1. Timeout – przekroczenie czasu oczekiwania.
# 2. ConnectionError – problem z połączeniem.
# 3. HTTPError – błąd odpowiedzi HTTP.
# Wskazówka: wykorzystaj timeout=0.001 przy zapytaniu do API, aby spróbować wywołać timeout. Nie ma gwarancji, że się uda – zależy to od szybkości połączenia.

# Nie musisz wywoływać wszystkich trzech błędów jednocześnie. Możesz przygotować osobne próby.
from pathlib import Path
import requests
import json

def change_data(data):
    new_data = []
    for user in data:
        new_user = {
            "id": user["id"],
            "name": user["name"],
            "email": user["email"],
            "city": user["address"]["city"]
        }
        new_data.append(new_user)
    return new_data


try:
    response = requests.get("https://jsonplaceholder.typicode.com/users", timeout=30)
    response.raise_for_status()
except requests.exceptions.Timeout:
    print("Przekroczono czas oczekiwnaia")
except requests.exceptions.ConnectionError:
    print("Problem z połączeniem")
except requests.exceptions.HTTPError:
    print("Błąd odpowiedzi HTTP")
except requests.exceptions.RequestException:
    print("Wystąpił błąd")
else:
    users = change_data(response.json())
    print(len(users))

# Zadanie 3 – Walidacja danych

# Użyj:
# - if
# - raise ValueError
# - try / except
# Wykonaj:

# Przygotuj przykładowy słownik:
# user = {    "id": 1,    "name": "Adam",    "email": "adam@example.com"}



# Następnie:
# 1. Sprawdź, czy istnieją pola id, name i email.
# 2. Jeżeli któregoś brakuje, zgłoś ValueError.
# 3. Obsłuż ten wyjątek.
# 4. Przetestuj kod również na słowniku bez pola email.

user = {
    "id": 1,
    "name": "Adam",
    "email": "adam@example.com"
}

user2 = {
    "id": 1,
    "name": "Adam"
}


required_keys = ["id", "name", "email"]

try:
    for key in required_keys:
        if key not in user2:
            raise ValueError("Brak klucza: " + key)
    print("Wymagane klucze istnieją")
except ValueError as e:
    print(f"Wystąpił błąd walidacji: {e}")

    

# Zadanie 4 – Połączenie wszystkiego
# Mini-projekt
# Napisz funkcję fetch_users(), która:
# 1. Pobierze użytkowników z API JSONPlaceholder.
# 2. Ustawi timeout na 10 sekund.
# 3. Sprawdzi status HTTP.
# 4. Przetworzy odpowiedź JSON.
# 5. Sprawdzi, czy otrzymane dane są listą.
# 6. Obsłuży błędy związane z zapytaniem HTTP.
# 7. Zwróci listę użytkowników, jeżeli wszystko przebiegnie poprawnie.
# Nie zapisuj jeszcze danych do pliku. Skupiamy się na bezpiecznym pobieraniu danych.

def fetch_users(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        response_json = response.json()
        if not isinstance(response_json, list):
            raise TypeError("Nieprawidłowy typ")
    except TypeError as e:
        print(f"wystąpił błąd {e}")
    except requests.exceptions.Timeout:
        print("Przekroczono czas oczekiwnaia")
    except requests.exceptions.ConnectionError:
        print("Problem z połączeniem")
    except requests.exceptions.HTTPError:
        print("Błąd odpowiedzi HTTP")
    except requests.exceptions.RequestException:
        print("Błąd")
    else:
        return response_json

userss = fetch_users("https://jsonplaceholder.typicode.com/users")
