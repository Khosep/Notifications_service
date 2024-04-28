## Cервис нотификаций: Worker

### Функционал:
#### 1) Прием сообщений от producer (api_notif) в очереди;
#### 2) Обработка сообщений (подтягиваение данных, оформление); 
#### 3) Отправка.

## Стек:
- Python
- Git
- Docker
- RabbitMQ

### I. [Временно (пока не готов весь проект)]: Запуск в Docker

#### 1. Создать .env файл из env.example (в корне)

#### 2. Запускаем контейнеры (из корня):
```bash
docker compose -f docker-compose-worker.yml up -d
```

### II. [Временно (пока не готов весь проект)]: Отсылка тестового сообщения
#### 1. Открываем документацию:
http://127.0.0.1:7555/notif/openapi

#### 2. Отсылаем
указав в title название очереди (например, "manager"),
template_id и users_ids (выбрав желаемые из файла [mock_data.py](https://github.com/ilyalopatin1994/notifications_sprint_1/blob/main/worker/handler/mock_data.py))

! В settings либо в .env прописать реальные email-адреса (чтобы проверить, что сообщение дошло)

#### 3.1. Проверяем, что отправлено без ошибок - в логах:
```bash
docker compose -f docker-compose-worker.yml logs worker_notif

```
#### 3.2. Проверяем, что дошло - см. реальную почту

