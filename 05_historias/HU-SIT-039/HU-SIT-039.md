---
id: HU-SIT-039
title: "Edición Individual de Modelos de Antenas y Gestión de Frecuencias Asociadas"
epic: "Gestión de Catálogo de Modelos de Antenas y Frecuencias Técnicas"
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-037
  - HU-SIT-038
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-185
  - RN-SIT-197
  - RN-SIT-198
  - RN-SIT-199
  - RN-SIT-200
  - RN-SIT-201
  - RN-SIT-202
  - RN-SIT-203
  - RN-SIT-204
  - RN-SIT-205
status: Validado_Funcional
priority: High
last_updated: 2026-11-04
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.3.x (Java 21 LTS)
  database: PostgreSQL Aurora 16 (Serverless v2)
  event_broker: Apache Kafka MSK
---

# HU-SIT-039 -- Edición Individual de Modelos de Antenas y Gestión de Frecuencias Asociadas

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Usuario autenticado con perfil técnico o administrativo que posea el permiso oficial **`Editar Modelo Antenas`** (claim `sites:antenna-models:edit`, aplicable a personal interno de Telefónica/Integratel y contratistas de ingeniería autorizados).
* **Quiero:** Modificar la información general de un modelo de antena previamente registrado (nombre comercial/técnico, fabricante/proveedor homologado y tipología de radiación) y gestionar dinámicamente su matriz de frecuencias técnicas (actualizar valores existentes, incorporar nuevas bandas operativas mediante adición dinámica o eliminar frecuencias obsoletas).
* **Para:** Mantener actualizado, depurado y homologado el catálogo nacional de equipamiento radioeléctrico celular sin duplicar registros ni romper la trazabilidad histórica, permitiendo corregir especificaciones de fábrica o habilitar nuevas capacidades multibanda con garantía de consistencia física y validación de impacto sobre las celdas activas en la red.

---

## 2. Reglas de Negocio (RN)

* **`RN-SIT-197` [Control de Acceso y Autorización RBAC para Edición de Modelos]:**
  - Requiere que el token JWT del usuario contenga el permiso oficial `Editar Modelo Antenas` (claim `sites:antenna-models:edit`).
  - Aplica indistintamente a personal interno corporativo y a contratistas/empresas colaboradoras (EECC) autorizadas con dicho permiso.
  - Si el usuario carece del permiso, la opción `Editar modelo antena` en el menú contextual de fila (`⋮`) no se renderiza. Cualquier invocación directa por API responde `HTTP 403 Forbidden` con `MSG-SIT-ERR-140`.
* **`RN-SIT-198` [Precarga de Datos Existentes y Comportamiento del Drawer de Edición]:**
  - Al accionar la edición, el sistema despliega el panel lateral drawer titulado `EDITAR MODELO DE ANTENA` con botón de cierre `✕`.
  - Precarga automáticamente la cabecera: `Nombre`, `Proveedor` y `Tipo`, junto con la totalidad de filas de frecuencias asociadas prellenadas con sus 6 parámetros técnicos numéricos.
  - Si el modelo especificado por identificador no existe en la base de datos o fue eliminado concurrentemente, el backend responde `HTTP 404 Not Found` con `MSG-SIT-ERR-141`.
  - El botón `✕` o clic fuera del modal cierra el panel directamente descartando los cambios no guardados sin desplegar alertas ni diálogos de confirmación preventiva.
* **`RN-SIT-199` [Obligatoriedad y Validación de Atributos Generales en Edición]:**
  - Los atributos `Nombre`, `Proveedor` y `Tipo` son estrictamente obligatorios.
  - Si el usuario vacía el campo `Nombre`, se bordea en rojo y muestra el mensaje `MSG-SIT-ERR-130`: *"El nombre es requerido"*.
  - Si se anula la selección de fabricante o tipología, se resaltan en rojo mostrando `MSG-SIT-ERR-131`: *"El proveedor es requerido"* o `MSG-SIT-ERR-132`: *"El tipo es requerido"*.
