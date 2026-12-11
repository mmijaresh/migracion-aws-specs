---
id: "HU-FIJ-256"
title: "Formulario de Parámetros Técnicos Concatenación de Lugar y Gestión de Adjuntos"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-REGINDPI"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/registro_individual_planta_interna.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-255"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-036"
  - "RN-FIJ-038"
legacy_reference:
  route: "/regindPI"
  permission_db_id: 92
  view: "views/vf_plan_obra/v_registro_individual_pi.php"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-256`  
> **Flujo Origen:** `FL-FIJ-RT-REGINDPI`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-256` (✅ Entregado)
* **Título de la Historia:** Formulario de Parámetros Técnicos, Concatenación de Lugar y Gestión de Adjuntos en Obra PIN (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Registro Obra PIN (`/regindPI`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles técnicos oficiales autorizados con Permiso DB ID 92 o REF-604) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Completar los parámetros técnicos del formulario modal "AGREGAR PLAN OBRA", ingresando el campo obligatorio Lugar con concatenación reactiva automática al Nombre del Plan ([Central] + " - " + [Lugar]), seleccionando las fechas de inicio y ejecución prevista (con proyección de fecha calculada según el SLA normativo del subproyecto), vinculando opcionalmente el Itemplan de Planta Externa relacionado y adjuntando archivos técnicos preliminares de sustento, disponiendo a su vez del control para cerrar o cancelar el formulario sin guardar cambios, (✅ Entregado)
* **Valor / Beneficio (Para):** Garantizar la estandarización descriptiva del plan de obra, asegurar el cumplimiento de los tiempos normativos de ejecución y conformar el expediente documental preliminar antes de la formalización de la obra. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):** Mismos perfiles técnicos habilitados para el módulo de Registro Individual PIN de TDP (`TERRITORIO_INGENIERIA_PIN_GESTOR` [144], `TERRITORIO_INGENIERIA_GESTOR` [145], `DESPLIEGUE_REDES_GESTOR` [110], `DESPLIEGUE_REDES_JEFE` [119], `DESPLIEGUE_SOPORTE` [106], etc.).
* **Contratistas EECC:** Acceso denegado (SoD).

---

## 2. Contexto de Negocio y Reglas Aplicables

### 2.1 Resumen Operativo y Flujo de Negocio
1. Una vez seleccionados el Proyecto, Subproyecto y Central técnica en el modal (según `HU-FIJ-255`), el Gestor procede a capturar los datos específicos de la intervención física.
2. **Ingreso de Lugar y Concatenación de Nombre de Plan (`RN-FIJ-036`):**
   * El Gestor ingresa en el campo de texto libre `LUGAR` el ambiente, piso o identificador alfanumérico complementario dentro de la central (ej. `SALA DE TRANSMISION PISO 2`).
   * En tiempo real, el frontend actualiza reactivamente el campo `NOMBRE DEL PLAN` concatenando la descripción de la Central y el Lugar:
     $$	ext{Nombre del Plan} = 	ext{[Central]} + 	ext{" - "} + 	ext{[Lugar]}$$
3. **Programación Operativa de Fechas (`RN-FIJ-038`):**
   * El Gestor selecciona la `FECHA DE INICIO` mediante calendario interactivo.
   * El sistema calcula y sugiere automáticamente la `FECHA PREVISTA DE EJECUCIÓN` sumando a la fecha de inicio los días del SLA normativo configurados para el subproyecto (`MSG-FIJ-038B`), permitiendo al usuario ajustar la fecha según cronograma técnico.
4. **Campos Opcionales de Enlace y Sustento:**
   * `ITEMPLAN PLANTA EXTERNA`: Campo opcional para vincular un código de Itemplan PEX existente (ej. `26-0000000123`), facilitando trazabilidad integral de proyectos combinados.
   * `CARGA DE ARCHIVO`: Selector de archivo opcional para adjuntar especificaciones técnicas, diagramas unifilares o planos (formatos: `.pdf`, `.zip`, `.xlsx`, `.dwg`, máx. 50 MB).
5. **Control de Cancelación:**
   * Al hacer clic en el botón "Close" (`#btnCloseModal`), el modal se cierra de forma inmediata, se reinician los campos y no se realiza ninguna persistencia en base de datos.

