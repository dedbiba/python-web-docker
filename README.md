# Python Web Server in Docker 🐳

Простой веб-сервер, написанный на Python и упакованный в Docker-контейнер.

## 📋 Описание проекта
Этот проект демонстрирует базовые навыки работы с Python и Docker. Сервер использует встроенную библиотеку `http.server`, поэтому для его работы не требуется установка дополнительных зависимостей через `pip` (идеально для сред с ограниченным доступом к PyPI).

## 🚀 Как запустить локально (без Docker)
1. Убедитесь, что у вас установлен Python 3.

2. Запустите скрипт:
   ```bash
   python3 app.py

3. Откройте в браузере: `http://localhost:8080`

## 🐳 Запуск в Docker

1. **Соберите Docker-образ:**
   ```bash
   docker build -t python-web-app .
   ```

2. **Запустите контейнер:**
   ```bash
   docker run -d -p 8080:8080 --name web-server python-web-app
   ```

3. **Проверьте работу:**
   Перейдите по адресу [http://localhost:8080](http://localhost:8080).

4. **Полезные команды:**
   * Просмотр логов: `docker logs web-server`
   * Остановка и удаление: `docker stop web-server && docker rm web-server`