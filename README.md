# Web Application with Traefik, Flask, FastAPI, and React

Этот проект представляет собой полноценное веб-приложение с микросервисной архитектурой, использующее Traefik в качестве обратного прокси и балансировщика нагрузки. Приложение состоит из фронтенда на React с TypeScript и двух бэкенд-сервисов на Flask и FastAPI, работающих с базой данных PostgreSQL.

## 🚀 Технологии

- **Frontend**: React 18 + TypeScript + Vite
- **Backend**: 
  - Flask (Python) - сервис пользователей
  - FastAPI (Python) - сервис продуктов
- **Database**: PostgreSQL
- **Reverse Proxy**: Traefik v2.10
- **Containerization**: Docker + Docker Compose
- **ORM**: SQLAlchemy

## 📦 Структура проекта

```
traefik-project/
├── backend/
│   ├── flask/
│   │   ├── app.py
│   │   ├── config.py
│   │   ├── models.py
│   │   ├── requirements.txt
│   │   └── Dockerfile
│   └── fastapi/
│       ├── main.py
│       ├── config.py
│       ├── models.py
│       ├── requirements.txt
│       └── Dockerfile
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   ├── vite.config.ts
│   ├── nginx.conf
│   └── Dockerfile
├── traefik/
│   ├── traefik.yml
│   └── dynamic.yml
├── docker-compose.yml
└── README.md
```

## 🛠 Настройка и запуск

### Предварительные требования

- Docker и Docker Compose установлены на вашей системе
- Порты 80, 8080, 5432 свободны на локальной машине

### Запуск приложения

1. Клонируйте репозиторий и перейдите в директорию проекта:

```bash
git clone https://github.com/DEV-m1k0/traefik
cd traefik
```

2. Соберите и запустите все сервисы:

```bash
docker-compose up --build
```

Это команда соберет и запустит все контейнеры в фоновом режиме. При первом запуске это может занять несколько минут.

3. Откройте браузер и перейдите по адресам:

- **Основное приложение**: http://localhost
- **Traefik Dashboard**: http://localhost:8080
- **Flask Health Check**: http://localhost/api/flask/health
- **FastAPI Health Check**: http://localhost/api/fastapi/health

## 🔧 Конфигурация

### Traefik Configuration

Traefik настроен как обратный прокси, который автоматически обнаруживает сервисы и маршрутизирует запросы:

- **Порт 80**: Основной вход для веб-трафика
- **Порт 8080**: Dashboard для мониторинга Traefik

Маршрутизация:
- `/api/flask/*` → Flask сервис (порт 5000)
- `/api/fastapi/*` → FastAPI сервис (порт 8000)
- Все остальные запросы → React фронтенд

### База данных

PostgreSQL настроена с следующими параметрами:
- Порт: 5432
- База данных: traefik
- Пользователь: postgres
- Пароль: postgres

Данные сохраняются в Docker volume для persistence.

## 📝 API Endpoints

### Flask API (Users)

- `GET /api/flask/users` - Получить список всех пользователей
- `GET /api/flask/health` - Проверить статус сервиса

### FastAPI API (Products)

- `GET /api/fastapi/products` - Получить список всех продуктов
- `GET /api/fastapi/health` - Проверить статус сервиса

## 🐛 Диагностика проблем

### Просмотр логов

Для просмотра логов конкретного сервиса:

```bash
docker logs <container-name>
```

Например:
```bash
docker logs flask-app
docker logs traefik
```

### Проверка здоровья сервисов

```bash
# Проверить здоровье Flask
curl http://localhost/api/flask/health

# Проверить здоровье FastAPI
curl http://localhost/api/fastapi/health
```

### Перезапуск сервисов

```bash
# Остановить все сервисы
docker-compose down

# Запустить все сервисы
docker-compose up -d
```

## 📊 Мониторинг

Traefik Dashboard предоставляет детальную информацию о:
- Активных сервисах
- Правилах маршрутизации
- Middleware
- Статусе health checks

Доступ к dashboard: http://localhost:8080

## 🚀 Производственная настройка

Для production использования рекомендуется:

1. Заменить insecure dashboard на защищенную аутентификацию
2. Настроить TLS/SSL сертификаты
3. Реализовать proper health checks
4. Настроить мониторинг и логирование
5. Использовать environment variables для конфиденциальных данных
6. Настроить бэкапы базы данных

## 🤝 Разработка

### Добавление новых сервисов

Чтобы добавить новый сервис в архитектуру:

1. Создайте директорию с кодом сервиса
2. Добавьте Dockerfile для сборки образа
3. Обновите docker-compose.yml, добавив сервис
4. Обновите traefik/dynamic.yml, добавив правила маршрутизации

### Локальная разработка

Для разработки отдельных компонентов можно запускать их отдельно:

```bash
# Запуск только базы данных и Traefik
docker-compose up db traefik

# Запуск только фронтенда в режиме разработки
cd frontend
npm install
npm run dev
```

## 📄 Лицензия

Этот проект является учебным примером и может свободно использоваться для обучения и разработки.

## 🆘 Поддержка

Если у вас возникли проблемы с запуском или настройкой приложения:

1. Проверьте, что все порты свободны
2. Убедитесь, что Docker запущен и работает корректно
3. Проверьте логи контейнеров для диагностики ошибок
4. Убедитесь, что все файлы конфигурации имеют правильный синтаксис

Для более сложных проблем обратитесь к документации Docker и Traefik.