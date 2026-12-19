FROM python:3.12.16-alpine3.25

RUN apk upgrade --no-cache

WORKDIR /app

RUN adduser -D -h /home/appuser appuser

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY --chown=appuser:appuser app.py .

USER appuser

EXPOSE 8080

CMD ["opentelemetry-instrument", "gunicorn", "--workers", "1", "--bind", "0.0.0.0:8080", "app:app"]
