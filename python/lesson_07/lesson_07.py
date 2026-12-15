# Zadanie 1 – scope
# Utwórz zmienną globalną:
tax_rate = 0.23

# Wykonaj:
# 1. Utwórz funkcję calculate_tax(price).
# 2. Wykorzystaj w niej globalną zmienną tax_rate.
# 3. Zwróć obliczony podatek.
# 4. Wywołaj funkcję dla kwoty 1000.

def calculate_tax(price):
    return price * tax_rate

tax_price = calculate_tax(1000)
print(tax_price)

# Zadanie 2 – global i nonlocal
# 1. Utwórz zmienną counter = 0.
# 2. Utwórz funkcję increase_counter(), która zwiększy globalny licznik o 1.
# 3. Wywołaj ją trzy razy.
# 4. Wyświetl wynik.
counter = 0

def increase_counter():
    global counter
    counter += 1


increase_counter()
increase_counter()
increase_counter()

print(counter)

# Następnie utwórz funkcję zagnieżdżoną, w której wykorzystasz nonlocal do zwiększenia lokalnego licznika.
def outer_function():
    counter = 0
    def inner_function():
        nonlocal counter
        counter += 1
        print(counter)
    inner_function()
    inner_function()
    inner_function()
outer_function()

# Zadanie 3 – mutowalność
# Utwórz listę:
customers = ["Adam", "Anna", "Jan"]

# Wykonaj:
# 1. Utwórz funkcję add_customer(customer_list, name).
# 2. Funkcja powinna dodawać klienta do listy.
# 3. Wywołaj ją dla klienta "Piotr".
# 4. Wyświetl oryginalną listę.
# 5. Utwórz kopię listy.
# 6. Dodaj do kopii klienta "Ewa".
# 7. Wyświetl obie listy.

def add_customers(customer_list, name):
    customer_list.append(name)

add_customers(customers, "Piotr")
print(customers)
copy_customers = customers.copy()
add_customers(copy_customers, "Ewa")
print(customers)
print(copy_customers)

# Zadanie 4 – lambda i sorted
# Utwórz listę zamówień:
orders = [
    {"id": 1, "amount": 250},
    {"id": 2, "amount": 100},
    {"id": 3, "amount": 500},
    {"id": 4, "amount": 150}
]
# Wykonaj:
# 1. Posortuj zamówienia rosnąco według amount.
# 2. Posortuj zamówienia malejąco według amount.
# 3. Wykorzystaj lambda.

ascending_order = sorted(orders,
                         key=lambda order: order["amount"])
descending_order = sorted(orders,
                          key=lambda order: order["amount"],
                          reverse=True)
print(ascending_order)
print(descending_order)

# Zadanie 5 – map i filter
# Utwórz listę:
prices = [100, 250, 50, 500, 150]

# Wykonaj:
# 1. Za pomocą map() zwiększ każdą cenę o 23%.
# 2. Za pomocą filter() wybierz ceny większe lub równe 150.
# 3. Wyniki zamień na listy.

tax_prices = list(map(lambda price: price * (1 + 0.23), prices))
filtered_prices = list(filter(lambda price: price >= 150, prices))
print(tax_prices)
print(filtered_prices)

# 4. Wykonaj te same operacje za pomocą list comprehension.

tax_prices = [price * (1+ 0.23) for price in prices]
filtered_prices = [price for price in prices if price >= 150]
print(tax_prices)
print(filtered_prices)


# Zadanie 6 – mini Data Engineering
# Masz dane zamówień:
orders = [
    {"id": 1, "amount": 250, "status": "completed"},
    {"id": 2, "amount": 100, "status": "pending"},
    {"id": 3, "amount": 500, "status": "completed"},
    {"id": 4, "amount": 150, "status": "cancelled"},
    {"id": 5, "amount": 300, "status": "completed"}
]
# Wykonaj:
# 1. Utwórz funkcję get_completed_orders(), która przyjmuje listę zamówień.
# 2. Wykorzystaj filter() i lambda, aby wybrać zamówienia ze statusem "completed".
# 3. Utwórz funkcję calculate_total_revenue(), która obliczy sumę amount dla zakończonych zamówień.
# 4. Wykorzystaj map() do utworzenia listy samych kwot zakończonych zamówień.
# 5. Wyświetl:
#    - liczbę zakończonych zamówień,
#    - listę ich kwot,
#    - całkowity przychód.

def get_completed_orders(order_list):
    return list(filter(lambda order: order["status"] == "completed", order_list))

def calculate_total_revenue(order_list):
    completed_amount = list(map(lambda order: order["amount"], get_completed_orders(order_list)))
    total_amount = sum(completed_amount)
    return completed_amount, total_amount

completed_orders = get_completed_orders(orders)
completed_amount, total_amount = calculate_total_revenue(orders)

print(len(completed_orders))
print(completed_amount)
print(total_amount)