* **`RN-SIT-200` [Cardinalidad Mínima y Reconciliación Dinámica de Frecuencias]:**
  - Todo modelo debe mantener al menos un rango de frecuencia registrado (`frecuencias.length >= 1`).
  - El botón `AGREGAR` inserta una nueva fila editable vacía al final del arreglo sin alterar las filas previas.
  - Cada fila cuenta con un botón de eliminación (ícono de papelera). Si solo queda 1 fila en el formulario, el botón permanece deshabilitado (Poka-Yoke) para impedir dejar el modelo sin frecuencias (`MSG-SIT-ERR-134`).
* **`RN-SIT-201` [Formato y Precisión Numérica de Parámetros de Radiofrecuencia]:**
  - En cada fila, los 6 parámetros (`Frecuencia Inferior`, `Frecuencia Superior`, `Ancho Haz Vertical`, `Ancho Haz Horizontal`, `Ganancia Mínima dBi`, `Ganancia Máxima dBi`) son obligatorios, positivos con hasta 5 decimales, utilizando punto (`.`) como separador.
  - Si se ingresan valores no numéricos, vacíos o caracteres inválidos, el campo se resalta en rojo con `MSG-SIT-ERR-133`: *"Ingrese un valor numérico válido"*.
  - Se permite explícitamente el valor `0` en ganancia mínima y máxima para representar ganancias nulas o no especificadas.
* **`RN-SIT-202` [Consistencia Lógica y Validación de Límites en Rangos RF]:**
  - En cada fila, `Frecuencia Superior` debe ser estrictamente mayor que `Frecuencia Inferior` (`frecuencia_superior > frecuencia_inferior`). Incumplimiento bloquea el guardado con `MSG-SIT-ERR-135`.
  - `Ganancia Máxima dBi` debe ser mayor o igual a `Ganancia Mínima dBi` (`ganancia_maxima_dbi >= ganancia_minima_dbi`). Discrepancia bloquea con `MSG-SIT-ERR-136`.
  - **Evaluación On-Submit:** La validación de obligatoriedad, formato y límites lógicos se evalúa en cliente y backend al hacer clic en `GUARDAR` (on-submit).
* **`RN-SIT-203` [Unicidad de Denominación de Modelo en Modificación (Exclusión de Registro Propio)]:**
  - El `Nombre` modificado debe ser único en el catálogo maestro, excluyendo de la validación el identificador propio del modelo en edición (`WHERE UPPER(TRIM(nombre)) = UPPER(TRIM(:nombre)) AND id != :idActual`).
  - La verificación de unicidad se evalúa exclusivamente al presionar `GUARDAR` (on-submit).
  - Si colisiona con otro modelo existente, el backend responde `HTTP 409 Conflict` con `MSG-SIT-ERR-137`, manteniendo el drawer abierto para corrección.
* **`RN-SIT-204` [Integridad Referencial con Celdas Operativas y Control en Botón Papelera]:**
  - La verificación de uso de la frecuencia se ejecuta en caliente al presionar el ícono de papelera (eliminar fila).
  - Si la frecuencia se encuentra asignada a celdas operativas activas en el inventario, el sistema bloquea su supresión emitiendo `MSG-SIT-ERR-142`.
  - Se autoriza su eliminación previa reasignación de dichas celdas a otra banda o modelo en el inventario celular; una vez desvinculadas, se habilita la eliminación.
* **`RN-SIT-205` [Atomicidad Transaccional de la Actualización, Cierre Automático y Refresco]:**
  - La actualización de cabecera y la reconciliación integral de frecuencias (inserción de nuevas, actualización de existentes y eliminación de suprimidas) se ejecuta bajo una única transacción de base de datos `@Transactional(rollbackFor = Exception.class)`.
  - Tras el éxito transaccional (`HTTP 200 OK`), el sistema despliega el Toast de éxito `MSG-SIT-SUC-015` (*"El modelo de antena ha sido actualizado correctamente."*), cierra el drawer automáticamente y refresca la grilla principal mostrando los datos modificados.
  - En caso de falla transaccional se ejecuta rollback total y se notifica `MSG-SIT-ERR-143`.
