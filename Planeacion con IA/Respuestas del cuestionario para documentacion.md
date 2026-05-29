# Respuestas del cuestionario - TuInventario

## Resumen de decisiones tomadas

- Proyecto: plataforma de inventario y prestamos para hogares, negocios y organizaciones.
- Enfoque MVP: aplicacion web responsive desde el inicio; app movil nativa en fase 2.
- Frontend: React + TypeScript + Vite + React Router + Tailwind + shadcn/ui + TanStack Query + Zustand.
- Backend: Spring Boot con Java 21, arquitectura modular por dominios, JPA/Hibernate, WebSockets y API REST versionada.
- Base de datos: PostgreSQL con migraciones desde el inicio.
- Despliegue sugerido: Vercel para frontend, Render para backend y Supabase/PostgreSQL para base de datos y archivos.

## Bloque 1: Vision del negocio

1. Idea de negocio: plataforma para controlar inventarios, movimientos, ubicaciones y prestamos de articulos en tiempo real desde una sola aplicacion.
2. Problema que resuelve: evita perder visibilidad sobre que articulos existen, donde estan, cuantos hay, quien los movio y cuales fueron prestados o devueltos.
3. Usuario principal: propietario o responsable de inventario de un hogar, negocio pequeno/mediano u organizacion.
4. Tipos de usuario: propietario/admin, gestor de inventario, colaborador/consulta y cliente o prestatario.
5. Objetivo principal del MVP: registrar y consultar con confiabilidad todo el inventario y sus movimientos, incluyendo prestamos y devoluciones.
6. Imprescindibles en la primera version: autenticacion, roles, articulos, categorias, ubicaciones, entradas/salidas/ajustes/traslados, historial, prestamos, reportes basicos y actualizacion en tiempo real.
7. Segunda fase: app movil nativa, lector QR/codigo de barras, alertas automaticas, modo offline, adjuntos avanzados y analitica mas profunda.
8. Criterio de exito: que el usuario pueda operar su inventario diario sin Excel ni cuadernos y reduzca diferencias de stock y perdidas por falta de control.
9. Competidores o referencias: Sortly, Zoho Inventory, Odoo Inventory, Snipe-IT y hojas de calculo personalizadas.
10. Diferenciador: combina inventario general, trazabilidad por ubicacion, movimientos en tiempo real y gestion de prestamos en una experiencia simple para negocios y organizaciones pequenas.

## Bloque 2: Dominio y reglas de negocio

11. Flujo principal del negocio: crear espacio de trabajo, configurar categorias/ubicaciones/usuarios, registrar articulos, cargar stock inicial, registrar movimientos, gestionar prestamos y consultar reportes.
12. Acciones por usuario: admin configura todo y aprueba prestamos; gestor crea y mueve inventario; colaborador consulta y registra movimientos permitidos; prestatario solicita y consulta sus prestamos.
13. Acciones prohibidas por usuario: prestatario no administra inventario; colaborador no cambia permisos ni elimina historicos; gestor no cambia configuracion critica; solo admin puede cerrar prestamos manualmente o ajustar permisos.
14. Datos obligatorios: nombre del articulo, tipo, categoria, unidad de medida, ubicacion inicial, cantidad o existencia inicial, organizacion, responsable del movimiento y fechas de prestamo cuando aplique.
15. Validaciones importantes: no permitir stock negativo, no prestar mas de lo disponible, fecha de devolucion posterior o igual a fecha de salida, cantidades mayores a cero y transiciones de estado validas.
16. Reglas segun tipo de usuario: permisos, visibilidad de datos, aprobacion de prestamos y capacidad de ajustar stock dependen del rol.
17. Eventos importantes: registro, login, creacion/edicion de articulo, entrada, salida, ajuste, traslado, solicitud de prestamo, aprobacion, entrega, devolucion, dano, perdida y generacion de reporte.
18. Estados de entidades: articulo activo/archivado; prestamo pendiente/aprobado/rechazado/entregado/devuelto/vencido/cancelado; item disponible/reservado/en prestamo/en mantenimiento/danado/perdido.
19. Disparadores de cambio de estado: aprobacion cambia una solicitud a aprobada, entrega cambia a entregado, vencimiento sin devolucion cambia a vencido y devolucion valida cambia a devuelto y disponible.
20. Reglas que nunca deben romperse: el historial no se borra, el stock no puede quedar inconsistente, un articulo prestado no puede estar simultaneamente disponible y toda accion critica debe quedar auditada.
21. Calculos de negocio: stock actual, stock disponible, stock reservado, stock en prestamo, saldo por ubicacion, movimientos por periodo y dias de atraso de prestamos.
22. Fechas limite importantes: fecha de prestamo, fecha comprometida de devolucion, fecha real de devolucion y rangos de reportes.
23. Restricciones por pais/ciudad/moneda/idioma: sin restricciones duras en el MVP; idioma inicial espanol y zona horaria configurable, empezando por Colombia.
24. Procesos manuales a automatizar luego: recordatorios de devolucion, alertas de bajo stock, cierres diarios/semanales y envio automatico de reportes.

