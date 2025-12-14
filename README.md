# Домашнее задание 3: стратегии развертывания ML-модели (Blue Green)

## Описание
ML-сервис на FastAPI, который загружает модель из файла `.pkl` и предоставляет API:
- `GET /health`  статус сервиса и версия модели
- `POST /predict`  инференс
- `GET /metrics`  метрики Prometheus

Реализована стратегия Blue Green:
- Blue: версия `v1.0.0`, модель `models/model_v1.pkl`
- Green: версия `v1.1.0`, модель `models/model_v1_1.pkl`
- Nginx LB переключает трафик между версиями через `scripts/switch_to_green.sh` и `scripts/rollback.sh`

## Требования
- Docker, Docker Compose
- Python 3.11 (нужен только для генерации моделей локально, в Docker уже всё внутри)

## Структура проекта
- `app/` FastAPI приложение
- `models/` файлы моделей `.pkl`
- `nginx/` конфиги балансировщика
- `scripts/` переключение трафика, rollback
- `docker-compose.blue.yml`, `docker-compose.green.yml`, `docker-compose.lb.yml`
- `.github/workflows/deploy.yml` CI/CD workflow
- `screenshots/` скриншоты проверки

## Быстрый запуск (локально)
1) Поднять оба окружения и балансировщик:
```bash
docker network create mlnet 2>/dev/null || true
docker compose -p mlbg \
  -f docker-compose.blue.yml \
  -f docker-compose.green.yml \
  -f docker-compose.lb.yml \
  up -d --build --remove-orphans
