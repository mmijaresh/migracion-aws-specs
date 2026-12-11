---
id: HU-SIT-003
title: Creación manual de Código Único de Sitio desde Formulario
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: sites_inventory
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
applicable_business_rules:
  - RN-SIT-001
  - RN-SIT-002
  - RN-SIT-006
  - RN-SIT-012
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
  - RN-GLO-002
status: Validado_Funcional
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x
  database: PostgreSQL
  event_broker: Apache Kafka
  object_storage: AWS S3
---

# HU-SIT-003 -- Creación manual de Código Único de Sitio desde Formulario

> **Control de Cambios (Ajuste Post-Observación):** Se homologa la taxonomía de rol de usuario en Sección 1 conforme a los roles operativos del sistema (`Operaciones`, `Administrador`, `Implementador`) y la capacidad habilitante `"Crear Codigo Unico"` según matriz RBAC. Resto de secciones preservadas íntegramente.

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Usuario autenticado con rol `Operaciones`, `Administrador` o `Implementador` que posea la capacidad oficial `"Crear Codigo Unico"`
* **Quiero:** Registrar manualmente un nuevo Código Único de Sitio a través de un formulario modal interactivo estructurado en tres pestañas (`Resumen`, `Torre` y `Propietario`), completando sus atributos técnicos, geográficos, estructurales y contractuales
* **Para:** Incorporar de forma inmediata un nuevo sitio al inventario oficial corporativo con validación integral de integridad de datos maestros, garantizando su disponibilidad para operaciones de despliegue, mantenimiento y control de infraestructura

## 2. Reglas de Negocio (RN)
* `RN-SIT-001` [Backend / Numeración]: Generación automática del Código Único correlativo estructurado con el prefijo departamental de 2 letras más 5 dígitos consecutivos sin espacios (ej. `LI00045`), requiriendo el código de departamento oficial (`MSG-SIT-ERR-001`).
* `RN-SIT-002` [Transición / Situación]: Estado Global (`Activo`/`Inactivo`) y Operatividad Global (`Operativo`/`Inoperativo`) no son editables directamente en creación; nacen como Inactivo/Inoperativo por defecto, salvo que `Estado de Requerimiento de Alta` sea 'Finalizado implementación' con Fecha P.E.S. válida.
* `RN-SIT-006` [Validación / Unicidad]: El nombre de estación debe ser unívoco en el inventario. Si colisiona con una estación preexistente, se rechaza la persistencia con `MSG-SIT-ERR-007`.
* `RN-SIT-012` [Seguridad / RBAC]: Visibilidad y activación del botón "NUEVO" restringida a usuarios con permiso `crear codigo unico` (perfiles Administrador y Creador C.U.).
* `RN-SIT-013` [Validación de Formato]: Latitud y Longitud admiten exclusivamente números decimales con separador punto (`.`), con signo negativo. Se bloquean comas (`,`) emitiendo `MSG-SIT-ERR-006`.
* `RN-SIT-014` [Comportamiento Frontend]: Cascada jerárquica territorial sincronizada: Departamento $\rightarrow$ Provincia $\rightarrow$ Distrito $\rightarrow$ Centro Poblado. Al cambiar un nivel superior se reinician los inferiores.
* `RN-SIT-015` [Autocálculo / Integridad]: Al seleccionar Centro Poblado, se resuelven automáticamente en modo solo lectura el código Ubigeo INEI de 10 dígitos y el tipo de zona (`URBANA`/`RURAL`).
* `RN-SIT-016` [Cascada Estructural]: En pestaña Torre, el selector `Mimetizado` depende de `Mimetizado tipo`. Si es `NO REQUIERE`, se fija en `NO APLICA`.
* `RN-SIT-017` [Activación Condicional]: En pestaña Propietario (componentes Infraestructura, Piso, Servidumbre y Suministro), `Clasificación tercero` se habilita y exige solo si `Tipo de Adquisición = Tercero`.
* `RN-SIT-018` [Bloqueante / Multi-pestaña]: Al presionar "GUARDAR", se validan sincrónicamente las 3 pestañas. Ante campos vacíos o inválidos se emite `MSG-SIT-ERR-005` y se destacan los controles en rojo.
* `RN-SIT-020` [Lógica Reactiva / Fechas]: Derivación de situación y control de fechas según `Estado de Requerimiento de Alta`. En 'Finalizado implementación', la Fecha P.E.S. es obligatoria (`MSG-SIT-ERR-008`) y activa el sitio.
* `RN-SIT-024` [Condicional Celular]: La sección/pestaña `Estación Móvil` aplica obligatoriamente solo cuando `Tipo de estación` es `EB`/`EBC` o `HBTS`. Para otros tipos (`CATV`, `CAV`, `ERMO`, `URA`, `LOCAL`, `PASIVO`, `RFO`) no aplica, se limpia y persiste en nulo.
* `RN-SIT-025` [Reactividad Ubicación Torre]: Si `Ubicación de torre = INDOOR`, se deshabilitan y limpian `Clasificación de torre` y `Tipo de torre`. Si es `OUTDOOR`, se activan como obligatorios.
* `RN-SIT-026` [Reactividad Alturas]: Si `Clasificación de torre = GREENFIELD`, `Altura de edificio (m)` se deshabilita y limpia. Si es `ROOFTOP` o `MOVIL`, se vuelve obligatoria. Formato numérico decimal en metros.
* `RN-GLO-002` [Seguridad]: Autenticación obligatoria mediante token JWT Bearer.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Requiere scope `sites_inventory:sites:create` verificado en API Gateway y `@PreAuthorize("hasAuthority('sites_inventory:sites:create')")`.
* **Endpoints API (OpenAPI Contract):**
  * `POST /api/v1/sitios` -> Registra un nuevo sitio con sus 3 componentes (`201 Created` con `SitioCreadoDTO`, `400 Bad Request` con `MSG-SIT-ERR-005` / `MSG-SIT-ERR-006` / `MSG-SIT-ERR-008`, `403 Forbidden` con `MSG-SIT-ERR-009`, `409 Conflict` con `MSG-SIT-ERR-007`).
  * `GET /api/v1/maestros/ubigeo/departamentos` -> Catálogo oficial de 25 departamentos.
  * `GET /api/v1/maestros/ubigeo/departamentos/{depId}/provincias` -> Provincias por departamento.
  * `GET /api/v1/maestros/ubigeo/provincias/{provId}/distritos` -> Distritos por provincia.
  * `GET /api/v1/maestros/ubigeo/distritos/{distId}/centros-poblados` -> Búsqueda de centros poblados y resolución de UBIGEO 10 dígitos.
