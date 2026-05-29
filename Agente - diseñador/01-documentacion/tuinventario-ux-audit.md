# Auditoria UX y visual del proyecto actual

## Base auditada

Proyecto real revisado:

`C:\Users\USUARIO\OneDrive\Documents\TuInventario\TuInventario-app`

La auditoria se baso en:

- codigo real del frontend React/Vite
- tokens visuales actuales en `apps/web/src/index.css`
- layout actual en `apps/web/src/components/layout/app-shell.tsx`
- componentes base actuales
- capturas reales desktop y mobile generadas desde la app corriendo

## Hallazgo mas importante

La interfaz actual **ya tiene una identidad operativa definida**. No parte de cero.

Por eso, cualquier trabajo de diseno futuro debe asumir esta regla:

> No redisenar la aplicacion como si fuera otro producto.  
> Primero conservar estructura, tono y comportamiento actual; despues sumar branding y refinamiento.

## Como se ve hoy el producto

### Desktop

- barra lateral oscura fija
- contenido principal claro con tarjetas blancas
- header superior de contexto operativo
- modulos organizados por tarjetas y formularios compactos
- botones principales azules
- badges y estados en verdes suaves y grises

### Mobile

- header oscuro sticky
- boton hamburguesa para navegacion extendida
- barra de navegacion inferior con accesos rapidos
- misma logica operativa, pero en una sola columna
- paneles plegables para filtros y bloques secundarios

## Pantallas verificadas en la app real

### Publicas

- login
- registro
- solicitud publica de prestamo

### Privadas

- dashboard
- inventario
- detalle de item
- nuevo item
- movimientos
- prestamos
- prestatarios
- reportes
- usuarios
- auditoria
- configuracion

Las capturas reales quedaron en:

- `06-auditorias-visuales/estado-base-2026-03/desktop`
- `06-auditorias-visuales/estado-base-2026-03/mobile`

## Sistema visual actual

### Paleta visible

Tomada del proyecto real:

- fondo general: `#F8FAFC`
- texto principal: `#1D2735`
- azul primario: `#1B7DA7`
- superficie secundaria verde suave: `#DFF1EA`
- acento crema claro: `#FEF4D7`
- bordes: `#D3DBE3`
- shell lateral: referencia visual cercana a `slate-950`

### Geometria

- bordes redondeados marcados
- tarjetas con radio grande
- botones e inputs a 44px aprox de alto
- sombras suaves, no dramáticas
- densidad operativa media

### Tipografia actual

No hay una tipografia de marca custom implementada.  
La UI usa la sans por defecto del stack de Tailwind/navegador.

En practica, eso produce una lectura cercana a:

- `Segoe UI` en Windows
- `Inter` como referencia de mockup
- `system-ui` como comportamiento real de interfaz

## Fortalezas actuales

1. La estructura es clara y operativa.
2. El dashboard no esta sobrecargado.
3. El responsive ya existe y tiene criterio.
4. Formularios y tablas siguen un lenguaje consistente.
5. El producto ya se siente como una herramienta de operacion, no como una landing disfrazada.

## Riesgos si se disena sin respetar esta base

1. Crear mockups que parezcan otro producto.
2. Introducir branding demasiado fuerte que rompa la sobriedad actual.
3. Cambiar de forma abrupta cards, navegacion o jerarquia visual.
4. Proponer nuevas funcionalidades cuando el pedido es solo diseno y marca.
5. Generar reportes o PDFs con una linea grafica que no se parezca a la app.

## Que si conviene agregar

- logo y variantes compatibles con la paleta actual
- lineamientos de uso de marca
- criterio tipografico documentado para mockups y piezas visuales
- mockups basados en pantallas reales, no inventadas
- branding gradual para reportes PDF y manuales
- reemplazo futuro de assets publicos genericos que hoy no representan la UI real

## Que no se debe hacer en esta biblioteca

- guardar dashboards especulativos como si fueran vigentes
- mezclar exploraciones con referencias actuales
- mostrar funciones no presentes en el proyecto real
- usar capturas o prototipos de una version que ya no corresponde

## Conclusión

La tarea del agente de diseno para TuInventario no es reinventar la app.  
Es **ordenar, documentar y fortalecer visualmente lo que ya existe**, dejando lista una capa de branding y mockups totalmente compatible con el sistema actual.
