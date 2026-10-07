---
id: HU-SIT-004
title: Edición y Actualización de Atributos de Código Único
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: sites_inventory
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-003
applicable_business_rules:
  - RN-SIT-006
  - RN-SIT-013
  - RN-SIT-014
  - RN-SIT-015
  - RN-SIT-016
  - RN-SIT-017
  - RN-SIT-018
  - RN-SIT-020
  - RN-SIT-024
  - RN-SIT-025
  - RN-SIT-026
  - RN-SIT-027
  - RN-SIT-028
  - RN-SIT-029
  - RN-SIT-030
  - RN-SIT-031
  - RN-GLO-002
status: Validado_Funcional
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x
  database: PostgreSQL
  event_broker: None
  object_storage: AWS S3
---

# HU-SIT-004 -- Edición y Actualización de Atributos de Código Único

> **Control de Cambios (Ajuste Post-Observación):** Se homologa la taxonomía de rol de usuario en Sección 1 conforme a los roles operativos del sistema (`Administrador`, `Operaciones`, `Contratos`, `Regulatorio`, `Reubicador`, `Desmontador`, `Planning`) y la capacidad habilitante `"Editar Codigo Unico"` según matriz RBAC y `RN-SIT-027`. Resto de secciones preservadas íntegramente.

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Usuario autenticado con rol `Administrador`, `Operaciones`, `Contratos`, `Regulatorio`, `Reubicador`, `Desmontador` o `Planning` que cuente con la capacidad oficial `"Editar Codigo Unico"` y permisos granulares de edición por sección según la asignación de perfil del sistema
* **Quiero:** Modificar los atributos técnicos, físicos, de ubicación territorial, situación operativa y componentes patrimoniales de un sitio existente mediante un formulario modal interactivo protegido por permisos granulares por sección/campo
* **Para:** Mantener sincronizada la ficha técnica del sitio ante adendas contractuales, replanteos de ingeniería o ceses de operación (bajas), garantizando la integridad de los datos mediante gobernanza RBAC y una bitácora transaccional inmutable de auditoría para prevenir alteraciones no autorizadas y sustentar fiscalizaciones operativas

## 2. Reglas de Negocio (RN)
* `RN-SIT-027` [Seguridad / RBAC]: Permisos granulares de edición:
  * `Editar código único`: Acceso general al formulario de edición y atributos base.
  * `Edit fecha baja sitio`: Control exclusivo sobre el campo `Fecha de baja de sitio` (en caso contrario permanece en solo lectura).
  * `Editar leyenda de ubicación`: Habilita edición de la sección Ubicación (en caso contrario modo solo lectura).
  * `Editar leyenda de torre`: Habilita edición de la pestaña Torre (en caso contrario modo solo lectura).
  * `Editar nombre de estación`: Habilita edición del `Nombre de Estación` (en caso contrario solo lectura; no incluye botón de sugerir nombres).