* **Modelo Relacional (DDL SQL):**
  * Tablas impactadas transaccionalmente: `sitios`, `estaciones_moviles`, `ubicaciones_sitio`, `torres_sitio`, `propietarios_sitio`, `suministros_electricos_sitio`.
  * Restricciones: `uk_sitios_nombre_estacion` (`UNIQUE`), `uk_sitios_codigo_unico` (`UNIQUE`).
* **Eventos Asíncronos / Observabilidad:**
  * Publicación de evento de dominio en Amazon MSK: tópico `telecom.sites.eventos.v1` con clave `codigoUnico` y evento `SitioCreadoEvent`.
  * Métrica Micrometer: `sites.creation.count` y `sites.creation.latency` etiquetadas por departamento y tipo de estación.

## 4. Criterios de Aceptación BDD (Perspectiva QA)

@HU-SIT-003 @smoke @happy_path
Scenario: Creación exitosa de un Código Único de tipo EB Outdoor Greenfield
  Given el usuario autenticado con permiso "crear codigo unico" pulsa el botón "NUEVO" en la grilla de Códigos Únicos
  And el sistema despliega el formulario modal posicionado en la pestaña "Resumen"
  When ingresa el Nombre de Estación "CIUDAD_BLANCA_1", Tipo de estación "EBC", Medio Tx "FIBRA ÓPTICA", Tipo Adquisición "Propio" y Propietario Servicio "INTEGRATEL PERU S.A.A."
  And en Estación Móvil selecciona Estado de Requerimiento "Finalizado implementación" y Fecha P.E.S. "15/10/2026"
  And en Ubicación ingresa Dirección "Av. Principal 123", Latitud "-16.409047", Longitud "-71.537451", selecciona Departamento "AREQUIPA", Provincia "AREQUIPA", Distrito "AREQUIPA", Centro Poblado "AREQUIPA" y MSNM "2325"
  And en la pestaña "Torre" selecciona Ubicación "OUTDOOR", Clasificación "GREENFIELD", Tipo de torre "Autosoportada", Altura torre "40.00" y Mimetizado tipo "NO REQUIERE"
  And en la pestaña "Propietario" completa Infraestructura con Indicativo "Sin renta", Adquisición "Propio" y Empresa "INTEGRATEL PERU S.A.A."
  And pulsa el botón "GUARDAR"
  Then el sistema valida exitosamente las tres pestañas y persiste el sitio
  And genera automáticamente el Código Único correlativo con prefijo "AR" (ej. "AR00012")
  And asigna Estado Global "ACTIVO" y Operatividad Global "OPERATIVO"
  And cierra la ventana modal retornando a la grilla con el nuevo sitio al inicio
  And despliega una notificación Toast verde con el mensaje "El código unico se ha creado correctamente." (MSG-SIT-SUC-001)

