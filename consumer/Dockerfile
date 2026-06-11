FROM python:3.12-slim

ENV PYTHONPATH=/app/consumer/src \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

RUN pip install --no-cache-dir poetry \
    && poetry config virtualenvs.create false

COPY pyproject.toml poetry.lock ./
RUN poetry install --without dev --no-interaction --no-ansi

COPY consumer/src ./consumer/src

CMD ["python", "-m", "consumer.main"]