## Bloque 3: Usuarios y autenticacion

25. Registro de usuarios: el propietario crea la cuenta y el espacio de trabajo; los usuarios internos se invitan por email; el prestatario puede registrarse al solicitar un prestamo.
26. Tipo de login: email y contrasena en el MVP.
27. Verificacion por correo: si, al menos para usuarios internos y administradores.
28. Recuperacion de contrasena: si.
29. Roles y permisos: si, obligatorios desde la primera version.
30. Permisos exactos: admin gestiona todo; gestor administra inventario y prestamos sin tocar configuracion critica; colaborador consulta y registra operaciones permitidas; prestatario solo crea y revisa sus solicitudes/prestamos.
31. Perfil editable: si, con nombre, telefono, foto opcional y preferencias basicas.
32. Auditoria de acciones: si, para creacion, edicion, eliminacion logica, movimientos, cambios de estado y prestamos.
33. Sesiones/JWT/refresh token: JWT de corta duracion con refresh token seguro y expiracion controlada.
34. Usuarios bloqueados/suspendidos/eliminados logicamente: si, con soft delete y bloqueo temporal o permanente.

## Bloque 4: Funcionalidades del frontend

35. Pantallas obligatorias del MVP: login/registro, dashboard, lista de articulos, detalle de articulo, formulario de articulo, movimientos, prestamos, solicitud publica de prestamo, reportes, usuarios/roles y configuracion.
36. Acciones por pantalla: dashboard resume estado; inventario busca/filtra/edita; detalle muestra historial y ubicacion; movimientos registra entradas/salidas/traslados; prestamos gestiona solicitud-entrega-devolucion; reportes exporta; configuracion administra catalogos y usuarios.
37. Panel de administracion: si.
38. Dashboard con metricas: si, con total de articulos, stock critico, movimientos recientes, prestamos activos y vencidos.
39. Buscadores/filtros/paginacion/tablas: si, son esenciales.
40. Formularios largos o paso a paso: formularios medianos; solo el onboarding inicial puede ser paso a paso.
41. Carga de archivos o imagenes: si, al menos fotos opcionales de articulos y adjuntos simples en prestamos.
42. Notificaciones dentro de la app: si, para confirmaciones, errores, solicitudes y alertas de prestamos vencidos.
43. Responsive movil desde el inicio: si, obligatorio.
44. Estilo visual: moderno, limpio, operativo y profesional, con foco en velocidad de uso.
45. Identidad visual existente: no por ahora; se puede iniciar con una identidad neutral azul/verde y luego personalizar.
46. Referencias visuales: dashboards tipo Linear/Notion/Stripe por claridad, pero orientados a inventario operativo.
47. Accesibilidad: basica bien hecha desde el MVP, con contraste, foco visible, labels y navegacion por teclado en flujos principales.
48. Varios idiomas: no en el MVP; solo espanol.
49. Partes criticas del front: busqueda rapida, registro de movimientos, disponibilidad visible, estados claros y flujo de prestamo/devolucion sin friccion.
50. Errores de UX a evitar: formularios confusos, estados ambiguos, acciones destructivas sin confirmacion, ocultar stock real y no mostrar quien hizo cada cambio.

## Bloque 5: Funcionalidades del backend

51. Modulos del backend: autenticacion, organizaciones, usuarios/roles, categorias, unidades, ubicaciones, articulos, movimientos, prestamos, clientes/prestatarios, reportes, archivos, notificaciones y auditoria.
52. CRUD por modulo: CRUD completo para usuarios, articulos, categorias, ubicaciones, clientes y configuraciones; operaciones controladas para movimientos, prestamos, estados y reportes.
53. Endpoints obligatorios: auth/signup-login-refresh-me, users, roles, items, categories, locations, movements, loans, borrowers, reports, dashboard, audit-log y files.
54. Procesos automaticos o programados: si, para marcar prestamos vencidos, enviar recordatorios y generar reportes periodicos.
55. Envio de correos: si, para verificacion, recuperacion y recordatorios de prestamos.
56. PDFs/reportes/exportaciones: si, al menos CSV y PDF para inventario, movimientos y prestamos.
57. Integraciones externas: email en MVP; WhatsApp, QR/codigo de barras y calendario en fase 2.
58. WebSockets o tiempo real: si, para reflejar cambios de inventario y prestamos en tiempo real a todos los usuarios conectados.
59. API REST o GraphQL: REST.
60. Versionado de API: si, desde el inicio con `/api/v1`.
61. Logs de negocio ademas de tecnicos: si.
62. Errores de backend con manejo especial: stock insuficiente, conflicto de concurrencia, permisos insuficientes, recurso no encontrado, transicion de estado invalida y duplicados unicos.