### 2.2 Reglas de Negocio Vinculadas (SSOT)
* **`RN-GLO-001` (Control de Acceso RBAC):** Requiere sesión activa con Permiso DB ID `92` o `REF-604`.
* **`RN-GLO-002` (Auditoría Transaccional):** Toda subida de archivos adjuntos debe registrar hash, tamaño, nombre original y usuario en repositorio S3.
* **`RN-FIJ-001` (Tipología PIN):** Parámetros orientados a la intervención física de salas y cabeceras de Planta Interna.
* **`RN-FIJ-036` (Cascada Reactiva Determinística y Concatenación de Nombre de Plan):** El Nombre del Plan se genera de forma inmutable mediante la concatenación $	ext{[Central]} + 	ext{" - "} + 	ext{[Lugar]}$.
* **`RN-FIJ-038` (Control de Fechas por SLA):** Proyección reactiva de la fecha prevista basada en la matriz de SLA por subproyecto.
* **`MSG-FIJ-038B`:** Notificación informativa: `"Fecha prevista de ejecución proyectada según SLA normativo del subproyecto."`
* **`MSG-FIJ-9202`:** Alerta de validación: `"Debe ingresar la fecha prevista de ejecución."`
* **`MSG-FIJ-9204`:** Alerta de error: `"Hubo un problema con la carga del archivo al servidor, comuníquese con el administrador."`

---

## 3. Especificación de la Interfaz y Comportamiento (UI/UX)

### 3.1 Disposición Visual y Controles del Formulario (Wireframe Conceptual Markdown)

```text
+----------------------------------------------------------------------------------------------------------+
| [MODAL: AGREGAR PLAN OBRA] (#modalRegistrarPlanobra) (Continuación)                                      |
+----------------------------------------------------------------------------------------------------------+
| (Parámetros Territoriales resueltos en HU-FIJ-255: Proyecto, Subproyecto, Central, Zonal, EECC)          |
|                                                                                                          |
| DATOS TÉCNICOS Y PROGRAMACIÓN OPERATIVA:                                                                 |
| LUGAR (*):                 [ SALA DE TRANSMISIÓN PISO 2                        ] (#txtLugar)             |
| NOMBRE DEL PLAN:           [ 15 DE ENERO - SALA DE TRANSMISIÓN PISO 2 (Calc)   ] (#txtNombrePlan)        |
|                                                                                                          |
| FECHA DE INICIO (*):       [ 2026-11-10        | Cal ] (#dtpFechaInicio)                                 |
| FECHA PREVISTA EJEC. (*):  [ 2026-12-15        | Cal ] (#dtpFechaPrevEjec) (Proyectada por SLA)          |
|                            (i) Fecha prevista calculada según SLA normativo (35 días)                    |
|                                                                                                          |
| VINCULACIÓN Y ARCHIVO SUSTENTO (OPCIONAL):                                                               |
| ITEMPLAN PLANTA EXT.:      [ 26-0000000452                     ] (Opcional) (#txtItemplanPe)             |
| CARGA DE ARCHIVO:          [ [ Seleccionar archivo... ] Sustento_Sala.pdf  (v) ] (#fupArchivoSustento)   |
|                            (Formatos permitidos: PDF, ZIP, XLSX, DWG - Máx: 50MB)                        |
|                                                                                                          |
| CONTROLES DEL FORMULARIO:                                                                                |
| [ Close ] (#btnCloseModal)                                 [ Save Changes ] (Acción en HU-FIJ-257)       |
+----------------------------------------------------------------------------------------------------------+
```

### 3.2 Catálogo de Componentes y Elementos de Interfaz

| ID Componente UI | Nombre Técnico | Tipo de Control | Obligatoriedad | Regla de Interacción y Comportamiento |
| :--- | :--- | :--- | :--- | :--- |
| `txtLugar` | Campo Lugar | Entrada de texto libre (`txt`) | **Obligatorio** | Longitud máx. 100 caracteres. Al escribir, dispara evento reactivo para conformar `txtNombrePlan`. |
| `txtNombrePlan` | Campo Nombre del Plan | Entrada de texto (`txt`) | **Automático (ReadOnly)** | Muestra en tiempo real la cadena $	ext{[Central]} + 	ext{" - "} + 	ext{[Lugar]}$. Bloqueado para edición directa. |
| `dtpFechaInicio` | Selector Fecha de Inicio | Selector calendario (`dtp`) | **Obligatorio** | Fecha de inicio de obra. No permite fechas en el pasado mayores a 30 días según política. |
| `dtpFechaPrevEjec` | Selector Fecha Prevista | Selector calendario (`dtp`) | **Obligatorio** | Precalculada automáticamente sumando los días normativos del subproyecto a `dtpFechaInicio`. Editable. |
| `txtItemplanPe` | Campo Itemplan Planta Externa | Entrada de texto (`txt`) | *Opcional* | Código alfanumérico referencial de 10 caracteres correspondiente a una obra PEX existente. |
| `fupArchivoSustento` | Carga de Archivo Sustento | Selector de archivo (`fup`) | *Opcional* | Permite adjuntar archivos técnicos. Valida extensión (`.pdf`, `.zip`, `.xlsx`, `.dwg`) y tamaño (<= 50 MB). |
| `btnCloseModal` | Botón Cancelar / Close | Botón Secundario (`btn`) | Habilitado | Cierra la ventana modal, resetea el estado del formulario y aborta la transacción sin persistencia. |

