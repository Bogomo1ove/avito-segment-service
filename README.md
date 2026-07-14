# Segment Service

Сервис динамического сегментирования пользователей для проведения A/B тестов и экспериментов.

## Стек

- Python 3.12
- FastAPI
- SQLAlchemy
- PostgreSQL
- Docker
- Docker Compose

## Запуск проекта

```bash
git clone <repository_url>
cd segment-service

docker compose up --build
```

После запуска сервис будет доступен по адресу:

```
http://localhost:8000
```

Swagger документация:

```
http://localhost:8000/docs
```

---

## API

### Создание сегмента

**POST** `/segments`

Request:

```json
{
    "slug": "AVITO_VOICE_MESSAGES"
}
```

Response:

```json
{
    "id": 1,
    "slug": "AVITO_VOICE_MESSAGES"
}
```

---

### Удаление сегмента

**DELETE** `/segments/{slug}`

Пример:

```
DELETE /segments/AVITO_VOICE_MESSAGES
```

---

### Изменение сегментов пользователя

**POST** `/users/{user_id}/segments`

Request:

```json
{
    "add_segments": [
        "AVITO_VOICE_MESSAGES",
        "AVITO_DISCOUNT_30"
    ],
    "remove_segments": [
        "AVITO_DISCOUNT_50"
    ]
}
```

Response:

```json
{
    "message": "Сегменты обновлены"
}
```

Если пользователь отсутствует, он создается автоматически.

---

### Получение сегментов пользователя

**GET** `/users/{user_id}/segments`

Response:

```json
{
    "user_id": 1000,
    "segments": [
        "AVITO_VOICE_MESSAGES",
        "AVITO_DISCOUNT_30"
    ]
}
```

---

## Архитектурные решения

- Используется связь many-to-many между пользователями и сегментами через таблицу `user_segments`.
- Пользователь автоматически создается при первом добавлении сегмента.
- Повторное добавление сегмента пользователю игнорируется.
- Удаление отсутствующего сегмента у пользователя не вызывает ошибку.