## Bloque 6: Base de datos

63. Entidades principales: organization, user, role, membership, category, unit, location, item, item_image, stock_movement, stock_snapshot, borrower, loan_request, loan, loan_item, audit_log y notification.
64. Campos clave por entidad: item(nombre, sku, tipo, descripcion, unidad, estado); movement(tipo, cantidad, origen, destino, motivo); loan(fechas, estado, responsable); borrower(nombre, email, telefono); location(nombre, tipo).
65. Relaciones entre entidades: una organizacion tiene usuarios, categorias, ubicaciones, articulos y prestamos; un articulo pertenece a categoria y ubicacion; un prestamo pertenece a un prestatario y contiene uno o varios articulos.
66. Datos unicos: email de usuario, slug de organizacion, SKU por organizacion, nombre de categoria por organizacion y nombre de ubicacion por organizacion cuando no haya jerarquia duplicada.
67. Datos obligatorios: organizacion, usuario responsable, nombre de articulo, tipo, categoria, unidad, ubicacion y cantidades/fechas segun la operacion.
68. Datos con historial o trazabilidad: stock, cambios de ubicacion, cambios de estado, prestamos, devoluciones, ajustes y cambios de permisos.
69. Entidades que no se pueden borrar fisicamente: articulos, movimientos, prestamos, auditoria y usuarios con actividad historica.
70. Soft delete: si.
71. Datos iniciales semilla: roles base, unidades comunes, estados base, categorias ejemplo y ubicacion principal.
72. Volumen esperado al inicio: 1 a 20 organizaciones, hasta 10.000 articulos totales y hasta 100.000 movimientos.
73. Volumen esperado en 6-12 meses: hasta 100 organizaciones, 100.000 articulos totales y 1 a 5 millones de movimientos.
74. Base de datos preferida: PostgreSQL.
75. Migraciones desde el principio: si.
76. Base local lista para migrar a nube: si, obligatorio.
77. Proveedor gratis a futuro: Supabase para PostgreSQL y almacenamiento, manteniendo el backend propio.

## Bloque 7: Pruebas y calidad

78. Nivel de exigencia con testing: medio-alto.
79. Tests unitarios en frontend: si, en componentes y hooks criticos.
80. Tests unitarios en backend: si, en servicios, validaciones y reglas de negocio.
81. Tests de integracion API/base de datos: si.
82. Tests end-to-end del flujo principal: si.
83. Flujos obligatoriamente cubiertos: login, alta de articulo, entrada, salida, traslado, prestamo, devolucion, permisos y generacion de reportes.
84. Cobertura minima: 70 por ciento en backend y cobertura alta en flujos criticos aunque el frontend no busque un numero extremo.
85. Linting y formateo automaticos: si.
86. Reglas de calidad concretas: nombres claros, DTOs separados, servicios delgados, validaciones centralizadas, componentes pequenos, hooks reutilizables y cero logica de negocio en vistas.
87. Documentar toda decision importante: si.

## Bloque 8: Seguridad

88. Manejo de datos sensibles: si, moderado.
89. Datos personales/financieros/documentos: personales basicos si; financieros no en el MVP; documentos solo adjuntos opcionales.
90. Cifrado necesario: hashing de contrasenas, HTTPS obligatorio y cifrado de tokens/secretos sensibles en almacenamiento cuando aplique.
91. Control de intentos fallidos de login: si.
92. Rate limiting: si.
93. Permisos por recurso ademas de por rol: si, con aislamiento por organizacion y validacion por recurso.
94. Registro de cambios criticos: si.
95. Requisitos legales o normativos: cumplimiento basico de habeas data y buenas practicas de proteccion de datos personales.
96. Riesgos principales: perdida de datos, errores humanos, acceso no autorizado y movimientos mal registrados.

## Bloque 9: Infraestructura y despliegue

