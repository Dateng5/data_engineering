# Zadania praktyczne
# Utwórz folder lesson_11_2 i plik main.py.
# Zadanie 1 – Odczyt CSV
# Utwórz plik customers.csv:
# id,name,city,age
# 1,Adam,Warszawa,32
# 2,Anna,Krakow,28
# 3,Piotr,Gdansk,35
# 4,Ewa,Poznan,26


# Wykonaj:
# 1. Zaimportuj moduł csv.
# 2. Otwórz plik za pomocą with open().
# 3. Odczytaj dane za pomocą csv.reader().
# 4. Wyświetl wszystkie wiersze.
# 5. Pomijając nagłówek, wyświetl tylko dane klientów.

import csv

with open("customers.csv", "r") as file:
    reader = csv.reader(file)
    next(reader)
    for row in reader:
        print(row)

# Zadanie 2 – DictReader
# Wykorzystaj ten sam plik.

# Wykonaj:
# 1. Odczytaj dane za pomocą csv.DictReader().
# 2. Wyświetl imię każdego klienta.
# 3. Wyświetl miasto każdego klienta.
# 4. Wyświetl wiek każdego klienta.
# 5. Sprawdź typ zmiennej row.

with open("customers.csv", "r") as file:
    reader = csv.DictReader(file)


    for row in reader:
        print(f"Klient {row['name']} mieszka w: {row['city']}. Wiek klienta: {row['age']} lata")
        print(type(row))


# Zadanie 3 – Filtrowanie danych
# Wykorzystaj csv.DictReader().

# Wykonaj:
# 1. Odczytaj wszystkich klientów.
# 2. Utwórz pustą listę adult_customers.
# 3. Przekonwertuj wiek na int.
# 4. Dodaj do listy klientów, którzy mają co najmniej 30 lat.
# 5. Wyświetl wynik.
# Oczekiwany rezultat: Adam i Piotr.

adult_customers = []

with open("customers.csv", "r") as file:
    reader = csv.DictReader(file)

    for customer in reader:
        customer["age"] = int(customer["age"])
        if customer["age"] >= 30:
            adult_customers.append(customer)
print(adult_customers)

# Zadanie 4 – Zapis CSV
# Przygotuj dane:
# orders = [    {"id": 1, "customer": "Adam", "amount": 250},    {"id": 2, "customer": "Anna", "amount": 500},    {"id": 3, "customer": "Piotr", "amount": 150}]



# Wykonaj:
# 1. Otwórz plik orders.csv w trybie "w".
# 2. Wykorzystaj csv.DictWriter().
# 3. Ustaw kolumny id, customer, amount.
# 4. Zapisz nagłówki.
# 5. Zapisz wszystkie zamówienia.
# 6. Otwórz ponownie plik i odczytaj jego zawartość.


orders = [
    {"id": 1, "customer": "Adam", "amount": 250},
    {"id": 2, "customer": "Anna", "amount": 500},
    {"id": 3, "customer": "Piotr", "amount": 150}
]

with open("orders.csv", "w", newline="") as file:
    fieldnames = ["id", "customer", "amount"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(orders)

with open("orders.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row)


# Zadanie 5 – Mini Data Engineering (ETL)
# Przygotuj plik orders.csv z danymi:
# id,customer,amount,status
# 1,Adam,250,completed
# 2,Anna,500,completed
# 3,Piotr,150,pending
# 4,Ewa,700,completed
# 5,Tomasz,100,rejected


# Wykonaj:
# 1. Odczytaj dane za pomocą csv.DictReader().
# 2. Utwórz pustą listę completed_orders.
# 3. Przekonwertuj amount na float.
# 4. Dodaj do listy wyłącznie zamówienia ze statusem "completed".
# 5. Oblicz liczbę poprawnie zakończonych zamówień.
# 6. Oblicz całkowity przychód z zamówień zakończonych.
# 7. Zapisz przefiltrowane zamówienia do pliku completed_orders.csv, wykorzystując csv.DictWriter().
# Oczekiwany wynik:
# - Liczba zakończonych zamówień: 3.
# - Całkowity przychód: 1450.

completed_orders = []
total_amount = 0

with open("orders2.csv", "r") as file:
    reader = csv.DictReader(file)

    for order in reader:
        if order["status"] == "completed":
            order["amount"] = float(order["amount"])
            completed_orders.append(order)

# for order in completed_orders:
#     total_amount += order["amount"]

total_amount = sum(order["amount"] for order in completed_orders)

with open("completed_orders.csv", "w", newline="") as file:
    fieldnames = ["id","customer","amount","status"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(completed_orders)

print(f"Liczba zakończonych zamówień {len(completed_orders)}")
print(f"Całkowity przychód {total_amount}")