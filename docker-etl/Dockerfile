# Zadanie 3 – Dockerfile
# Napisz Dockerfile, który:
# - korzysta z obrazu python:3.14.2-slim;
# - instaluje pandas i pyarrow;
# - ustawia katalog roboczy /code;
# - kopiuje pipeline.py do obrazu;
# - uruchamia skrypt Python za pomocą ENTRYPOINT.

FROM python:3.14.2-slim

RUN pip install pandas pyarrow

WORKDIR /code

COPY pipeline.py .

ENTRYPOINT ["python", "pipeline.py"]



