# Paso a paso ejecutar proyecto

## Importante

- La base de datos del proyecto se expone localmente por el puerto `55432`.
- Este cambio está aplicado en `docker-compose.yml` del proyecto actual.
- Si en otro PC clonas una versión del repositorio que no incluya ese cambio, la base podría seguir saliendo por `5432` hasta actualizar ese archivo.

## 1. Abrir el proyecto en un computador nuevo

### Requisitos

- Tener instalado `Docker Desktop`
- Opcional: tener instalado `Git`
- Opcional: tener instalado `DBeaver`

### Paso a paso

1. Llevar el proyecto al otro PC.
   - Opción A: clonar desde GitHub
   - Opción B: copiar la carpeta completa `TuInventario-app`

2. Abrir una terminal en la carpeta del proyecto:

```powershell
cd "C:\ruta\donde\quedo\TuInventario-app"
```

3. Asegurarse de que Docker Desktop esté abierto.

4. Levantar el proyecto por primera vez:

```powershell
docker compose up -d --build
```

5. Verificar que los servicios quedaron arriba:

```powershell
docker compose ps
```

6. Abrir la aplicacion:

- Frontend: `http://localhost:5173`
- Backend: `http://localhost:8080`
- Swagger: `http://localhost:8080/swagger-ui.html`

### Conexion a la base de datos en DBeaver

Usar estos datos:

- Host: `127.0.0.1`
- Port: `55432`
- Database: `tuinventario`
- Username: `tuinventario`
- Password: `tuinventario`

## 2. Detener el proyecto

### Solo pausarlo

```powershell
cd "C:\Users\USUARIO\OneDrive\Documents\TuInventario\TuInventario-app"
docker compose stop
```

### Apagarlo y quitar contenedores

```powershell
cd "C:\Users\USUARIO\OneDrive\Documents\TuInventario\TuInventario-app"
docker compose down
```

### Apagarlo y borrar tambien la base de datos local

Cuidado: este comando elimina los datos persistidos del proyecto.

```powershell
cd "C:\Users\USUARIO\OneDrive\Documents\TuInventario\TuInventario-app"
docker compose down -v
```

### Resumen rapido

- `docker compose stop` = pausa
- `docker compose down` = apaga y elimina contenedores
- `docker compose down -v` = apaga y borra tambien los datos de la base

## 3. Poner a correr el proyecto en un PC que ya lo tiene

Si el proyecto ya fue ejecutado antes, normalmente basta con:

```powershell
cd "C:\Users\USUARIO\OneDrive\Documents\TuInventario\TuInventario-app"
docker compose up -d
```

Luego verificar:

```powershell
docker compose ps
```

### Si hubo cambios en codigo o Dockerfiles

```powershell
cd "C:\Users\USUARIO\OneDrive\Documents\TuInventario\TuInventario-app"
docker compose up -d --build
```

### URLs de uso

- Frontend: `http://localhost:5173`
- Backend: `http://localhost:8080`
- Swagger: `http://localhost:8080/swagger-ui.html`

### Base de datos en este PC

- `127.0.0.1:55432`

## Comandos que mas vas a usar

```powershell
cd "C:\Users\USUARIO\OneDrive\Documents\TuInventario\TuInventario-app"
docker compose up -d
docker compose up -d --build
docker compose ps
docker compose stop
docker compose down
docker compose down -v
```

## Escenario diario

### Hoy lo apago porque me voy a dormir

```powershell
cd "C:\Users\USUARIO\OneDrive\Documents\TuInventario\TuInventario-app"
docker compose stop
```

### Manana lo vuelvo a abrir

```powershell
cd "C:\Users\USUARIO\OneDrive\Documents\TuInventario\TuInventario-app"
docker compose up -d
docker compose ps
```

Luego abrir:

- Frontend: `http://localhost:5173`
- Backend: `http://localhost:8080`
- DBeaver: conectar a `127.0.0.1:55432`
