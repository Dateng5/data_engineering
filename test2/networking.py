# 3. Połącz się z PostgreSQL, używając:
#    - host: taxi-db
#    - port: 5432
#    - baza: ny_taxi
#    - użytkownik: root
#    - hasło: root
# 4. Wykonaj zapytanie SELECT 1;.
# 5. Wyświetl wynik.

import psycopg

conn = psycopg.connect(
    host = 'taxi-db',
    port = 5432,
    dbname = 'ny_taxi',
    user = 'root',
    password = 'root'
)

cur = conn.cursor()
cur.execute('SELECT 1;')


print(cur.fetchone())

cur.close()
conn.close()

# Do czego służy Docker Network?

# Docker Network to mechanizm, który umożliwia komunikację między kontenerami.
# Można dodać, że umożliwia również kontrolowanie izolacji i sposobu komunikacji kontenerów.
# Czym różni się domyślna sieć bridge od własnej sieci bridge?

# Domyślna sieć nie zapewnia automatycznego rozpoznawania nazw kontenerów przez DNS.


# Dlaczego z kontenera Python używamy taxi-db, a nie localhost?
# Bo localhost zawsze oznacza "ten sam komputer/host, na którym działa aplikacja".
# W kontenerze localhost oznacza konkretnie ten sam kontener, w którym działa Python.
# Dlatego:
# - localhost:5432 – szuka PostgreSQL wewnątrz kontenera Python.
# - taxi-db:5432 – szuka PostgreSQL w kontenerze taxi-db.



# Czy kontenery w tej samej sieci Docker muszą mieć opublikowane porty przez -p, aby komunikować się ze sobą?
# Nie muszą - Dokładnie. Kontenery w tej samej sieci mogą komunikować się bezpośrednio przez port kontenera.

# Jaka jest różnica między portem hosta a portem kontenera?
# To port, na którym aplikacja nasłuchuje wewnątrz kontenera.
# Port hosta to port komputera (lub serwerze), przez który można dostać się do kontenera.