* `RN-SIT-028` [Lógica Reactiva / Cierre Operativo]: Al registrar una `Fecha de baja de sitio` válida, `Estado Global` pasa automáticamente a `Inactivo` y `Operatividad Global` a `Inoperativo`, bloqueándose ambos switches para edición manual. Al borrar la fecha de baja, ambos switches se desbloquean y vuelven a ser editables.
* `RN-SIT-029` [Cálculo Dinámico / Tráfico]: Al actualizar la `Fecha última de tráfico registrado`, se evalúa ventana de 90 días: si es $\le 90\text{ días}$, badge "Con tráfico" (verde); si es $> 90\text{ días}$ o vacía, badge "Sin tráfico" (gris/alerta). El cambio se consolida y refleja visualmente al guardar.
* `RN-SIT-030` [Notificación / UI]: Tras persistir exitosamente los cambios, se despliega una ventana modal informativa de confirmación con el mensaje: *"Los datos han sido guardados satisfactoriamente."* (`MSG-SIT-SUC-002`). Al presionar "Aceptar", se cierra y se refresca la grilla.
* `RN-SIT-031` [Auditoría Transaccional / Integridad]: Toda modificación persiste atómicamente un registro inmutable en la bitácora (`sitios_auditoria_log`) capturando usuario, timestamp y detalle comparativo de valores anteriores vs. valores nuevos. Si la inserción de auditoría falla, se revierte toda la transacción (rollback) con `MSG-SIT-ERR-013`.
* `RN-SIT-006` [Validación / Unicidad]: Si el usuario edita el `Nombre de Estación`, el backend valida que no colisione con otro sitio en inventario (`MSG-SIT-ERR-007`).
* `RN-SIT-013` [Validación]: Formato decimal estricto con punto para coordenadas si la sección Ubicación es modificada (`MSG-SIT-ERR-006`).
* `RN-SIT-014` y `RN-SIT-015` [Integridad Territorial]: Cascada jerárquica territorial y recálculo automático de Ubigeo (10 dígitos) y Tipo de Zona en solo lectura.
* `RN-SIT-016` [Cascada Estructural]: Mimetizado secundario dependiente de `Mimetizado tipo`.
* `RN-SIT-017` [Condicional]: Exigencia de `Clasificación tercero` si `Tipo de Adquisición = Tercero`.
* `RN-SIT-018` [Bloqueante]: Validación integral de obligatoriedad en todas las secciones habilitadas al pulsar GUARDAR (`MSG-SIT-ERR-005`).
* `RN-SIT-020` y `RN-SIT-024` [Capa Móvil]: Reactividad de fechas y estados de alta condicionales a tipologías celulares (`EB`/`EBC`, `HBTS`).
* `RN-SIT-025` y `RN-SIT-026` [Torre]: Reactividad Indoor/Outdoor y obligatoriedad de altura de edificio para clasificación `ROOFTOP` o `MOVIL`.
* `RN-GLO-002` [Seguridad]: Autenticación obligatoria mediante token JWT Bearer.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Requiere scope base `sites_inventory:sites:update` más scopes granulares en JWT: `sites_inventory:sites:edit_baja`, `sites_inventory:sites:edit_ubicacion`, `sites_inventory:sites:edit_torre`, `sites_inventory:sites:edit_nombre`.
* **Endpoints API (OpenAPI Contract):**
  * `PUT /api/v1/sitios/{codigoUnico}` -> Actualiza los atributos del sitio y genera bitácora atómica (`200 OK` con `SitioActualizadoDTO`, `400 Bad Request` con `MSG-SIT-ERR-005` / `MSG-SIT-ERR-006` / `MSG-SIT-ERR-008`, `403 Forbidden` con `MSG-SIT-ERR-009`, `404 Not Found` con `MSG-SIT-ERR-004`, `409 Conflict` con `MSG-SIT-ERR-007`, `500 Internal Server Error` con `MSG-SIT-ERR-013`).
  * `GET /api/v1/sitios/{codigoUnico}/auditoria` -> Consulta paginada de la bitácora de auditoría histórica para la vista `/uniquecodes/logdetails/{codigo}`.
* **Modelo Relacional (DDL SQL):**
  * Tabla de Auditoría Inmutable: `sites_inventory.sitios_auditoria_log` (`id`, `sitio_id`, `codigo_unico`, `usuario_id`, `nombre_usuario`, `campo_modificado`, `valor_anterior`, `valor_nuevo`, `fecha_hora`).
  * Tablas actualizadas: `sitios`, `estaciones_moviles`, `ubicaciones_sitio`, `torres_sitio`, `propietarios_sitio`, `suministros_electricos_sitio`.
* **Integración Externa:**
  * No publica eventos en Apache Kafka hacia sistemas externos (SAP PM, Remedy); el alcance es estrictamente interno dentro de `ms-sites-inventory`.
  * Trazabilidad en logs internos mediante Micrometer y CloudWatch Logs.

## 4. Criterios de Aceptación BDD (Perspectiva QA)

@HU-SIT-004 @smoke @happy_path
Scenario: Actualización exitosa de estación general y componentes por gestor con permisos base
  Given un usuario autenticado con permiso "Editar código único" abre el menú de fila del sitio "PI00901"
  When selecciona la opción "Editar Código"
  Then el sistema abre el formulario modal precargando los datos vigentes del sitio "PI00901"
  And los campos "Código Único", "Código Ubigeo" y "Tipo de Zona" se muestran deshabilitados en solo lectura
  When el usuario actualiza Medio Tx a "MICROONDAS" y modifica el Propietario del Piso
  And pulsa el botón "GUARDAR"
  Then el sistema valida las secciones habilitadas y persiste los cambios atómicamente
  And registra en la tabla de auditoría los valores anteriores y nuevos con el timestamp actual
  And despliega el diálogo modal informativo con el mensaje "Los datos han sido guardados satisfactoriamente." (MSG-SIT-SUC-002)
  When el usuario pulsa "Aceptar" en el modal informativo
  Then el diálogo se cierra y la grilla principal actualiza la fila del sitio "PI00901"

