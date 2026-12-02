# TransLogistica_ADSO — GAES 4

Gestión de flota y mantenimiento vehicular (modelo principal `VehiculoFlota`).

**Stack:** Django + Django REST Framework + MySQL 8.4 + phpMyAdmin, contenerizado con Docker Compose (Laboratorio #8).

## Levantar el proyecto

```bash
cp .env.example .env   # y cambia las contraseñas
docker compose up -d --build
```

- API / Swagger: http://localhost:8001/api/docs/
- phpMyAdmin: http://localhost:8082

## Integración continua (Laboratorio #9)

Un servidor Jenkins local (Docker) consulta este repositorio cada 2 minutos (Poll SCM). Ante cada commit nuevo en `main` ejecuta una auditoría que verifica `Dockerfile`, `docker-compose.yml`, `requirements.txt`, `manage.py` y la existencia del modelo `VehiculoFlota`.
