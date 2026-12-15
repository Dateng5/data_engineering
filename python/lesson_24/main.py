import requests
# Wykonaj:

# Zadanie 1 – pobieranie strony
# 1. Pobierz dane z endpointu:
   
#    https://jsonplaceholder.typicode.com/posts
# 2. Ustaw parametry:
#    - _page = 1
#    - _limit = 10
# 3. Sprawdź:
#    - status HTTP,
#    - liczbę pobranych rekordów,
#    - typ otrzymanych danych.
response = requests.get(
    "https://jsonplaceholder.typicode.com/posts",
    params={"_page": 1, "_limit": 10},
    timeout=10
)

response.raise_for_status()

response_json = response.json()


print(len(response_json))
print(type(response_json))
print(response.status_code)

# Zadanie 2 – pobieranie wielu stron

# Napisz kod, który:
# 1. Rozpocznie pobieranie od strony 1.
# 2. Będzie pobierał po 10 rekordów.
# 3. Doda pobrane rekordy do jednej listy.
# 4. Zwiększy numer strony po każdym zapytaniu.
# 5. Zakończy działanie, gdy API zwróci pustą listę.



def pagination(page = 1, limit = 10):
    data = []

    while True:
        response = requests.get(
            "https://jsonplaceholder.typicode.com/posts",
            params={"_page": page, "_limit": limit},
            timeout=10)
        response.raise_for_status()

        response_json = response.json()

        if len(response_json) <= 0:
            break

        data.extend(response_json)
        page += 1

    return data


posts = pagination()

# Zadanie 3 – kontrola danych

# Po zakończeniu pobierania wyświetl:
# - całkowitą liczbę pobranych postów,
print(len(posts))
# - liczbę unikalnych userId,
unique_id = set()

for post in posts:
    unique_id.add(post["userId"])
print(len(unique_id))

# - ID pierwszego i ostatniego posta.

if posts:
    first_id = posts[0]["id"]
    last_id = posts[-1]["id"]

    print(first_id)
    print(last_id)

