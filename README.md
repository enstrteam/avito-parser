# Avito Parser Service

Проект состоит из FastAPI сервиса, который принимает запросы на парсинг, брокера сообщений RabbitMQ, Selenium Grid для управления браузерами и Consumer-сервиса, который выполняет парсинг и логирует результат.

## Архитектура

- **API Service (FastAPI)**: Принимает HTTP запросы и ставит задачи в очередь.
- **RabbitMQ**: Брокер сообщений, хранит очередь задач `browse_queue`.
- **Consumer Service (Python + Selenium)**: Читает задачи из очереди и выполняет запросы к страницам через Selenium Grid.
- **Selenium Grid (Hub + Chrome Node)**: Управляет браузерами для выполнения JavaScript и получения финального HTML страниц.

## Требования

- Docker
- Docker Compose

## Установка и запуск

Все сервисы упакованы в Docker-контейнеры и запускаются одной командой:

```bash
docker compose up --build -d
```

Сервисы, которые будут запущены:

- `api` (открыт на порту `8000`)
- `consumer`
- `rabbitmq`
- `selenium-hub`
- `chrome`

**Важно**: Наружу проброшен только порт API (`8000`). База данных, брокер и Selenium Grid изолированы во внутренней сети `internal`.

## Использование

### 1. Отправка URL на парсинг

Отправьте POST-запрос на эндпоинт `/api/browse`:

```bash
curl -X POST http://localhost:8000/api/browse \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com"}'
```

Ожидаемый ответ:

```json
{
  "status": "queued",
  "url": "https://example.com"
}
```

### 2. Просмотр результатов

Consumer обрабатывает задачи в фоновом режиме. Так как по заданию он логирует скачанный HTML, результат можно увидеть в логах контейнера `consumer`:

```bash
docker compose logs -f consumer
```

_Примечание: Вывод HTML работает на уровне логирования DEBUG. Если вы хотите изменить уровень логирования, вы можете настроить переменную окружения `DEBUG=true`._

## Структура проекта

```
.
├── api/                  # FastAPI сервис (Producer)
│   ├── src/api/          # Исходный код API
│   └── Dockerfile        # Docker-образ для API
├── consumer/             # Фоновый обработчик задач
│   ├── src/consumer/     # Исходный код Consumer
│   └── Dockerfile        # Docker-образ для Consumer
├── docker-compose.yml    # Конфигурация для запуска всех сервисов
└── pyproject.toml        # Зависимости проекта (Poetry)
```

## Разработка

Для локальной разработки используется пакетный менеджер **Poetry**.

1. Установите зависимости:

   ```bash
   poetry install
   ```

2. Запуск API (потребуются запущенные RabbitMQ и Selenium Grid):

   ```bash
   poetry run uvicorn api.main:app --reload --app-dir api/src
   ```

3. Запуск Consumer:
   ```bash
   PYTHONPATH=consumer/src poetry run python -m consumer.main
   ```
