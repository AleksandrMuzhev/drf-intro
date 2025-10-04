# Умный дом - REST API

Проект реализует REST API для системы "Умный дом" с использованием Django REST Framework. Позволяет управлять датчиками и их показаниями температуры.

## Быстрый старт

### 1. Клонирование и настройка
```bash
git clone <repository-url>
cd drf-intro
```

### 2. Настройка виртуального окружения
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate     # Windows
```

### 3. Установка зависимостей
```bash
pip install -r requirements.txt
```

### 4. Настройка базы данных
Создайте базу данных в PostgreSQL:
```sql
CREATE DATABASE netology_smart_home;
```

### 5. Настройка переменных окружения
Создайте файл `.env` в корневой директории:
```env
SECRET_KEY=секрет
DEBUG=True
DB_ENGINE=django.db.backends.postgresql
DB_USER=пользователь
DB_PASSWORD=пароль
DB_NAME=netology_smart_home
DB_HOST=127.0.0.1
DB_PORT=5432
```

### 6. Применение миграций
```bash
cd smart_home
python manage.py migrate
```

### 7. Запуск сервера
```bash
python manage.py runserver
```

Сервер будет доступен по адресу: http://localhost:8000

## API Endpoints

### Датчики
- `GET /api/sensors/` - список всех датчиков
- `POST /api/sensors/` - создание нового датчика
- `GET /api/sensors/{id}/` - детальная информация о датчике
- `PATCH /api/sensors/{id}/` - обновление датчика

### Измерения
- `POST /api/measurements/` - добавление нового измерения температуры

## Тестирование API

### Использование REST Client
Установите расширение "REST Client" для VS Code и используйте файл `requests.http` для тестирования API.

Примеры запросов:

**Создание датчика:**
```http
POST http://localhost:8000/api/sensors/
Content-Type: application/json

{
  "name": "ESP32",
  "description": "Датчик на кухне"
}
```

**Добавление измерения:**
```http
POST http://localhost:8000/api/measurements/
Content-Type: application/json

{
  "sensor": 1,
  "temperature": 22.3
}
```

**Добавление измерения с изображением:**
```http
POST http://localhost:8000/api/measurements/
Content-Type: multipart/form-data; boundary=----WebKitFormBoundary7MA4YWxkTrZu0gW

------WebKitFormBoundary7MA4YWxkTrZu0gW
Content-Disposition: form-data; name="sensor"

1
------WebKitFormBoundary7MA4YWxkTrZu0gW
Content-Disposition: form-data; name="temperature"

22.3
------WebKitFormBoundary7MA4YWxkTrZu0gW
Content-Disposition: form-data; name="image"; filename="sensor.jpg"
Content-Type: image/jpeg

< ./test_images/sensor.jpg
------WebKitFormBoundary7MA4YWxkTrZu0gW--
```

## Модели данных

### Sensor (Датчик)
- `id` - идентификатор
- `name` - название датчика
- `description` - описание (опционально)

### Measurement (Измерение)
- `id` - идентификатор
- `sensor` - ссылка на датчик
- `temperature` - значение температуры
- `created_at` - дата и время измерения
- `image` - изображение (опционально)

## Дополнительные команды

### Создание суперпользователя
```bash
python manage.py createsuperuser
```

### Запуск тестов
```bash
python manage.py test
```

### Создание миграций
```bash
python manage.py makemigrations
```

## Структура проекта
```
drf-intro/
├── smart_home/          # Django проект
│   ├── measurement/     # Приложение датчиков и измерений
│   ├── smart_home/      # Настройки проекта
│   ├── media/          # Медиа файлы
│   └── manage.py
├── requirements.txt    # Зависимости проекта
├── requests.http      # Примеры API запросов
└── .env              # Переменные окружения
```

## Технологии
- Django 3.2
- Django REST Framework
- PostgreSQL
- Python 3.8+