@HU-SIT-003 @validation @negative
Scenario: Bloqueo de persistencia por campos obligatorios vacíos en múltiples pestañas
  Given el usuario se encuentra completando el formulario de nuevo sitio
  When ingresa únicamente los datos de la pestaña "Resumen" omitiendo campos mandatorios en "Torre" y "Propietario"
  And pulsa el botón "GUARDAR"
  Then el sistema bloquea el envío de la petición al backend
  And despliega un banner de alerta con el mensaje MSG-SIT-ERR-005 "Existen campos obligatorios pendientes de completar. Por favor revise las pestañas del formulario."
  And resalta con borde rojo los controles obligatorios pendientes en cada pestaña

@HU-SIT-003 @validation @reactivity
Scenario: Reactividad estructural en pestaña Torre al seleccionar ubicación Indoor
  Given el usuario se encuentra en la pestaña "Torre" del formulario modal
  When selecciona la opción "INDOOR" en el campo "Ubicación de torre"
  Then los selectores "Clasificación de torre" y "Tipo de torre" se deshabilitan inmediatamente y limpian sus valores
  And el campo "Altura de edificio (m)" se desactiva y queda limpio
  And dichos campos quedan exentos de validación de obligatoriedad al guardar

@HU-SIT-003 @validation @reactivity
Scenario: Condicionalidad de sección Estación Móvil para tipos de estación no celulares
  Given el usuario se encuentra en la pestaña "Resumen"
  When selecciona en "Tipo de estación" el valor "LOCAL"
  Then la sección "Estación Móvil" se desactiva y limpia sus campos automáticamente
  And el usuario puede guardar el sitio sin ingresar datos de requerimiento de alta ni fechas celulares

@HU-SIT-003 @conflict @negative
Scenario: Rechazo de creación por colisión de Nombre de Estación existente
  Given existe en inventario un sitio con Nombre de Estación "LIMA_CENTRO_1"
  When el usuario intenta registrar un nuevo sitio con el Nombre de Estación "LIMA_CENTRO_1" y pulsa "GUARDAR"
  Then el backend rechaza la solicitud retornando HTTP 409 Conflict
  And la interfaz despliega el mensaje de error MSG-SIT-ERR-007 "El nombre de estación o código único ya se encuentra registrado en el inventario."

@HU-SIT-003 @security @negative
Scenario: Restricción de acceso a creación para usuario sin permiso
  Given un usuario autenticado con rol de solo consulta que no posee el permiso "crear codigo unico"
  When accede a la grilla principal de Códigos Únicos
  Then la barra de acciones superior no renderiza el botón "NUEVO"
  And si intenta invocar directamente el endpoint POST /api/v1/sitios recibe una respuesta HTTP 403 Forbidden

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR SLA:** Tiempo de respuesta de creación transaccional $< 500\text{ ms}$ en $p95$. Carga de catálogos en cascada $< 150\text{ ms}$.
* **Cobertura TDD:** Cobertura de pruebas unitarias y de integración backend $\ge 85\%$. Pruebas de componentes Angular con Karma/Jasmine $\ge 80\%$.
* **DoR Checklist:** Reglas `RN-SIT-001`, `RN-SIT-002`, `RN-SIT-006`, `RN-SIT-012`, `RN-SIT-013`, `RN-SIT-014`, `RN-SIT-015`, `RN-SIT-016`, `RN-SIT-017`, `RN-SIT-018`, `RN-SIT-020`, `RN-SIT-024`, `RN-SIT-025`, `RN-SIT-026` y `RN-GLO-002` formalizadas en glosario; catálogo de mensajes `MSG-SIT` validado; capturas de referencia As-Is inspeccionadas para las 3 pestañas; contratos OpenAPI y esquema DDL definidos.
* **DoD Checklist:** Validación integral reactiva en cliente y validación simétrica en backend operando; generación unívoca de correlativo departamental comprobada; pruebas BDD automatizadas ejecutadas en verde; notificación Toast desplegada; registro en matriz de dominio formalizado; PR revisado y aprobado para Staging.
