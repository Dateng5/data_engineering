# Zadanie 1 – Lista
# Utwórz listę:
products = ["Laptop", "Mouse", "Keyboard"]

# Wykonaj:
# 1. Wyświetl pierwszy element.
print(products[0])
# 2. Dodaj "Monitor" na końcu.
products.append("Monitor")
# 3. Zmień "Mouse" na "Gaming Mouse".
products[1] = "Gaming Mouse"
# 4. Usuń "Keyboard".
products.remove("Keyboard")
# 5. Wyświetl całą listę.
print(products)

# Zadanie 2 – Tuple

# Utwórz tuple:
temperatures = (18, 21, 25, 19, 23)



# Wykonaj:
# 1. Wyświetl trzeci element.
print(temperatures[2])
# 2. Wyświetl dwa pierwsze elementy.
print(temperatures[:2])
# 3. Spróbuj zmienić pierwszy element na 20 i sprawdź, co się stanie.
# temperatures[0] = 20
# TypeError: 'tuple' object does not support item assignment

# Zadanie 3 – Set

# Utwórz zbiór:
customer_ids = {101, 102, 103, 101, 102, 104}


# Wykonaj:
# 1. Wyświetl zbiór.
print(customer_ids)
# 2. Dodaj 105.
customer_ids.add(105)
# 3. Usuń 103.
customer_ids.remove(103)
# 4. Sprawdź, ile unikalnych identyfikatorów pozostało.
print(customer_ids)
# {101, 102, 104, 105}


# Zadanie 4 – Dict

# Utwórz słownik:
customer = {
    "id": 101,
    "name": "Adam",
    "city": "Warszawa"
}

# Wykonaj:
# 1. Wyświetl imię klienta.
print(customer["name"])
# 2. Dodaj klucz "email" z wartością "adam@example.com".
customer["email"] = "adam@example.com"
# 3. Zmień miasto na "Kraków".
customer["city"] = "Kraków"
# 4. Dodaj klucz "active" z wartością True.
customer["active"] = True
# 5. Wyświetl wszystkie pary klucz-wartość za pomocą pętli.
for key, value in customer.items():
    print(key, value)

# Zadanie 5 – Data Engineering

# Masz następujące dane:

orders = [
    {"order_id": 1, "amount": 250, "status": "completed"},
    {"order_id": 2, "amount": 0, "status": "pending"},
    {"order_id": 3, "amount": 150, "status": "completed"},
    {"order_id": 4, "amount": -50, "status": "rejected"},
    {"order_id": 5, "amount": 300, "status": "completed"}
]

# Wykonaj:
# 1. Wyświetl wszystkie zamówienia.
print(orders)
# 2. Wyświetl wyłącznie zamówienia ze statusem "completed".
for order in orders:
    if order["status"] == "completed":
        print(order) 
    
# 3. Oblicz sumę kwot zamówień ze statusem "completed".
total_price = 0
for order in orders:
    if order["status"] == "completed":
        total_price += order["amount"]
print(total_price)

# 4. Utwórz zbiór zawierający wszystkie unikalne statusy zamówień.
unique_statuses = set()
for order in orders:
    unique_statuses.add(order["status"])
print(unique_statuses)
#{'pending', 'completed', 'rejected'}

completed_orders = []
total_price = 0
unique_statuses = set()

for order in orders:

    # Zbieranie statusów
    unique_statuses.add(order["status"])

    # Filtrowanie i sumowanie
    if order["status"] == "completed":
        completed_orders.append(order)
        total_price += order["amount"]

print("Completed orders:", completed_orders)
print("Total price:", total_price)
print("Unique statuses:", unique_statuses)