* **`RN-SIT-005` [Segregación de Datos y Multitenancy Compartido]:**
  - El catálogo de modelos de antenas constituye un recurso nacional compartido entre Telefónica e Integratel; su modificación queda regulada por RBAC.

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad y Permisos:** Requiere claim OAuth2/JWT `sites:antenna-models:edit` (Permission ID oficial: `Editar Modelo Antenas`). Validación mediante `@PreAuthorize("hasAuthority('sites:antenna-models:edit')")`.
* **Endpoints API (OpenAPI 3.0 Contract):**
  * `PUT /api/v1/antenas/modelos/{idModeloAntena}` (200 OK, 400 Bad Request, 403 Forbidden, 404 Not Found, 409 Conflict, 500 Internal Server Error).
    - Path Variable: `idModeloAntena` (Long, obligatorio, positivo).
    - Request Body: `ActualizarModeloAntenaRequestDto` con Jakarta Validation (`@NotBlank`, `@NotNull`, `@Valid`, `@NotEmpty` en frecuencias).
    - Response Body: `ModeloAntenaDetalleResponseDto` con datos de cabecera y lista de frecuencias reconciliadas.
  * `GET /api/v1/antenas/modelos/{idModeloAntena}/frecuencias/{idFrecuencia}/validacion-uso` (200 OK, 403 Forbidden, 404 Not Found).
    - Verifica si una sub-banda específica tiene celdas activas asociadas previo al borrado en cliente (`RN-SIT-204`).
* **Persistencia Atómica (Aurora PostgreSQL 16 Serverless v2):**
  - Actualización de cabecera en `cell_inventory.tbl_modelo_antenas`.
  - Reconciliación diferencial de frecuencias en `cell_inventory.tbl_modelo_antena_frecuencias`:
    - `UPDATE` de registros existentes cuyos IDs coincidan.
    - `INSERT` de nuevas filas agregadas dinámicamente (`id_frecuencia IS NULL`).
    - `DELETE` de frecuencias eliminadas (validando ausencia de celdas activas vinculadas).
* **Event-Driven Architecture (Apache Kafka MSK):**
  - Tópico: `telecom.sites.cellinventory.antenas.v1`.
  - Evento publicado: `ModeloAntenaModificadoEvent` (payload con ID del modelo, denominación actualizada, delta de frecuencias, usuario editor y timestamp UTC).
* **Manejo de Cierre Directo (Angular 17+):**
  - El botón `✕` o clic fuera del panel (backdrop) descarta el estado reactivo del formulario directamente sin confirmación preventiva.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-SIT-039 @smoke @update @happy_path
Scenario: Modificación exitosa de nombre, fabricante y agregado de nueva frecuencia técnica
  Given el usuario autenticado cuenta con el permiso oficial "Editar Modelo Antenas"
  And se encuentra en la pantalla de Modelos de Antenas
  When hace clic en el menú de acción "⋮" de la fila con modelo "Antena xyz"
  And selecciona la opción "Editar modelo antena"
  Then se despliega el panel lateral "EDITAR MODELO DE ANTENA" precargando los datos vigentes
  When el usuario modifica el campo Nombre por "Antena xyz abc"
  And cambia el Proveedor a "ANDREW"
  And hace clic en el botón "AGREGAR"
  And completa en la nueva fila: Inferior "10", Superior "11", Haz Vert "22", Haz Horiz "22", Gan Min "21", Gan Max "22"
  And presiona el botón "GUARDAR"
  Then el backend persiste atómicamente la cabecera y reconcilia las frecuencias
  And emite el evento Kafka "ModeloAntenaModificadoEvent"
  And el sistema despliega el Toast de éxito "El modelo de antena ha sido actualizado correctamente." (MSG-SIT-SUC-015)
  And el panel lateral se cierra automáticamente
  And la grilla principal refleja de inmediato "Antena xyz abc" con proveedor "ANDREW"

@HU-SIT-039 @validation @frontend_blocking @negative
Scenario: Bloqueo preventivo en frontend al vaciar campos obligatorios o ingresar datos no numéricos
  Given el usuario tiene abierto el panel "EDITAR MODELO DE ANTENA"
  When borra la totalidad del texto en el campo Nombre
  And en una fila de frecuencia ingresa caracteres no numéricos "¡"
  And presiona el botón "GUARDAR"
  Then el sistema detiene el submit sin invocar al backend
  And resalta el campo Nombre con el mensaje "El nombre es requerido" (MSG-SIT-ERR-130)
  And resalta el campo de frecuencia afectado con "Ingrese un valor numérico válido" (MSG-SIT-ERR-133)

