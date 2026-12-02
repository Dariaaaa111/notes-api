# notes-api

![CI](https://github.com/Dariaaaa111/notes-api/actions/workflows/ci.yml/badge.svg)

Учебный сервис заметок на FastAPI с PostgreSQL. Проект используется для отработки DevOps-практик: CI/CD, контейнеризация, оркестрация и мониторинг.

## Что внутри

- **API** на Python (FastAPI): создание, чтение и удаление заметок.
- **PostgreSQL 16** для хранения данных.
- **Docker** и **Docker Compose**: сервис и база запускаются одной командой.
- **GitHub Actions**: линтер (ruff), тесты (pytest) на настоящей PostgreSQL, сборка образа и smoke-тест.
- **Защита ветки main**: слияние только через Pull Request с зелёными проверками.

## Архитектура

```mermaid
flowchart LR
    Client[Клиент] -->|HTTP :8000| App[notes-api / FastAPI]
    App -->|SQL| DB[(PostgreSQL)]
```

## Быстрый старт

Нужен установленный Docker.

```bash
cp .env.example .env
docker compose up -d --build
```

После запуска откройте http://localhost:8000/docs, там интерактивная документация API.

Остановить всё: `docker compose down`.

## API

| Метод | Адрес | Что делает |
|---|---|---|
| GET | `/health` | проверка, что сервис жив |
| POST | `/notes` | создать заметку |
| GET | `/notes/{id}` | получить заметку |
| DELETE | `/notes/{id}` | удалить заметку |

## CI

Каждый Pull Request проходит цепочку: `lint` → `test` (с PostgreSQL в контейнере) → `docker` (сборка образа и проверка `/health`).

## Планы

- [ ] Деплой в Kubernetes (kind) с Helm-чартом
- [ ] Мониторинг: Prometheus, Grafana, Loki
- [ ] Инфраструктура как код: Terraform, Ansible