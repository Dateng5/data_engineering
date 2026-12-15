# 2. Plik calculations.py
# Utwórz funkcję:
# def calculate_total_revenue(orders):    pass

# Wykonaj:
# 1. Funkcja otrzymuje listę zamówień.
# 2. Oblicza sumę kwot wszystkich zamówień.
# 3. Zwraca całkowity przychód.

def calculate_total_revenue(orders):
    # amounts = list(map(lambda order: order["amount"], orders))
    amounts = [order["amount"] for order in orders]
    total_revenue = sum(amounts)
    return total_revenue

