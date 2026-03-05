# Task Tracker API (Django + DRF + PostgreSQL + Channels)

“Task Tracker” с:
- JWT-auth (SimpleJWT)
- ролями (user/admin)
- валидацией (DRF serializers)
- миграциями
- тестами (DRF APITestCase)
- OpenAPI + Swagger UI (drf-spectacular)
- WebSocket событиями (Django Channels)

## Быстрый старт (Docker)
```bash
cp .env.example .env
docker compose up --build
```

После старта:
- Swagger UI: http://localhost:8000/api/docs/
- OpenAPI schema: http://localhost:8000/api/schema/
- Health: http://localhost:8000/health/

### Создать суперпользователя (admin)
```bash
docker compose exec web python manage.py createsuperuser
```
> Админ может смотреть/редактировать все задачи.

## Локальный запуск (без Docker)
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env
python manage.py migrate
python manage.py runserver
```

## JWT
- Получить токены: `POST /api/auth/token/` (email + password)
- Refresh: `POST /api/auth/token/refresh/`
- Регистрация: `POST /api/auth/register/`

Пример получения токена:
```bash
curl -X POST http://localhost:8000/api/auth/token/ \
  -H "Content-Type: application/json" \
  -d '{"email":"u@example.com","password":"secret123"}'
```

## WebSocket
Подключение (общий канал событий задач):
`ws://localhost:8000/ws/tasks/`

События (JSON):
- `task_created`
- `task_updated`
- `task_deleted`
