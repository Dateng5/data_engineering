import json
# Zadania praktyczne
# Utwórz folder lesson_11_3 i plik main.py.

# Nie podaję rozwiązań – tak jak dotychczas, wykonasz zadania samodzielnie, a ja sprawdzę Twój kod.
# Zadanie 1 – Odczyt JSON
# Utwórz plik customer.json:
# {
#     "id": 1,
#     "name": "Adam",
#     "city": "Warszawa",
#     "age": 32,
#     "active": true
# }


# Wykonaj:
# 1. Zaimportuj moduł json.
# 2. Otwórz plik za pomocą with open().
# 3. Odczytaj dane za pomocą json.load().
# 4. Wyświetl cały obiekt.
# 5. Wyświetl imię klienta.
# 6. Sprawdź typ zmiennej customer.
# 7. Wyświetl wartość active i jej typ.


with open("customer.json", "r") as file:
    customer = json.load(file)

print(customer)
print(customer["name"])
print(type(customer))
print(customer["active"])
print(type(customer["active"]))



# Zadanie 2 – Lista słowników w JSON
# Utwórz plik customers.json:
# {
#     "customers": [
#         {"id": 1, "name": "Adam", "age": 32},
#         {"id": 2, "name": "Anna", "age": 28},
#         {"id": 3, "name": "Piotr", "age": 35},
#         {"id": 4, "name": "Ewa", "age": 26}
#     ]
# }


# Wykonaj:
# 1. Odczytaj dane za pomocą json.load().
# 2. Wyświetl listę klientów.
# 3. Wyświetl imię każdego klienta.
# 4. Wyświetl typ data.
# 5. Wyświetl typ data["customers"].
# 6. Wyświetl typ pojedynczego klienta.


with open("customers.json", "r") as file:
    data = json.load(file)

print(type(data))
print(type(data["customers"]))

for customer in data["customers"]:
    print(customer)
    print(customer["name"])
    print(type(customer))

# Zadanie 3 – Filtrowanie danych
# Wykorzystaj customers.json.

# Wykonaj:
# 1. Odczytaj wszystkich klientów.
# 2. Utwórz pustą listę adult_customers.
# 3. Wybierz klientów, którzy mają co najmniej 30 lat.
# 4. Dodaj ich do listy.
# 5. Wyświetl wynik.
# 6. Wyświetl liczbę wybranych klientów.
# Oczekiwany rezultat: Adam i Piotr.

adult_customers = []

with open("customers.json", "r") as file:
    data = json.load(file)

for customer in data["customers"]:
    if customer["age"] >= 30:
        adult_customers.append(customer)

print(adult_customers)
print(len(adult_customers))



# Zadanie 4 – Zapis JSON
# Przygotuj dane:
# orders = [    {"id": 1, "customer": "Adam", "amount": 250, "status": "completed"},    {"id": 2, "customer": "Anna", "amount": 500, "status": "completed"},    {"id": 3, "customer": "Piotr", "amount": 150, "status": "pending"}]



# Wykonaj:
# 1. Otwórz plik orders.json w trybie "w".
# 2. Zapisz dane za pomocą json.dump().
# 3. Zastosuj indent=4.
# 4. Otwórz ponownie plik.
# 5. Odczytaj dane za pomocą json.load().
# 6. Wyświetl zawartość pliku.


orders = [
    {"id": 1, "customer": "Adam", "amount": 250, "status": "completed"},
    {"id": 2, "customer": "Anna", "amount": 500, "status": "completed"},
    {"id": 3, "customer": "Piotr", "amount": 150, "status": "pending"}
]

with open("orders.json", "w") as file:
    json.dump(orders, file, indent=4)

with open("orders.json", "r") as file:
    data = json.load(file)
print(data)


# Zadanie 5 – JSON String
# Przygotuj tekst:
# json_string = '{"id": 1, "name": "Adam", "amount": 250}'



# Wykonaj:
# 1. Przekonwertuj tekst JSON na słownik Pythona.
# 2. Wyświetl imię klienta.
# 3. Zmień kwotę na 500.
# 4. Przekonwertuj słownik ponownie na tekst JSON.
# 5. Wyświetl wynik i jego typ.


json_string = '{"id": 1, "name": "Adam", "amount": 250}'

customer = json.loads(json_string)

print(customer["name"])
customer["amount"] = 500

new_json_string = json.dumps(customer)

print(new_json_string)
print(type(new_json_string))


# Zadanie 6 – Mini Data Engineering (ETL)
# Utwórz plik orders_etl.json:
# {
#     "orders": [
#         {"id": 1, "customer": "Adam", "amount": 250, "status": "completed"},
#         {"id": 2, "customer": "Anna", "amount": 500, "status": "completed"},
#         {"id": 3, "customer": "Piotr", "amount": 150, "status": "pending"},
#         {"id": 4, "customer": "Ewa", "amount": 700, "status": "completed"},
#         {"id": 5, "customer": "Tomasz", "amount": 100, "status": "rejected"}
#     ]
# }


# Wykonaj:
# 1. Odczytaj dane za pomocą json.load().
# 2. Utwórz pustą listę completed_orders.
# 3. Wybierz wyłącznie zamówienia ze statusem "completed".
# 4. Dodaj wybrane zamówienia do listy.
# 5. Oblicz liczbę zakończonych zamówień.
# 6. Oblicz całkowity przychód.
# 7. Zapisz przefiltrowane zamówienia do pliku completed_orders.json za pomocą json.dump().
# 8. Zastosuj indent=4.
# 9. Wyświetl liczbę zamówień i całkowity przychód.
# Oczekiwany wynik:
# - Liczba zakończonych zamówień: 3
# - Całkowity przychód: 1450

completed_orders = []

with open("orders_etl.json", "r") as file:
    data = json.load(file)

for order in data["orders"]:
    if order["status"] == "completed":
        completed_orders.append(order)

total_amount = sum(order["amount"] for order in completed_orders)
total_orders = len(completed_orders)

with open("completed_orders.json", "w") as file:
    json.dump(completed_orders, file, indent=4)

print(f"Liczba zakończonych zamówień: {total_orders}")
print(f"Całkowity przychód: {total_amount}")
