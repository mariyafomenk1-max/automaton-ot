Быстрый запуск проекта Automaton-OT (MVP)

Требования:
- Docker и Docker Compose установлены и запущены

Шаги:
1) Распаковать архив и открыть терминал в папке проекта
2) Запустить: docker compose up --build
3) Открыть фронтенд: http://localhost:3000
4) Открыть API-доки FastAPI: http://localhost:8000/docs

Примечание:
- PDF будут генерироваться в backend/app/generated_pdfs
- Для работы почты укажи SMTP_* переменные в docker-compose или .env
