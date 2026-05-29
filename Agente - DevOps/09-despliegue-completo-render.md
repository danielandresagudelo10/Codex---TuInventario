# Despliegue completo paso a paso: Neon + Render + Vercel o Firebase

## Objetivo

Publicar TuInventario completo en internet usando esta arquitectura:

- base de datos en Neon Free;
- backend en Render Free;
- frontend en Vercel Hobby o Firebase Hosting.

## Que vas a crear

Vas a crear 3 cosas:

1. una base de datos PostgreSQL en Neon;
2. un backend Java Spring Boot en Render;
3. un frontend React/Vite en Vercel o en Firebase.

## Opcion de frontend que te recomiendo

Si quieres menos pasos, usa `Vercel`.

Si quieres un frontend gratis muy estable y no te molesta hacer el build desde tu PC, usa `Firebase Hosting`.

En este documento te dejo las 2 rutas. Debes elegir solo una:

- Ruta A: frontend en Vercel
- Ruta B: frontend en Firebase Hosting

## Importante antes de empezar

- necesitas una cuenta de GitHub con tu repositorio ya subido;
- necesitas una cuenta en Neon;
- necesitas una cuenta en Render;
- necesitas una cuenta en Vercel si eliges la Ruta A;
- necesitas una cuenta en Firebase si eliges la Ruta B;
- si un nombre ya existe en alguno de los servicios, agrega un sufijo corto y usa ese nuevo nombre en todo el proceso.

## Nombres exactos que debes usar

Usa estos nombres exactos para evitar confusiones:

- base de datos en Neon: `tuinventario-db-danielandresagudelo10`
- backend en Render: `tuinventario-api-danielandresagudelo10`
- frontend en Vercel: `tuinventario-web-danielandresagudelo10`
- proyecto de Firebase: `tuinventario-web-danielandresagudelo10`

## URLs finales esperadas

Si eliges Vercel, tus URLs esperadas seran:

- backend: `https://tuinventario-api-danielandresagudelo10.onrender.com`
- frontend: `https://tuinventario-web-danielandresagudelo10.vercel.app`

Si eliges Firebase Hosting, tus URLs esperadas seran:

- backend: `https://tuinventario-api-danielandresagudelo10.onrender.com`
- frontend: `https://tuinventario-web-danielandresagudelo10.web.app`

## Limitaciones reales de la version gratis

- Render Free duerme el backend despues de 15 minutos sin uso. El primer acceso puede tardar hasta 1 minuto.
- Neon Free puede suspender el compute tras unos minutos sin uso. El primer acceso puede tardar un poco mas.
- Vercel Hobby es para uso personal y no comercial.
- Firebase Hosting gratis funciona muy bien para frontend estatico, pero el build lo haces desde tu PC.

## Paso 1. Subir a GitHub exactamente la version que vas a publicar

Abre `PowerShell`.

Entra a tu proyecto:

```powershell
cd "C:\Users\USUARIO\OneDrive\Documents\TuInventario\TuInventario-app"
```

Revisa el estado:

```powershell
git status
```

Si ves cambios que no quieres publicar, detente aqui.

Si esta es la version correcta, subela:

```powershell
git add .
git commit -m "Preparar despliegue"
git push origin main
```

### Importante para Vercel

Antes de seguir con la Ruta A, asegurate de que este archivo tambien subio a GitHub:

```text
apps/web/vercel.json
```

Si antes de hacer `git add .` viste una linea como esta:

```text
?? apps/web/vercel.json
```

esta bien: `git add .` tambien lo sube.

## Paso 2. Crear la base de datos en Neon Free

### 2.1 Entrar a Neon

