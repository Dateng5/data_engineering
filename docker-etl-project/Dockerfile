FROM python:3.14.2-slim

RUN pip install pandas sqlalchemy "psycopg[binary]"

WORKDIR /code

COPY pipeline.py .
COPY data/ ./data/

ENTRYPOINT ["python", "pipeline.py"]