# W pliku validators.py:
# 1. Utwórz funkcję validate_order(order).
# 2. Sprawdź, czy amount można przekonwertować na float.
# 3. Jeśli kwota jest mniejsza lub równa zero, zgłoś ValueError.
# 4. Jeśli zamówienie jest poprawne, zwróć True.

def validate_order(order):
    try:
        amount = float(order["amount"])
    except ValueError:
        raise ValueError("Nie można przekonwertować wartości")
    if amount <= 0:
        raise ValueError("Kwota musi być większa od zera")


