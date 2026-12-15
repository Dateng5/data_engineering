orders = [
    {"order_id": 1, "amount": 250},
    {"order_id": 2, "amount": -150},
    {"order_id": 3, "amount": 400},
    {"order_id": 4, "amount": "300"},
    {"order_id": 5, "amount": 0},
    {"order_id": 6, "amount": 120},
]
# Wykonaj:
# 1. Utwórz funkcję validate_order(order), która sprawdzi, czy pojedyncze zamówienie jest poprawne.
# 2. Funkcja powinna zwracać True lub False.

def validate_order(order):
    return(
        isinstance(order["order_id"], int)
        and not isinstance(order["order_id"], bool)
        and isinstance(order["amount"], (int, float))
        and not isinstance(order["amount"], bool)
        and order["amount"] > 0
    )

is_valid = validate_order(orders[1])
print(is_valid)
# 3. Utwórz listę valid_orders, która będzie zawierała wyłącznie poprawne zamówienia.
# 4. Utwórz listę invalid_orders, która będzie zawierała niepoprawne zamówienia.
# 5. Wyświetl:
#    - liczbę poprawnych zamówień,
#    - liczbę niepoprawnych zamówień,
#    - sumę wartości amount poprawnych zamówień.
# Reguły walidacji:
# - order_id musi być typu int, ale nie może być bool.
# - amount musi być typu int lub float, ale nie może być bool.
# - amount musi być większe od zera.
def partition_orders(orders):
    valid_orders = []
    invalid_orders = []
    
    for order in orders:
        is_valid = validate_order(order)

        if is_valid:
            valid_orders.append(order)
        else:
            invalid_orders.append(order)
    return valid_orders, invalid_orders

valid_orders, invalid_orders = partition_orders(orders)
valid_amount = sum(
    order["amount"]
    for order in valid_orders
)

print(f"Liczba poprawnych zamówień: {len(valid_orders)}")
print(f"Liczba niepoprawnych zamówień: {len(invalid_orders)}")
print(f"Suma wartości poprawnych zamówień: {valid_amount}")

