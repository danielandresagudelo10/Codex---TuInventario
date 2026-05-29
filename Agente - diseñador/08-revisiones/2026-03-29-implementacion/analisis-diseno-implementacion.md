# Revision de implementacion visual

Fecha: 2026-03-29

Proyecto revisado:
- `C:\Users\USUARIO\OneDrive\Documents\TuInventario\TuInventario-app`

Capturas de apoyo:
- `01-dashboard-desktop-actual.png`
- `02-login-desktop-actual.png`
- `03-reportes-desktop-actual.png`
- `04-dashboard-mobile-actual.png`

## Conclusion general

La implementacion mejoro la presencia de marca, pero uso el logo con demasiada frecuencia dentro de superficies operativas. El resultado no se siente mas premium ni mas claro: se siente mas cargado. El problema no es el logo en si, sino su ubicacion y repeticion.

La marca funciona mejor cuando vive en:
- login y registro, pero de forma ligera
- sidebar desktop
- header movil
- encabezados de reportes exportables

La marca funciona peor cuando se usa como icono repetido dentro de tarjetas de contenido, filtros, bloques de estado y tarjetas de descarga.

## Hallazgos principales

### 1. El logo esta sobreutilizado en tarjetas operativas

En dashboard y reportes el isotipo aparece varias veces dentro del cuerpo de la experiencia. Eso le quita fuerza a la marca y compite con la jerarquia del contenido. En vez de sentirse institucional, se siente decorativo.

Impacto:
- baja la claridad visual
- hace que todo compita por atencion
- vuelve la interfaz mas repetitiva

### 2. Login y registro perdieron foco de tarea

El bloque oscuro superior tiene demasiada presencia para una pantalla cuyo objetivo principal es autenticarse. En login, los chips agregan ruido. En registro, la tarjeta informativa lateral dentro del header agrega peso visual innecesario.

Impacto:
- reduce foco en el formulario
- hace que la pantalla se sienta mas promocional que transaccional

### 3. El shell repite branding en niveles estructurales distintos

La app ya tiene un punto natural de marca en sidebar desktop y header movil. Agregar nuevamente marca en la franja contextual superior duplica el mensaje sin agregar orientacion real.

Impacto:
- el usuario ya sabe en que producto esta
- la segunda capa de marca no agrega valor funcional

### 4. En movil la repeticion se siente peor

La altura es limitada y cada bloque de branding adicional empuja el contenido real hacia abajo. En movil esto afecta mas la velocidad de escaneo y la sensacion de ligereza.

Impacto:
- mas scroll
- peor jerarquia
- menor densidad util

## Recomendacion de correccion

### Mantener
- favicon nuevo
- logo horizontal en sidebar desktop
- logo horizontal en header movil
- branding en PDF/reportes exportados

### Simplificar
- login: dejar solo logo + subtitulo corto; quitar chips
- registro: dejar logo + subtitulo; quitar tarjeta informativa secundaria

### Eliminar del cuerpo de la app
- logo en tarjeta de filtro del dashboard
- logo en tarjeta de estado del dashboard
- logo en tarjeta de acciones rapidas
- logo en franja contextual superior del shell
- logo dentro de cada tarjeta individual de reportes

### Reubicar
- en reportes, dejar la marca solo en el encabezado general de la pagina o del exportable, no en cada card

## Criterio de diseño recomendado

TuInventario no necesita "mas logo". Necesita "mejor posicion del logo".

La marca debe:
- abrir la experiencia
- firmar el sistema
- dar confianza

No debe:
- actuar como icono repetido
- rellenar espacios vacios
- competir con acciones y datos

## Veredicto

La direccion general de marca va bien, pero la implementacion actual esta pasada de branding dentro del producto operativo. Conviene una segunda iteracion mas sobria:

- menos apariciones del logo
- mejor jerarquia
- mas foco en contenido y acciones
- marca presente, pero no invasiva
