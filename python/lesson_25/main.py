# 4. Zadania praktyczne
# Utwórz folder lesson_23 i plik main.py.

# Będziemy pracować na przykładowych zamówieniach, tak jak w rzeczywistym pipeline'ie danych.
# Zadanie 1 – wykrywanie brakujących wartości
# Użyj:
# - None
# - pętli for
# - if
# - items()
# Wykonaj:

# Przygotuj dane:
# orders = [    {"order_id": 1, "customer_id": 101, "amount": 250},    {"order_id": 2, "customer_id": None, "amount": 150},    {"order_id": 3, "customer_id": 103, "amount": None},    {"order_id": 4, "customer_id": 104, "amount": 400},    {"order_id": 5, "customer_id": None, "amount": 300}]

orders = [
    {"order_id": 1, "customer_id": 101, "amount": 250},
    {"order_id": 2, "customer_id": None, "amount": 150},
    {"order_id": 3, "customer_id": 103, "amount": None},
    {"order_id": 4, "customer_id": 104, "amount": 400},
    {"order_id": 5, "customer_id": None, "amount": 300}
]

# 1. Przejdź przez wszystkie zamówienia.
# 2. Sprawdź, czy którekolwiek pole ma wartość None.


none_orders = [
    order 
    for order in orders
    if None in order.values()
    ]

print(none_orders)

for order in orders:
    for key, value in order.items():
        if value is None:
            print(order["order_id"], key)

# 3. Wyświetl order_id zamówień zawierających brakujące wartości.

none_orders_ids = [order["order_id"]
               for order in none_orders
               ]
print(none_orders_ids)

# 4. Policz, ile takich zamówień występuje.

none_oders_count = len(none_orders)

print(none_oders_count)

print("------------------Zadanie 2--------------------------")

# Zadanie 2 – wykrywanie duplikatów
# Użyj:
# - set()
# - pętli for
# - if
# Wykonaj:

# Przygotuj dane:
# orders = [    {"order_id": 1, "amount": 250},    {"order_id": 2, "amount": 150},    {"order_id": 3, "amount": 400},    {"order_id": 2, "amount": 150},    {"order_id": 5, "amount": 300},    {"order_id": 3, "amount": 400}]

orders = [
    {"order_id": 1, "amount": 250},
    {"order_id": 2, "amount": 150},
    {"order_id": 3, "amount": 400},
    {"order_id": 2, "amount": 150},
    {"order_id": 5, "amount": 300},
    {"order_id": 3, "amount": 400}
]

# 1. Utwórz pusty zbiór na identyfikatory.
# 2. Przejdź przez wszystkie zamówienia.
# 3. Sprawdź, czy order_id znajduje się już w zbiorze.
# 4. Jeżeli tak – wykryj duplikat.
# 5. Jeżeli nie – dodaj identyfikator do zbioru.

unique_order_ids = set()
duplicated_ids = set()

for order in orders:
    if order["order_id"] not in unique_order_ids:
        unique_order_ids.add(order["order_id"])
    else:
        duplicated_ids.add(order["order_id"])

print(unique_order_ids)       
print(duplicated_ids)


print("------------------Zadanie 3--------------------------")
# Zadanie 3 – walidacja danych
# Użyj:
# - isinstance()
# - if
# - operatorów porównania
# - and
# Przygotuj dane:
# orders = [    {"order_id": 1, "amount": 250},    {"order_id": 2, "amount": -150},    {"order_id": 3, "amount": 400},    {"order_id": 4, "amount": "300"},    {"order_id": 5, "amount": 0}]

orders = [
    {"order_id": 1, "amount": 250},
    {"order_id": 2, "amount": -150},
    {"order_id": 3, "amount": 400},
    {"order_id": 4, "amount": "300"},
    {"order_id": 5, "amount": 0},
    {"order_id": True, "amount": 100},
    {"order_id": 6, "amount": False},
]

# Przyjmij następujące reguły biznesowe:
# - order_id musi być liczbą całkowitą.
# - amount musi być liczbą (int lub float).
# - amount musi być większe od zera.
# - bool nie jest akceptowany jako liczba, mimo że w Pythonie bool jest podtypem int.
# Wykonaj:
# 1. Sprawdź poprawność każdego zamówienia.
# 2. Wyświetl order_id nieprawidłowych rekordów.
# 3. Policz liczbę nieprawidłowych zamówień.


is_valid = all(
    isinstance(order["order_id"], int)
    and not isinstance(order["order_id"], bool)
    and isinstance(order["amount"], (int, float))
    and not isinstance(order["amount"], bool)
    and order["amount"] > 0
    for order in orders
)

invalid_orders = [
    order
    for order in orders
    if(
        isinstance(order["order_id"], bool)
        or not isinstance(order["order_id"], int)
        or isinstance(order["amount"], bool)
        or not isinstance(order["amount"], (int, float))
        or order["amount"] <= 0
    )
]

invalid_orders_v2 = [
    order
    for order in orders
    if(
        type(order["order_id"]) is not int
        or type(order["amount"]) not in (int, float)
        or order["amount"] <= 0
    )
]

invalid_order_ids = [
    order["order_id"] 
    for order in invalid_orders
    ]

total_invalid_orders = len(invalid_order_ids)

print(invalid_order_ids)
print(total_invalid_orders)