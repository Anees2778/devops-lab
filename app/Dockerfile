FROM python:3.11-slim

WORKDIR /app

COPY app.py .

RUN pip install --no-cache-dir psycopg2-binary

EXPOSE 8080

CMD ["python", "app.py"]
