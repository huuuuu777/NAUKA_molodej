# Science Platform API

Серверная часть научной платформы для студентов, преподавателей и исследователей. Пользователи регистрируются, входят по email и паролю, создают исследовательские проекты и управляют ими через API.

Проект использует FastAPI, SQLAlchemy, PostgreSQL 17 и Alembic. Автоматические тесты написаны на pytest.

## Права доступа

| Пользователь | Какие проекты может просматривать | Какие может редактировать и удалять |
| --- | --- | --- |
| Студент | Свои | Свои |
| Преподаватель | Свои и проекты студентов | Свои |
| Исследователь | Свои и проекты других исследователей | Свои |

При регистрации пользователь получает роль студента.

## Первый запуск в Windows

Понадобятся Python 3.14, Git и запущенный Docker Desktop с Docker Compose. Команды рассчитаны на PowerShell.

### 1. Установите зависимости

```powershell
git clone https://github.com/huuuuu777/NAUKA_molodej.git
Set-Location NAUKA_molodej
py -3.14 -m venv backend\.venv
.\backend\.venv\Scripts\python.exe -m pip install -r backend\requirements-dev.txt
```

### 2. Подготовьте локальные настройки

При первом запуске создайте два файла из шаблонов.

```powershell
Copy-Item docker\.env.example docker\.env
Copy-Item backend\.env.example backend\.env
```

Сгенерируйте два независимых значения для пароля базы и ключа подписи JWT.

```powershell
.\backend\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_hex(24)); print(secrets.token_hex(32))"
```

1. Первым значением замените `REPLACE_DB_PASSWORD` в обоих файлах. Так PostgreSQL и приложение будут использовать один пароль.
2. Второе значение вставьте после `SECRET_KEY=` в `backend/.env`.

Git игнорирует оба файла с секретами. При повторном запуске используйте существующие настройки. PostgreSQL задаёт пароль при создании тома базы.

### 3. Создайте таблицы и заполните справочники

```powershell
docker compose -f docker/docker-compose.yml up -d --wait
Set-Location backend
.\.venv\Scripts\python.exe -m alembic upgrade head
.\.venv\Scripts\python.exe -m src.seeds.seed_roles
.\.venv\Scripts\python.exe -m src.seeds.seed_universities
.\.venv\Scripts\python.exe -m src.seeds.seed_student_levels
```

### 4. Запустите API

Из папки `backend` выполните команду

```powershell
.\.venv\Scripts\python.exe -m uvicorn src.main:app --reload
```

Откройте [Swagger UI](http://127.0.0.1:8000/docs). Зарегистрируйтесь через `POST /auth/register`, нажмите **Authorize** и введите email в поле `username`. Для проверки входа выполните `GET /auth/me`.

## Основные маршруты

| Запрос | Назначение |
| --- | --- |
| `POST /auth/login` | Получить токен доступа |
| `GET /projects/` | Посмотреть свои проекты |
| `POST /projects/` | Создать проект |
| `GET /projects/{project_id}` | Открыть проект |
| `PUT /projects/{project_id}` | Изменить название и описание |
| `DELETE /projects/{project_id}` | Удалить проект |
| `GET /projects/students` | Посмотреть студенческие проекты от лица преподавателя |
| `GET /projects/researchers` | Посмотреть проекты исследователей от лица исследователя |

## Тесты

Из папки `backend` запустите

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

Тесты проверяют права владельца, доступность API и удаление проектов через FastAPI TestClient. GitHub Actions при каждом обновлении `main` и в pull request поднимает отдельную PostgreSQL, применяет миграции, заполняет справочники и запускает тесты.
