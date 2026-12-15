# Zadanie 1 – tworzenie klasy
# 1. Utwórz klasę Customer.
# 2. Dodaj metodę __init__().
# 3. Przyjmij parametry name i city.
# 4. Zapisz je jako atrybuty obiektu.
# 5. Utwórz dwóch klientów:
#    - Adam, Warszawa
#    - Anna, Krakow
# 6. Wyświetl imiona i miasta obu klientów.

# Zadanie 2 – metody
# Rozbuduj klasę Customer:
# 1. Dodaj metodę introduce().
# 2. Metoda ma zwracać tekst w formacie: Customer Adam lives in Warszawa.
# 3. Wywołaj metodę dla obu klientów.


class Customer:
    def __init__(self, name, city):
        self.name = name
        self.city = city

    def introduce(self):
        return f"Customer {self.name} lives in {self.city}"

customer1 = Customer("Adam", "Warszawa")
customer2 = Customer("Anna", "Kraków")

print(customer1.name)
print(customer1.city)
print(customer1.introduce())

print(customer2.name)
print(customer2.city)
print(customer2.introduce())


# Zadanie 3 – klasa Order
# 1. Utwórz klasę Order.
# 2. W konstruktorze przyjmij order_id, amount i status.
# 3. Zapisz wszystkie wartości jako atrybuty.
# 4. Dodaj metodę is_completed(), która zwraca True, jeśli status zamówienia to "completed", w przeciwnym razie False.
# 5. Utwórz trzy zamówienia o różnych statusach.
# 6. Wyświetl wynik metody dla każdego zamówienia.

class Order:
    def __init__(self, order_id, amount, status):
        self.order_id = order_id
        self.amount = amount
        self.status = status

    def is_completed(self):
        return self.status == "completed"

order1 = Order(0, 150, "completed")
order2 = Order(1, 250, "pending")
order3 = Order(2, 350, "rejected")

print(order1.is_completed())
print(order2.is_completed())
print(order3.is_completed())


# Zadanie 4 – Mini Data Engineering
# Utwórz klasę OrderProcessor.

# Wykonaj:
# 1. W konstruktorze przyjmij listę zamówień.
# 2. Zapisz ją jako self.orders.
# 3. Utwórz metodę get_completed_orders(), która zwraca tylko zamówienia ze statusem "completed".
# 4. Utwórz metodę calculate_revenue(), która oblicza sumę amount wyłącznie dla zakończonych zamówień.
# 5. Utwórz obiekt klasy i przetestuj obie metody.
# Dane:
# orders = [    {"id": 1, "amount": 250, "status": "completed"},    {"id": 2, "amount": 500, "status": "pending"},    {"id": 3, "amount": 150, "status": "completed"},    {"id": 4, "amount": 700, "status": "completed"},    {"id": 5, "amount": 300, "status": "rejected"}]

# Oczekiwany przychód: 1100.


class OrderProcessor:
    def __init__(self, orders):
        self.orders = orders

    def get_completed_orders(self):
        return [
            order for order in self.orders
            if order["status"] == "completed"
            ]

    def calculate_revenue(self):
        completed_orders = self.get_completed_orders()
        return sum(
            order["amount"] for order in completed_orders
            )

orders = [
    {"id": 1, "amount": 250, "status": "completed"},
    {"id": 2, "amount": 500, "status": "pending"},
    {"id": 3, "amount": 150, "status": "completed"},
    {"id": 4, "amount": 700, "status": "completed"},
    {"id": 5, "amount": 300, "status": "rejected"}
]

processor = OrderProcessor(orders)

completed = processor.get_completed_orders()
revenue = processor.calculate_revenue()

print(completed)
print(revenue)