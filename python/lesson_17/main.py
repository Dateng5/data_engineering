# Zadanie 1 – @property
# Utwórz klasę Employee.

# Wykonaj:
# 1. Konstruktor przyjmuje name i salary.
# 2. Zapisz name jako publiczny atrybut.
# 3. Zapisz salary jako _salary.
# 4. Utwórz właściwość salary z wykorzystaniem @property.
# 5. Utwórz setter salary.
# 6. Setter powinien sprawdzać, czy wynagrodzenie jest większe od zera.
# 7. Jeśli wynagrodzenie jest nieprawidłowe, zgłoś ValueError.
# Utwórz obiekt:
# - name: Adam
# - salary: 12000
# Następnie:
# - wyświetl wynagrodzenie,
# - zmień je na 15000,
# - ponownie wyświetl wynagrodzenie,
# - spróbuj przypisać -5000.

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self._salary = salary

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        if value <= 0:
            raise ValueError("Value must be greater than 0")
        self._salary = value

employee = Employee("Adam", 12000)

print(employee.salary)

employee.salary = 15000

print(employee.salary)

# employee.salary = -5000

# Zadanie 2 – @classmethod
# Utwórz klasę DatabaseConfig.

# Wykonaj:
# 1. Konstruktor przyjmuje host, port i database.
# 2. Zapisuje je jako atrybuty obiektu.
# 3. Utwórz metodę klasową from_dict().
# 4. Metoda otrzymuje słownik z konfiguracją.
# 5. Metoda powinna utworzyć i zwrócić nowy obiekt klasy.
# Dane:
# config_data = {    "host": "localhost",    "port": 5432,    "database": "ny_taxi"}



# Utwórz obiekt za pomocą from_dict() i wyświetl wszystkie trzy atrybuty.

class DatabaseConfig:
    def __init__(self, host, port, database):
        self.host = host
        self.port = port
        self.database = database

    @classmethod
    def from_dict(cls, config):
        return cls(
            config["host"],
            config["port"],
            config["database"]
        )


config_data = {
    "host": "localhost",
    "port": 5432,
    "database": "ny_taxi"
}


db_config = DatabaseConfig.from_dict(config_data)
print(db_config.host)
print(db_config.port)
print(db_config.database)


# Zadanie 3 – @staticmethod
# Utwórz klasę DataValidator.

# Wykonaj:
# 1. Utwórz statyczną metodę validate_amount(amount).
# 2. Jeśli kwota jest większa od zera, zwróć True.
# 3. W przeciwnym przypadku zwróć False.
# Sprawdź wartości:
# amounts = [250, 500, -100, 0, 750]
# Wykorzystaj pętlę for do sprawdzenia każdej wartości.

class DataValidator:
    @staticmethod
    def validate_amount(amount):
        return amount > 0

amounts = [250, 500, -100, 0, 750]

for amount in amounts:
    print(DataValidator.validate_amount(amount))



# Zadanie 4 – mini Data Engineering
# Utwórz klasę OrderProcessor.

# Wykonaj:
# 1. Konstruktor przyjmuje listę orders.
# 2. Zapisuje ją jako atrybut obiektu.
# 3. Utwórz metodę get_completed_orders(), która zwraca zamówienia ze statusem "completed".
# 4. Utwórz metodę calculate_revenue(), która oblicza sumę kwot zakończonych zamówień.
# 5. Utwórz statyczną metodę validate_amount(amount), która sprawdza, czy kwota jest większa od zera.
# 6. Utwórz właściwość orders_count, która zwraca liczbę wszystkich zamówień.
# Dane testowe:
# orders = [    {"id": 1, "amount": 250, "status": "completed"},    {"id": 2, "amount": 500, "status": "pending"},    {"id": 3, "amount": 150, "status": "completed"},    {"id": 4, "amount": 700, "status": "completed"},    {"id": 5, "amount": 300, "status": "rejected"}]



# Oczekiwany wynik:
# - Liczba wszystkich zamówień: 5
# - Liczba zakończonych zamówień: 3
# - Całkowity przychód: 1100
# - Walidacja kwoty 250: True
# - Walidacja kwoty -100: False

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

    @staticmethod 
    def validate_amount(amount):
        return amount > 0
    
    @property
    def orders_count(self):
        return len(self.orders)


orders = [
    {"id": 1, "amount": 250, "status": "completed"},
    {"id": 2, "amount": 500, "status": "pending"},
    {"id": 3, "amount": 150, "status": "completed"},
    {"id": 4, "amount": 700, "status": "completed"},
    {"id": 5, "amount": 300, "status": "rejected"}
]

order_processor = OrderProcessor(orders)

total_orders = order_processor.orders_count
total_completed_orders = len(order_processor.get_completed_orders())
total_revenue = order_processor.calculate_revenue()
validate_amount1 = order_processor.validate_amount(250)
validate_amount2 = order_processor.validate_amount(-100)

print(f"Liczba wszystkich zamówień: {total_orders}")
print(f"Liczba zakończonych zamówień: {total_completed_orders}")
print(f"Całkowity przychód: {total_revenue}") 
print(f"Walidacja kwoty 250: {validate_amount1}")
print(f"Walidacja kwoty -100: {validate_amount2}")