97. Ejecucion local con Docker o sin Docker: con Docker desde el inicio.
98. Desarrollo local con un solo comando: si.
99. Frontend y backend en repos distintos o uno solo: uno solo.
100. Monorepo o proyectos independientes: monorepo.
101. Entornos contemplados: local, staging y produccion.
102. CI/CD desde el inicio: si, al menos para tests, lint y despliegue controlado.
103. Despliegue del frontend: Vercel.
104. Despliegue del backend: Render.
105. Base de datos a futuro: Supabase PostgreSQL.
106. Almacenamiento de archivos: si, para imagenes de articulos y adjuntos simples.
107. Variables de entorno documentadas: si.
108. Manual de despliegue paso a paso: si.

## Bloque 10: Documentacion para la otra IA

109. Documentacion pensada para: neutral, pero optimizada para Codex, Cursor y Claude.
110. Significado de skills: instrucciones reutilizables por area, con reglas, pasos, checklists y criterios de salida.
111. Skills separadas por area: si.
112. Prompts secuenciales: si.
113. Estructura de cada skill: objetivo, entradas, salidas, pasos, restricciones y criterios de aceptacion.
114. Obligar a documentar cambios antes de seguir: si.
115. Prompts separados para crear codigo y para revision: si.
116. Archivos de reglas globales: si.
117. Plantillas para historias, entidades, endpoints y pantallas: si.
118. Hoja de ruta completa por fases: si.
119. Checklist de listo para produccion: si.
120. Archivo maestro con orden de lectura: si.

## Bloque 11: Preferencias tecnicas

121. React con JavaScript o TypeScript: TypeScript.
122. Vite, Next.js o React puro con Vite: Vite.
123. Libreria UI o CSS: Tailwind CSS + shadcn/ui.
124. Manejo de estado global: Zustand para estado cliente y TanStack Query para estado del servidor.
125. React Router: si.
126. Spring Boot con Java: Java 21.
127. Arquitectura: modular monolith por dominios con capas claras.
128. JPA/Hibernate: si.
129. Swagger/OpenAPI: si.
130. MapStruct/Lombok: MapStruct si, Lombok si para reducir boilerplate controlado.
131. Manejo de errores con formato estandar: si.
132. Logs estructurados: si.
133. Dockerfiles y docker-compose desde el inicio: si.

## Bloque 12: Operacion real del negocio

134. Primeros usuarios reales: propietarios y responsables de inventario con equipos pequenos de 1 a 10 personas.
135. Usuarios simultaneos iniciales: 5 a 50.
136. Soporte humano detras del sistema: si, al menos el administrador del espacio de trabajo.
137. Tareas que hoy se hacen sin software: conteos manuales, Excel, WhatsApp, libretas y memoria informal del encargado.
138. Parte a automatizar primero: registro de movimientos y prestamos con historial confiable.
139. Parte mas costosa si queda mal hecha: calculo de stock y control de prestamos/devoluciones.
140. Parte que generaria mas ahorro si sale bien: visibilidad del inventario y trazabilidad de movimientos para evitar compras repetidas, perdidas y faltantes.
141. Parte que necesita maxima confiabilidad: movimientos de stock, cambios de ubicacion y estados de prestamo.
142. Parte que puede ser simple en la primera version: branding, reportes avanzados, analitica compleja y automatizaciones sofisticadas.

## Bloque 13: Entregables que se quieren generar

143. Idioma de la documentacion final: espanol.
144. Nombres de archivos y carpetas: ingles para el codigo y espanol para documentos de negocio si hace falta.
145. Tipo de prompts: claros, estrictos y accionables, sin ser innecesariamente largos.
146. Ejemplos dentro de cada archivo: si.
147. Diagramas: si, de flujo, arquitectura y entidades.
148. Historias de usuario formales: si.
149. Criterios de aceptacion tipo QA: si.
150. Backlog priorizado: si.
151. Definicion tecnica de endpoints y DTOs sin codigo aun: si.
152. Modelo relacional detallado: si.
153. Documento de riesgos del proyecto: si.
154. Documento de decisiones de arquitectura: si.
155. Guia para que otra IA no rompa consistencia entre archivos: si.

## Bloque 14: Cierre

156. Nombre del proyecto: TuInventario.
157. Dominio o nombre comercial: aun no definido; por ahora usar TuInventario como nombre de trabajo.
158. Algo critico no preguntado: el sistema debe soportar tanto consumibles como activos prestables dentro del mismo inventario y manejar unidades distintas como unidades, kg o litros.
159. Algo que no debe hacer la IA: no sobredisenar el MVP, no meter pagos/ERP/contabilidad sin pedirlo y no cambiar el flujo base de inventario + prestamos.
160. Enfoque final de la documentacion: MVP rapido, pero montado sobre una base solida para escalar a web y movil sin rehacer el sistema.
