# 3. Plik main.py
# Przygotuj dane:
# orders = [    {"id": 1, "amount": 250},    {"id": 2, "amount": "abc"},    {"id": 3, "amount": 500}]
# Wykonaj:
# 1. Zaimportuj funkcję validate_order z modułu validators.
# 2. Zaimportuj funkcję calculate_total_revenue z modułu calculations.
# 3. Utwórz dwie puste listy:
#    - correct_orders
#    - rejected_orders
# 4. Przejdź pętlą for po wszystkich zamówieniach.
# 5. Wykorzystaj try/except, aby błędne zamówienia nie przerywały przetwarzania pozostałych.
# 6. Jeśli zamówienie jest poprawne, dodaj je do correct_orders.
# 7. Jeśli wystąpi ValueError, dodaj zamówienie do rejected_orders.
# 8. Wykorzystaj calculate_total_revenue() do obliczenia sumy poprawnych zamówień.
# 9. Wyświetl:
#    - poprawne zamówienia,
#    - odrzucone zamówienia,
#    - całkowity przychód.
from validators import validate_order
from calculations import calculate_total_revenue

orders = [
    {"id": 1, "amount": 250},
    {"id": 2, "amount": "abc"},
    {"id": 3, "amount": 500}
]



correct_orders = []
rejected_orders = []

for order in orders:
    try:
        validate_order(order)
        correct_orders.append(order)
    except ValueError as error:
        print(f"Wystąpił błąd: {error}")
        rejected_orders.append(order)

print(f"Prawidłowe zamówienia: {correct_orders}")
print(f"Odrzucone zamównienia: {rejected_orders}")
print(f"Całkowity przychód: {calculate_total_revenue(correct_orders)}")