@HU-SIT-004 @reactivity @baja_sitio
Scenario: Registro de Fecha de Baja fuerza Inactividad e Inoperatividad con bloqueo de switches
  Given el usuario cuenta con el permiso específico "Edit fecha baja sitio"
  And se encuentra en el modal de edición del sitio "PI00901" con Estado "Activo" y Operatividad "Operativo"
  When ingresa en el campo Fecha de baja de sitio el valor "10/09/2026"
  Then automáticamente el switch "Estado Global" conmuta a "Inactivo"
  And automáticamente el switch "Operatividad Global" conmuta a "Inoperativo"
  And ambos switch toggles se bloquean y quedan deshabilitados para edición manual
  When el usuario pulsa "GUARDAR" y confirma el modal informativo
  Then en la grilla principal las columnas Estado y Operatividad muestran los badges "Inactivo" e "Inoperativo"

@HU-SIT-004 @reactivity @reversion_baja
Scenario: Reversión de Fecha de Baja desbloquea switches de Estado y Operatividad
  Given el sitio en edición tiene registrada una fecha de baja y sus switches de Estado y Operatividad están bloqueados
  When el usuario con permiso "Edit fecha baja sitio" borra y limpia el campo Fecha de baja de sitio
  Then los switch toggles "Estado Global" y "Operatividad Global" se vuelven a habilitar inmediatamente para edición manual

@HU-SIT-004 @security @rbac
Scenario: Restricción granular de edición para usuario sin permisos específicos de Ubicación y Torre
  Given un usuario autenticado cuenta con "Editar código único" pero carece de "Editar leyenda de ubicación" y "Editar leyenda de torre"
  When abre el modal de edición del sitio "PI00901"
  Then los campos de la pestaña "Resumen / Ubicación" se muestran deshabilitados en solo lectura
  And la pestaña "Torre" se visualiza completamente en modo solo lectura
  And si el frontend o backend intentan alterar campos de torre recibe un error HTTP 403 Forbidden con MSG-SIT-ERR-009

@HU-SIT-004 @conflict @negative
Scenario: Rechazo de edición por duplicidad de Nombre de Estación
  Given el usuario cuenta con el permiso "Editar nombre de estación"
  And existe previamente en inventario un sitio con Nombre de Estación "PIURA_CENTRO_1"
  When modifica el Nombre de Estación del sitio en edición a "PIURA_CENTRO_1" y pulsa "GUARDAR"
  Then el backend rechaza la actualización retornando HTTP 409 Conflict
  And la interfaz despliega el mensaje de error MSG-SIT-ERR-007

@HU-SIT-004 @audit @happy_path
Scenario: Consulta de bitácora histórica en pantalla Log Details
  Given un sitio "PI00901" que ha sido editado previamente
  When el usuario selecciona "Ver Log de Código" desde el menú de fila en la grilla
  Then el sistema navega a la ruta "/uniquecodes/logdetails/PI00901"
  And lista en orden cronológico descendente los eventos de auditoría
  And muestra para cada registro la fecha/hora, usuario, y la comparación detallada entre Valores Anteriores y Valores Nuevos

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR SLA:** Tiempo de respuesta de actualización $< 400\text{ ms}$ en $p95$. Consulta de logs de auditoría $< 250\text{ ms}$.
* **Cobertura TDD:** Cobertura de pruebas unitarias backend y componentes Angular $\ge 85\%$.
* **DoR Checklist:** Reglas `RN-SIT-027` a `RN-SIT-031` formalizadas en glosario; catálogo de mensajes `MSG-SIT` validado; capturas As-Is de edición y log details verificadas; contratos OpenAPI `PUT` y `GET` de auditoría estructurados.
* **DoD Checklist:** Permisos granulares evaluados reactivamente en Angular y verificados en Spring Security; bloqueo reactivo por fecha de baja funcionando; inserción atómica de auditoría comprobada; pruebas BDD automatizadas ejecutadas en verde; pantalla de Log Details operativa; PR aprobado para Staging.
