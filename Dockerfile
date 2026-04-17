FROM python:3.11-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PORT=8080 \
    DATA_DIR=/data \
    DB_PATH=/data/integration_demo.db

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

RUN chmod +x /app/start.sh && mkdir -p /data

EXPOSE 8080

CMD ["sh", "/app/start.sh"]
