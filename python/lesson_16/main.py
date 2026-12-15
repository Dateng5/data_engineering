# Zadanie 1 – dziedziczenie
# Utwórz klasę bazową:

# Employee

# Wykonaj:
# 1. Utwórz konstruktor przyjmujący name i salary.
# 2. Zapisz oba parametry jako atrybuty obiektu.
# 3. Utwórz metodę introduce(), która zwróci imię pracownika.
# Następnie utwórz klasę:

# DataEngineer

# Wykonaj:
# 1. Dziedzicz po Employee.
# 2. Dodaj atrybut programming_language.
# 3. Wykorzystaj super() do wywołania konstruktora klasy bazowej.
# 4. Utwórz metodę show_language(), która zwróci język programowania.
# Utwórz obiekt:
# - name: Adam
# - salary: 12000
# - programming_language: Python
# Wyświetl wszystkie trzy informacje.

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def introduce(self):
        return f"Employee name: {self.name}"

class DataEngineer(Employee):
    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language

    def show_language(self):
        return f"Programming Language: {self.programming_language}"

employee = DataEngineer("Adam", "12000", "Python")

print(employee.name)
print(employee.salary)
print(employee.programming_language)


# Zadanie 2 – nadpisywanie metod
# Utwórz klasę bazową:

# DataExtractor

# Wykonaj:

# 1. Utwórz metodę extract(), która zwróci tekst "Extracting data".

# Następnie utwórz dwie klasy:
# - CSVExtractor
# - APIExtractor
# Obie mają dziedziczyć po DataExtractor.

# Każda powinna nadpisywać metodę extract():
# - CSVExtractor → "Extracting CSV data"
# - APIExtractor → "Extracting API data"
# Utwórz obiekty obu klas i wywołaj ich metody.

class DataExtractor:
    def extract(self):
        return "Extracting data"

class CSVExtractor(DataExtractor):
    def extract(self):
        return "Extracting CSV data"

class APIExtractor(DataExtractor):
    def extract(self):
        return "Extracting API data"

csv_extractor = CSVExtractor()
api_extractor = APIExtractor()

print(csv_extractor.extract())
print(api_extractor.extract())


# Zadanie 3 – enkapsulacja
# Utwórz klasę:

# DatabaseConfig

# Wykonaj:
# 1. Konstruktor powinien przyjmować host, port i password.
# 2. Zapisz host i port jako publiczne atrybuty.
# 3. Zapisz password jako prywatny atrybut, używając __.
# 4. Utwórz metodę get_password(), która zwróci hasło.
# 5. Utwórz obiekt klasy i wyświetl host, port oraz hasło za pomocą metody.

class DatabaseConfig:
    def __init__(self, host, port, password):
        self.host = host
        self.port = port
        self.__password = password

    def get_password(self):
        return self.__password


database_config = DatabaseConfig("localhost", 5432, "secret123")

print(database_config.host)
print(database_config.port)
print(database_config.get_password())


# Zadanie 4 – mini Data Engineering
# Utwórz klasę bazową DataProcessor.

# Wykonaj:
# 1. Konstruktor przyjmuje listę orders.
# 2. Zapisuje ją jako atrybut obiektu.
# 3. Tworzy metodę get_completed_orders(), która zwraca zamówienia ze statusem "completed".
# Następnie utwórz klasę RevenueProcessor, która dziedziczy po DataProcessor.

# Wykonaj:
# 1. Utwórz metodę calculate_revenue().
# 2. Wykorzystaj get_completed_orders() z klasy bazowej.
# 3. Oblicz sumę kwot zakończonych zamówień.
# 4. Zwróć całkowity przychód.
# Dane testowe:
# orders = [    {"id": 1, "amount": 250, "status": "completed"},    {"id": 2, "amount": 500, "status": "pending"},    {"id": 3, "amount": 150, "status": "completed"},    {"id": 4, "amount": 700, "status": "completed"},    {"id": 5, "amount": 300, "status": "rejected"}]



# Oczekiwany wynik:
# - Liczba zakończonych zamówień: 3
# - Całkowity przychód: 1100


class DataProcessor:
    def __init__(self, orders):
        self.orders = orders

    def get_completed_orders(self):
        return [
            order for order in self.orders
            if order["status"] == "completed"
            ]

class RevenueProcessor(DataProcessor):
    def __init__(self, orders):
        super().__init__(orders)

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

revenue_processor = RevenueProcessor(orders)

completed_orders = revenue_processor.get_completed_orders()
total_revenue = revenue_processor.calculate_revenue()

print(f"Liczba zakończonych zamówień: {len(completed_orders)}")
print(f"Całkowity przychód: {total_revenue}")