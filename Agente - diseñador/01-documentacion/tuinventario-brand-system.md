# Sistema visual y branding compatible con la UI actual

## Objetivo

Definir una base de branding para TuInventario que:

- respete la interfaz actual
- no obligue a redisenar pantallas
- permita tener logos, tipografia de referencia, mockups y piezas visuales coherentes

## Punto de partida real

La app actual ya comunica estas ideas:

- control operativo
- limpieza visual
- calma
- contexto empresarial
- accion clara sin ruido

El branding compatible debe reforzar eso, no reemplazarlo.

## Tesis de marca compatible

**TuInventario debe verse como una herramienta confiable de operacion diaria.**

No como:

- una suite financiera corporativa pesada
- una app creativa o experimental
- un dashboard de marketing

## Paleta compatible con el proyecto actual

Colores extraidos del frontend vigente:

| Rol | Hex | Uso |
| --- | --- | --- |
| Fondo base | `#F8FAFC` | pagina y respiracion general |
| Texto principal | `#1D2735` | encabezados, texto fuerte |
| Azul principal | `#1B7DA7` | CTA, links principales, accion |
| Verde superficie | `#DFF1EA` | badges, botones secundarios suaves |
| Crema suave | `#FEF4D7` | acentos puntuales y apoyo |
| Borde base | `#D3DBE3` | contornos, divisiones sutiles |
| Shell oscuro | `slate-950` aprox. | sidebar, encabezado movil |

## Tipografia

### Estado actual

La app actual no implementa una fuente de marca dedicada.

La referencia real de UI es:

- stack sans del sistema
- peso 600 en titulos
- peso 500/600 en labels y navegacion
- peso 400 en texto de apoyo
- uso frecuente de kickers en mayusculas con tracking alto

### Regla de diseno

Para mockups, presentaciones o piezas de apoyo, la referencia mas segura es:

- `Inter` o `Segoe UI` como equivalente visual del estado actual
- `system-ui` como regla de consistencia

### Recomendacion

No cambiar la tipografia de la app por ahora.  
Primero documentar y usar una referencia estable en mockups.  
Si en el futuro se decide una fuente de marca, debe probarse sobre la UI actual sin alterar densidad ni legibilidad.

## Logos

Los logos de esta biblioteca se rehacen para ser compatibles con:

- el azul actual de accion
- el contexto oscuro del sidebar
- la sobriedad operativa del producto

Archivos:

- `02-branding/logos/tuinventario-logo-mark.svg`
- `02-branding/logos/tuinventario-logo-primary.svg`
- `02-branding/logos/tuinventario-logo-horizontal.svg`
- `02-branding/logos/tuinventario-logo-monochrome.svg`

## Activos publicos del repo

En el proyecto real todavia existen assets publicos como `favicon.svg` e `icons.svg` que no reflejan bien la linea visual actual.

Por eso, dentro de esta biblioteca la referencia vigente para marca pasa a ser la carpeta `02-branding`, no esos assets heredados.

## Iconografia

La referencia visual mas cercana del proyecto actual es `lucide-react`.

Por eso, cualquier iconografia propia debe seguir estas reglas:

- trazo limpio
- formas abiertas
- poco peso visual
- legibilidad en tamano pequeno
- color por contexto, no iconos decorativos multicolor

## Aplicacion correcta del branding sin romper la UI

### Dentro de la app

- logo o wordmark en login, registro y shell
- marca discreta, no protagonista excesiva
- mantener componentes actuales
- no tocar layout principal si no hay una necesidad funcional

### En mockups

- usar capturas reales como base
- maquillar o anotar sobre pantallas existentes, no inventar pantallas nuevas
- documentar desktop y mobile por separado

### En reportes

- usar muestras reales descargadas del sistema como referencia
- introducir branding de forma gradual
- priorizar legibilidad tabular

## Regla de compatibilidad

Todo activo de branding de esta carpeta debe responder a esta pregunta:

> Si lo integramos hoy en TuInventario, ¿se siente como parte natural de la app actual?

Si la respuesta es no, ese activo no debe quedar como referencia vigente.
