# Парсер курса валют (ЦБ РФ)

## Описание проекта

Данный проект — асинхронный backend-сервис на **FastAPI**, который:

- парсит курсы валют (USD, EUR, CNY, GBP) с сайта **ЦБ РФ**
- сохраняет историю курсов в базу данных (SQLite)
- отправляет обновления клиентам в реальном времени через **WebSocket**
- использует **NATS** как брокер сообщений
- имеет REST API для управления данными
- поддерживает фоновую задачу с автоматическим и ручным запуском

---
## Запуск проекта

### Установка зависимостей
```bash
pip install -r requirements.txt
```
### Запуск NATS
Проект использует локальный NATS сервер, запущенный вручную:

- Скачайте nats-server для Windows с https://github.com/nats-io/nats-server/releases
- Переместите **nats-server.exe** в папку с проектом.
- Откройте окно PowerShell в папке проекта и выполните команду:
```bash
.\nats-server
```

Установите CLI nats для публикации/просмотра:
- Cкачайте nats.exe с https://github.com/nats-io/natscli/releases
- Переместите **nats.exe** в папку с проектом.

### Запуск приложения
```bash
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
### REST API (Swagger):
```bash
http://127.0.0.1:8000/docs
```
### WebSocket: 
```bash
ws://127.0.0.1:8000/ws/rates
```
