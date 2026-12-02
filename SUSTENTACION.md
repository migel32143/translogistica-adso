# Sustentación TransLogistica_ADSO

URLs: Swagger http://localhost:8001/api/docs/ · phpMyAdmin http://localhost:8082 (usuario `root`, contraseña `MYSQL_ROOT_PASSWORD` del `.env`)

## 1. Levantar todo
    docker compose up --build -d
    docker compose ps
    docker compose logs web

## 2. Insertar 3 vehículos (Swagger → POST /api/vehiculos/ → Try it out)

    {"placa":"ABC123","marca":"Chevrolet","linea_modelo":"NHR Reward","anio_fabricacion":2021,"tipo_combustible":"Diésel","kilometraje_actual":85400,"vencimiento_soat":"2027-03-15","vencimiento_tecnomecanica":"2027-05-20","conductor_asignado":"Carlos Pérez","en_servicio":true}

    {"placa":"XYZ789","marca":"Renault","linea_modelo":"Kangoo E-Tech","anio_fabricacion":2024,"tipo_combustible":"Eléctrico","kilometraje_actual":12300,"vencimiento_soat":"2027-01-10","vencimiento_tecnomecanica":"2028-01-10","conductor_asignado":"Laura Gómez","en_servicio":true}

    {"placa":"JKL456","marca":"Toyota","linea_modelo":"Hilux","anio_fabricacion":2019,"tipo_combustible":"Gasolina","kilometraje_actual":143900,"vencimiento_soat":"2026-12-01","vencimiento_tecnomecanica":"2027-02-28","conductor_asignado":"Andrés Rojas","en_servicio":false}

## 3. Modificar el kilometraje (PATCH /api/vehiculos/{id}/)

    {"kilometraje_actual":86120}

## 4. Persistencia
    docker compose down
    docker compose up -d

Luego GET /api/vehiculos/ en Swagger y la tabla `vehiculoflota` en phpMyAdmin (base `db_translogistica`).