1. Abre [https://console.neon.tech](https://console.neon.tech).
2. Haz clic en `Sign up` o `Log in`.
3. Entra con `GitHub`.

### 2.2 Crear el proyecto

1. En el panel principal, haz clic en `Create project`.
2. En `Project name`, escribe exactamente:

```text
tuinventario-db-danielandresagudelo10
```

3. En `Postgres version`, deja la opcion por defecto.
4. En `Region`, si ves una opcion con `Ohio` o `us-east-2`, elige esa. Si no aparece, elige la opcion de Estados Unidos mas cercana.
5. Haz clic en `Create project`.

### 2.3 Guardar la conexion que luego usaras en Render

Cuando el proyecto abra:

1. Busca el boton `Connect` en la parte superior derecha y haz clic.
2. En la ventana que se abre, deja:
   - `Branch`: `main`
   - `Database`: la que Neon muestre por defecto, normalmente `neondb`
3. Busca la opcion `Connection pooling` y dejala en `Off`.
4. Copia la cadena de conexion completa que Neon te muestre.

### 2.4 Convertir la cadena para Java

La cadena que copia Neon normalmente empieza con algo como:

```text
postgresql://USUARIO:CLAVE@HOST/NOMBRE_BD?sslmode=require
```

Para Render vas a usar estos 3 valores:

- `SPRING_DATASOURCE_URL`
- `SPRING_DATASOURCE_USERNAME`
- `SPRING_DATASOURCE_PASSWORD`

Haz esto:

1. toma la cadena de Neon;
2. cambia el inicio `postgresql://` por `jdbc:postgresql://`;
3. quita la parte `USUARIO:CLAVE@`;
4. deja el resto intacto, incluyendo `?sslmode=require`.

### 2.5 Ejemplo visual

Si Neon te da algo parecido a esto:

```text
postgresql://neondb_owner:mi-clave@ep-cool-host.us-east-2.aws.neon.tech/neondb?sslmode=require
```

Entonces en Render usaras:

- `SPRING_DATASOURCE_URL` = `jdbc:postgresql://ep-cool-host.us-east-2.aws.neon.tech/neondb?sslmode=require`
- `SPRING_DATASOURCE_USERNAME` = `neondb_owner`
- `SPRING_DATASOURCE_PASSWORD` = `mi-clave`

Guarda esos 3 valores en un bloc de notas. Los usaras en el backend.

## Paso 3. Crear el backend en Render Free

### 3.1 Entrar a Render

1. Abre [https://dashboard.render.com](https://dashboard.render.com).
2. Haz clic en `Get Started` o `Log in`.
3. Entra con `GitHub`.
4. Si Render te pide acceso al repositorio, autoriza el repositorio `danielandresagudelo10/TuInventario`.

### 3.2 Crear el servicio web

1. En el panel de Render, haz clic en `New +`.
2. Haz clic en `Web Service`.
3. En `Select a repository`, elige `danielandresagudelo10/TuInventario`.
4. Si aparece un boton `Connect`, haz clic en `Connect`.

### 3.3 Configurar el backend

En la pantalla `Create Web Service`, completa asi:

- `Name`: `tuinventario-api-danielandresagudelo10`
- `Region`: `Ohio` si aparece; si no, la opcion de Estados Unidos mas cercana
- `Branch`: `main`
- `Root Directory`: `apps/api`
- `Runtime`: `Java`
- `Build Command`:

```text
./mvnw clean package -DskipTests
```

- `Start Command`:

```text
java -jar target/api-0.0.1-SNAPSHOT.jar
```

- `Plan`: `Free`

Si ves el campo `Health Check Path`, escribe:

```text
/actuator/health
```

### 3.4 Definir FRONTEND_ORIGIN antes de crear el backend

Aqui debes elegir tu ruta de frontend:

Si vas a usar Vercel, el valor sera:

```text
https://tuinventario-web-danielandresagudelo10.vercel.app
```

Si vas a usar Firebase Hosting, el valor sera:

```text
https://tuinventario-web-danielandresagudelo10.web.app
```

### 3.5 Crear las variables de entorno del backend

En la misma pantalla, busca la seccion `Environment Variables`.

Agrega una por una estas variables:

- `APP_ENV` = `demo`
- `APP_DEMO_SEED_ENABLED` = `true`
- `APP_BASE_URL` = `https://tuinventario-api-danielandresagudelo10.onrender.com`
- `SPRING_DATASOURCE_URL` = pega el valor JDBC que armaste desde Neon
- `SPRING_DATASOURCE_USERNAME` = pega el usuario de Neon
- `SPRING_DATASOURCE_PASSWORD` = pega la clave de Neon
- `JWT_ACCESS_SECRET` = crea una cadena larga, por ejemplo `TuInventario-Access-2026-Cambiar-Este-Secreto-Ya`
- `JWT_REFRESH_SECRET` = crea otra cadena larga distinta
- `FRONTEND_ORIGIN` = pega el valor segun la ruta que elegiste en el paso 3.4

No agregues `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER` ni `DB_PASSWORD` en este despliegue. Para Neon usaremos directamente `SPRING_DATASOURCE_*`.

### 3.6 Crear el backend

1. Revisa todo.
2. Haz clic en `Create Web Service`.
3. Espera a que Render termine el build y el deploy.

### 3.7 Verificar el backend

Cuando el servicio quede en estado `Live`:

1. entra al servicio;
2. abre la pestana `Logs`;
3. espera a ver que la aplicacion arranco sin error;
4. abre esta URL en el navegador:

```text
https://tuinventario-api-danielandresagudelo10.onrender.com/actuator/health
```

Si todo esta bien, debes ver un JSON con algo parecido a:

```json
{"status":"UP"}
```

Tambien prueba Swagger:

```text
https://tuinventario-api-danielandresagudelo10.onrender.com/swagger-ui.html
```

## Paso 4. Desplegar el frontend

En este punto debes elegir una sola ruta:

- Ruta A: Vercel Hobby
- Ruta B: Firebase Hosting

---

## Ruta A. Frontend en Vercel Hobby

### 4A.1 Entrar a Vercel

1. Abre [https://vercel.com](https://vercel.com).
2. Haz clic en `Start Deploying` o `Log in`.
3. Entra con `GitHub`.

### 4A.2 Crear el proyecto

1. En el dashboard de Vercel, arriba a la derecha, haz clic en `Add New...`.
2. Haz clic en `Project`.
3. En la seccion `Import Git Repository`, busca `danielandresagudelo10/TuInventario`.
4. Haz clic en `Import`.

### 4A.3 Configurar el frontend

En la pantalla `Configure Project`, completa asi:

- `Project Name`: `tuinventario-web-danielandresagudelo10`
- `Framework Preset`: `Vite`

Busca la opcion `Root Directory`:

1. haz clic en `Edit`;
2. escribe:

```text
apps/web
```

Busca la seccion `Build and Output Settings` y deja:

- `Build Command` = `npm run build`
- `Output Directory` = `dist`
- `Install Command` = `npm install`

### 4A.4 Crear variables del frontend en Vercel

Busca la seccion `Environment Variables`.

Agrega estas 3 variables:

- `VITE_API_BASE_URL` = `https://tuinventario-api-danielandresagudelo10.onrender.com/api/v1`
- `VITE_WS_URL` = `wss://tuinventario-api-danielandresagudelo10.onrender.com/ws`
- `VITE_APP_NAME` = `TuInventario`

### 4A.5 Desplegar

1. Haz clic en `Deploy`.
2. Espera a que termine.
3. Cuando Vercel muestre el proyecto listo, abre:

```text
https://tuinventario-web-danielandresagudelo10.vercel.app
```

### 4A.6 Probar que las rutas internas no fallen

Tu proyecto ya tiene esta configuracion de Vercel:

```text
apps/web/vercel.json
```

Esa configuracion permite que rutas como `/login` o `/app/dashboard` no fallen al recargar.

Si recargas una ruta interna y ves `404`:

1. vuelve a GitHub;
2. confirma que `apps/web/vercel.json` si esta en el repositorio;
3. en Vercel entra a tu proyecto;
4. abre la pestana `Deployments`;
5. entra al ultimo deploy;
6. usa la opcion `Redeploy`.

---

## Ruta B. Frontend en Firebase Hosting

### 4B.1 Crear el proyecto en Firebase

1. Abre [https://console.firebase.google.com](https://console.firebase.google.com).
2. Haz clic en `Crear un proyecto` o `Add project`.
3. En `Nombre del proyecto`, escribe:

```text
tuinventario-web-danielandresagudelo10
```

4. Haz clic en `Continuar`.
5. Si te pregunta por Google Analytics, puedes dejarlo desactivado para esta demo.
6. Haz clic en `Crear proyecto`.
7. Espera a que termine y haz clic en `Continuar`.

### 4B.2 Instalar la CLI de Firebase

Abre `PowerShell` y ejecuta:

```powershell
npm install -g firebase-tools
```

Cuando termine, inicia sesion:

```powershell
firebase login
```

Se abrira una ventana del navegador. Entra con la misma cuenta de Google que usaste en Firebase.

### 4B.3 Preparar el frontend localmente

En la misma ventana de PowerShell, entra al frontend:

```powershell
cd "C:\Users\USUARIO\OneDrive\Documents\TuInventario\TuInventario-app\apps\web"
```

Instala dependencias:

```powershell
npm install
```

### 4B.4 Definir las variables del build

En esa misma terminal, ejecuta exactamente:

```powershell
$env:VITE_API_BASE_URL="https://tuinventario-api-danielandresagudelo10.onrender.com/api/v1"
$env:VITE_WS_URL="wss://tuinventario-api-danielandresagudelo10.onrender.com/ws"
$env:VITE_APP_NAME="TuInventario"
```

Ahora genera el build:

```powershell
npm run build
```

### 4B.5 Inicializar Hosting

Todavia dentro de `apps/web`, ejecuta:

```powershell
firebase init hosting
```

Cuando Firebase haga preguntas, responde asi:

1. `Are you ready to proceed?` -> `Y`
2. `Please select an option` -> `Use an existing project`
3. `Select a default Firebase project for this directory` -> elige `tuinventario-web-danielandresagudelo10`
4. `What do you want to use as your public directory?` -> escribe `dist`
5. `Configure as a single-page app (rewrite all urls to /index.html)?` -> `Yes`
6. `Set up automatic builds and deploys with GitHub?` -> `No`
7. Si pregunta si debe sobrescribir `dist/index.html` -> `No`

Al terminar, Firebase habra creado dentro de `apps/web` estos archivos:

- `firebase.json`
- `.firebaserc`

### 4B.6 Desplegar a Firebase Hosting

Todavia dentro de `apps/web`, ejecuta:

```powershell
firebase deploy --only hosting
```

Al terminar veras una URL parecida a esta:

```text
https://tuinventario-web-danielandresagudelo10.web.app
```

Abrela en tu navegador.

## Paso 5. Probar que toda la aplicacion funciona

### Si elegiste Vercel

Abre:

- frontend: `https://tuinventario-web-danielandresagudelo10.vercel.app`
- backend health: `https://tuinventario-api-danielandresagudelo10.onrender.com/actuator/health`
- swagger: `https://tuinventario-api-danielandresagudelo10.onrender.com/swagger-ui.html`

### Si elegiste Firebase

Abre:

- frontend: `https://tuinventario-web-danielandresagudelo10.web.app`
- backend health: `https://tuinventario-api-danielandresagudelo10.onrender.com/actuator/health`
- swagger: `https://tuinventario-api-danielandresagudelo10.onrender.com/swagger-ui.html`

### Usuarios demo para entrar

Como en esta guia dejamos `APP_ENV=demo` y `APP_DEMO_SEED_ENABLED=true`, usa estos accesos:

- `admin@admin.com` / `admin123`
- `colaborador@colaborador.com` / `colaborador123`
- `trabajador@trabajador.com` / `trabajador123`

### Orden de prueba recomendado

1. abre el frontend;
2. inicia sesion como admin;
3. entra al dashboard;
4. entra a catalogos;
5. entra a items;
6. entra a reportes;
7. entra a auditoria;
8. recarga la pagina estando dentro de una ruta interna para confirmar que no falla.

## Paso 6. Si algo falla

### Si el backend no levanta en Render

1. entra al servicio en Render;
2. abre la pestana `Logs`;
3. revisa si el error habla de base de datos, SSL o variables;
4. confirma que `SPRING_DATASOURCE_URL` empieza por `jdbc:postgresql://`;
5. confirma que esa URL termina conservando `?sslmode=require`;
6. confirma que `SPRING_DATASOURCE_USERNAME` y `SPRING_DATASOURCE_PASSWORD` coinciden con Neon.

### Si el frontend abre pero no inicia sesion

1. revisa `VITE_API_BASE_URL`;
2. revisa `VITE_WS_URL`;
3. revisa `FRONTEND_ORIGIN` en Render;
4. vuelve a desplegar primero el backend y luego el frontend.

### Si al entrar a una ruta interna aparece 404

Si usaste Vercel:

- revisa que `apps/web/vercel.json` si este en GitHub;
- luego redeploy en Vercel.

Si usaste Firebase:

- revisa que en `firebase init hosting` respondiste `Yes` a la pregunta de `single-page app`;
- luego ejecuta otra vez:

```powershell
firebase deploy --only hosting
```

### Si Render tarda mucho en responder

Eso es normal en el plan gratis cuando el backend esta dormido. Espera entre 30 y 60 segundos y recarga.

## Paso 7. Cuando quieras una version mas seria

Cuando la demo ya funcione y quieras una version mas profesional:

1. en Render cambia el backend de `Free` a `Starter`;
2. en el backend cambia `APP_ENV` a `production`;
3. cambia `APP_DEMO_SEED_ENABLED` a `false`;
4. crea usuarios reales desde la app;
5. si usaste Vercel Hobby y vas a mostrar la app comercialmente, considera pasar a un plan pago o mover el frontend a Firebase Hosting o a otro plan apto para uso comercial.

## Archivos tecnicos del proyecto usados para esta guia

Esta guia esta basada en estos archivos reales del proyecto:

- `C:\Users\USUARIO\OneDrive\Documents\TuInventario\TuInventario-app\apps\api\src\main\resources\application.yml`
- `C:\Users\USUARIO\OneDrive\Documents\TuInventario\TuInventario-app\apps\api\src\main\java\com\tuinventario\api\config\SecurityConfig.java`
- `C:\Users\USUARIO\OneDrive\Documents\TuInventario\TuInventario-app\apps\api\src\main\java\com\tuinventario\api\bootstrap\DemoDataSeeder.java`
- `C:\Users\USUARIO\OneDrive\Documents\TuInventario\TuInventario-app\apps\web\src\lib\api.ts`
- `C:\Users\USUARIO\OneDrive\Documents\TuInventario\TuInventario-app\apps\web\src\hooks\use-realtime-sync.ts`
- `C:\Users\USUARIO\OneDrive\Documents\TuInventario\TuInventario-app\apps\web\vercel.json`
- `C:\Users\USUARIO\OneDrive\Documents\TuInventario\TuInventario-app\README.md`