@HU-SIT-039 @validation @rf_logic @negative
Scenario: Validación de consistencia lógica en cotas de frecuencia y ganancias
  Given el usuario se encuentra editando las frecuencias de un modelo
  When en una fila ingresa Frecuencia Inferior "1800" y Frecuencia Superior "1700"
  And presiona el botón "GUARDAR"
  Then el sistema bloquea el guardado y despliega "La frecuencia superior debe ser estrictamente mayor que la frecuencia inferior." (MSG-SIT-ERR-135)
  When corrige la frecuencia e ingresa Ganancia Mínima "25" y Ganancia Máxima "18"
  And presiona el botón "GUARDAR"
  Then el sistema bloquea el guardado y despliega "La ganancia máxima dBi debe ser mayor o igual a la ganancia mínima dBi." (MSG-SIT-ERR-136)

@HU-SIT-039 @validation @uniqueness @negative
Scenario: Intento de actualización con nombre colisionante con otro modelo distinto
  Given que existe en el catálogo un modelo con nombre "AAU5356" con ID 200
  And el usuario edita el modelo "Antena xyz" con ID 105
  When modifica el Nombre ingresando "aau5356"
  And presiona el botón "GUARDAR"
  Then el backend detecta la colisión por unicidad excluyendo el ID 105 y responde HTTP 409 Conflict
  And el sistema presenta el mensaje "Ya existe un modelo de antena registrado con el nombre especificado: aau5356." (MSG-SIT-ERR-137)
  And el panel permanece abierto conservando los cambios para corrección

@HU-SIT-039 @integrity @cells @negative
Scenario: Bloqueo de eliminación de frecuencia técnica en uso por celdas activas
  Given un modelo de antena con una frecuencia asignada a 5 celdas operativas en red
  When el usuario pulsa el ícono de papelera para eliminar dicha frecuencia
  Then el sistema consulta la validación de uso y detecta celdas operativas activas
  And bloquea la supresión de la fila emitiendo "No es posible eliminar la frecuencia porque se encuentra asignada a celdas operativas activas en el inventario." (MSG-SIT-ERR-142)
  And la fila de frecuencia permanece intacta en el formulario

@HU-SIT-039 @ui @cancellation
Scenario: Cierre directo del drawer sin confirmación preventiva
  Given el usuario se encuentra en el panel "EDITAR MODELO DE ANTENA" y ha modificado valores
  When hace clic en el botón de cierre "✕" o en el fondo bloqueante
  Then el panel se cierra inmediatamente sin mostrar diálogos de confirmación
  And los cambios no guardados se descartan sin alterar la base de datos

@HU-SIT-039 @security @rbac @negative
Scenario: Bloqueo de acción para usuario sin permiso de edición
  Given un usuario cuyo perfil no cuenta con el permiso "Editar Modelo Antenas"
  Then la opción "Editar modelo antena" no se visualiza en el menú contextual de la grilla
  When intenta invocar directamente el endpoint "PUT /api/v1/antenas/modelos/105"
  Then el backend deniega la petición con HTTP 403 Forbidden
  And presenta el mensaje "No cuenta con los permisos necesarios para editar modelos de antenas." (MSG-SIT-ERR-140)
```

---

## 5. Evidencias Visuales y Referencias

* **Referencia Visual 01:** `assets/vista_modelo_antenas_boton_acciones_desplegado.png` (Menú contextual de fila desplegado en la columna Acción con las opciones `Editar modelo antena` y `Ver Frecuencias`).
* **Referencia Visual 02:** `assets/vista_modelo_antenas_con_validaciones_campos.png` (Panel lateral drawer `EDITAR MODELO DE ANTENA` con bordes rojos y mensajes de error tras submit con campos vacíos o caracteres inválidos).
* **Referencia Visual 03:** `assets/vista_modelo_antenas_edicion.png` (Panel lateral drawer con formulario completo, datos validados: `Antena xyz abc`, `ANDREW`, `SECTORIAL X/Y/Z` y 3 frecuencias operativas listas para guardar).