---

## 4. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
Característica: Formulario de Parámetros Técnicos, Concatenación de Lugar y Gestión de Adjuntos

  Criterio 1: Concatenación reactiva automática del Nombre del Plan
    Dado que el Gestor seleccionó la Central "AR1E - 15 DE ENERO" en el modal "AGREGAR PLAN OBRA"
    Cuando escribe en el campo LUGAR (#txtLugar) el texto "SALA DE TRANSMISIÓN PISO 1"
    Entonces el sistema concatena inmediatamente en el campo NOMBRE DEL PLAN (#txtNombrePlan):
      "15 DE ENERO - SALA DE TRANSMISIÓN PISO 1"
    Y mantiene el campo NOMBRE DEL PLAN bloqueado en modo solo lectura.

  Criterio 2: Proyección de Fecha Prevista de Ejecución por SLA de Subproyecto
    Dado que el Gestor ha seleccionado un Subproyecto que tiene un SLA normativo de 35 días
    Cuando selecciona en FECHA DE INICIO (#dtpFechaInicio) la fecha "2026-11-10"
    Entonces el sistema calcula automáticamente la FECHA PREVISTA DE EJECUCIÓN (#dtpFechaPrevEjec) como "2026-12-15"
    Y despliega la nota informativa MSG-FIJ-038B indicando la proyección por SLA
    Y permite al Gestor ajustar manualmente la fecha prevista si cuenta con justificación técnica.

  Criterio 3: Vinculación opcional de Itemplan PEX y validación de archivo adjunto
    Dado que el Gestor desea adjuntar documentación técnica y vincular la obra con Planta Externa
    Cuando ingresa en ITEMPLAN PLANTA EXTERNA (#txtItemplanPe) el código "26-0000000452"
    Y adjunta en CARGA DE ARCHIVO (#fupArchivoSustento) un archivo válido "Memoria_Tecnica.pdf" de 12 MB
    Entonces el sistema acepta el archivo, muestra el nombre y peso del documento adjunto
    Y habilita el botón de confirmación para procesar el expediente.

  Criterio 4: Cierre del modal y cancelación sin guardar cambios
    Dado que el Gestor ha ingresado datos parciales en el modal "AGREGAR PLAN OBRA"
    Cuando hace clic en el botón "Close" (#btnCloseModal)
    Entonces el modal se cierra inmediatamente
    Y limpia todos los valores ingresados en el formulario
    Y no realiza ninguna alteración ni inserción en base de datos.
```

---

## 5. Consideraciones Técnicas y de Modernización (Docs-as-Code)

### 5.1 Contrato de API Tentativo (REST OpenAPI)

```yaml
openapi: 3.0.3
info:
  title: API de Parámetros y Validación de Adjuntos PIN
  version: 1.0.0
paths:
  /api/v1/fija/subproyectos/{idSubproyecto}/sla-normativo:
    get:
      summary: Consulta del plazo normativo en días calendario para un subproyecto
      parameters:
        - name: idSubproyecto
          in: path
          required: true
          schema: { type: integer }
      responses:
        "200":
          content:
            application/json:
              schema:
                type: object
                properties:
                  idSubproyecto: { type: integer }
                  diasSla: { type: integer, example: 35 }
  /api/v1/fija/archivos/validar-sustento:
    post:
      summary: Validación y staging temporal de archivos de sustento técnico
      requestBody:
        content:
          multipart/form-data:
            schema:
              type: object
              properties:
                file:
                  type: string
                  format: binary
      responses:
        "200":
          description: Archivo validado y almacenado temporalmente
          content:
            application/json:
              schema:
                type: object
                properties:
                  tempFileId: { type: string, example: "tmp-uuid-984723" }
                  originalName: { type: string, example: "Memoria_Tecnica.pdf" }
                  fileSize: { type: integer, example: 12582912 }
```

### 5.2 Modelo de Datos / Entidades Involucradas (Referencial)
* **`planobra` (Campos Técnicos):** `lugar`, `nombre_plan`, `fecha_inicio`, `fecha_prevista_ejec`, `itemplan_pe`, `ruta_archivo_sustento`.
* **`subproyecto_sla`:** `id_subproyecto`, `dias_sla`, `vigente`.

### 5.3 Eventos de Integración y Mensajería (Kafka / EDA)
* N/A para esta fase preliminar; la persistencia definitiva se ejecuta en `HU-FIJ-257`.

### 5.4 Auditoría, Logs y Trazabilidad (SSOT)
* Los archivos adjuntos subidos se almacenan con nombre anonimizado con prefijo temporal en S3 (`/tmp/pin/sustentos/`).\n