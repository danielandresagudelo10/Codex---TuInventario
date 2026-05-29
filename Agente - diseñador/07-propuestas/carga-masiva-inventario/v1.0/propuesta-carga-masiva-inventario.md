# Propuesta UX - Carga masiva de articulos v1.0

## Objetivo

Reducir el trabajo manual al crear articulos uno por uno y mantener el flujo actual de inventario con una extension clara y segura.

## Cambios propuestos

### 1. Nombre de la organizacion

- Se mantiene dentro del bloque de marca del shell.
- En desktop vive debajo de `TuInventario` en el sidebar.
- En mobile vive en el header y en el drawer.
- No se replica dentro del contenido principal.

### 2. Punto de entrada en Inventario

- En la cabecera de Inventario, al lado de `Nuevo articulo`, aparece `Carga masiva`.
- `Nuevo articulo` sigue siendo la accion primaria.
- `Carga masiva` se presenta como accion secundaria importante.

### 3. Modal de carga masiva

El modal se divide en dos acciones principales:

- `Descargar plantilla de Excel`
- `Subir archivo Excel`

Tambien muestra una guia corta:

- Descarga la plantilla
- Llena una fila por articulo
- Usa `SKU` para identificar articulos existentes
- Sube el mismo archivo para procesarlo

### 4. Regla de coincidencias

- Si el `SKU` no existe: se crea el articulo desde cero.
- Si el `SKU` ya existe: se presenta como coincidencia para revisar.
- El usuario decide si quiere actualizar ese articulo existente.

### 5. Resultado final

Al terminar la carga, la pantalla muestra:

- articulos creados
- articulos actualizados
- filas omitidas
- errores por corregir

## Plantilla de Excel

La plantilla real incluida en `entregables` usa tres hojas:

- `Articulos`
  Hoja principal que el usuario llena y que luego se sube.
- `Instrucciones`
  Explica como completar la plantilla.
- `Listas`
  Soporte para listas desplegables y validaciones.

## Columnas propuestas

### Requeridas

- `sku`
- `nombre`
- `tipo_articulo`
- `categoria`
- `unidad`
- `ubicacion_principal`
- `stock_inicial`
- `stock_minimo`

### Opcionales

- `estado`
- `descripcion`
- `url_imagen`

## Criterio visual

- Mantener el sistema visual actual de TuInventario.
- No convertir este flujo en una pantalla nueva desconectada del producto.
- Mostrar una experiencia clara, guiada y comercialmente profesional.
