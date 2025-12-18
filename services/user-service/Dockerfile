FROM python:3.11-slim

WORKDIR /app

ENV PYTHONPATH=/app:/app/shared

COPY services/user-service/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY services/user-service/app app
COPY shared shared

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8001"]

