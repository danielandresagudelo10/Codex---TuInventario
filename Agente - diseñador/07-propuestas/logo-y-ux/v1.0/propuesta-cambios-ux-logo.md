# Propuesta de cambios UX y branding

## Base de trabajo

Proyecto real revisado:

`C:\Users\USUARIO\OneDrive\Documents\TuInventario\TuInventario-app`

La propuesta parte del estado visual actual y se limita a mejoras seguras.

## Visual thesis

**TuInventario debe sentirse mas propio y confiable sin perder su tono operativo, sobrio y claro.**

## Content plan

- acceso: dar una primera impresion mas solida en login y registro
- operacion: integrar marca dentro del shell sin mover la estructura actual
- movilidad: reforzar reconocimiento y orientacion en header y menu movil
- reportes: llevar el branding a PDF y exportes sin romper tablas ni legibilidad

## Interaction thesis

- microtransiciones mas limpias en botones y tarjetas ya existentes
- presencia de marca fija en puntos de orientacion, no como decoracion
- mejor jerarquia visual en bloques clave sin cambiar los flujos actuales

## Cambios propuestos

### 1. Integracion del logo en acceso

Aplicar `tuinventario-logo-primary.svg` o el isotipo en:

- login
- registro
- futuras pantallas de recuperacion

Objetivo:

- mejorar reconocimiento inmediato de marca
- dar mayor sensacion de producto terminado
- mantener el card actual y la misma estructura del formulario

### 2. Integracion del logo en shell principal

Aplicar el isotipo y el wordmark en:

- sidebar desktop
- header movil
- menu lateral movil

Objetivo:

- reforzar identidad sin cambiar navegacion
- hacer que la app se vea mas consistente entre desktop y celular
- aprovechar mejor el espacio que hoy ya existe para el bloque de marca

### 3. Mejoras UX seguras en dashboard

Sin cambiar modulos ni agregar funciones:

- hacer mas claro el bloque de marca en la columna izquierda
- reforzar el contexto superior con una presencia de marca discreta
- dar mas jerarquia a acciones rapidas y estados

Objetivo:

- mejorar orientacion
- hacer mas legible el inicio de jornada del usuario
- conservar exactamente el enfoque operativo actual

### 4. Branding de reportes descargables

Aplicar la marca en:

- encabezado del PDF
- nombre de reporte
- metadatos de generacion

Mantener:

- tablas actuales
- estructura de columnas
- legibilidad de exportacion

Objetivo:

- coherencia entre app y reportes
- salida mas presentable para compartir o imprimir

### 5. Actualizacion futura de assets publicos

Cuando se implemente en el proyecto real, convendria alinear:

- `apps/web/public/favicon.svg`
- activos de iconos si aplica

Hoy esos assets no representan bien la UI actual ni la marca propuesta.

## Orden recomendado de implementacion

1. login y registro
2. sidebar desktop y header/menu movil
3. favicon y detalles de marca de superficie
4. branding de reportes PDF

## Criterio de aprobacion

La propuesta es correcta si:

- el producto sigue pareciendo el mismo
- se reconoce mejor la marca
- no se siente una app distinta
- desktop, mobile y reportes se ven mas conectados entre si
