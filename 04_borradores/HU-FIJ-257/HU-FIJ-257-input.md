---
id: "HU-FIJ-257"
title: "Validación Bloqueante de Cupo por Subproyecto Emisión de Itemplan PIN y Confirmación Modal"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-REGINDPI"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/registro_individual_planta_interna.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-255"
  - "HU-FIJ-256"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-038"
  - "RN-FIJ-039"
legacy_reference:
  route: "/regindPI"
  permission_db_id: 92
  endpoint: "controllers/cf_plan_obra/C_planobra_pi.php::addPlanobraPI"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-257`  
> **Flujo Origen:** `FL-FIJ-RT-REGINDPI`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-257` (✅ Entregado)
* **Título de la Historia:** Validación Bloqueante de Cupo por Subproyecto, Emisión de Itemplan PIN y Confirmación Modal (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Registro Obra PIN (`/regindPI` y `/regindPI?zona=true`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles técnicos oficiales autorizados con Permiso DB ID 92 o REF-604) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Presionar el botón "Save Changes" (`#btnSavePlanobra`) para procesar el alta de la obra de Planta Interna, validando de forma preventiva y bloqueante que el subproyecto seleccionado disponga de saldo de cupos disponibles (bloqueando la operación con alerta modal si el cupo fue superado), generando transaccionalmente el nuevo código unívoco de Itemplan PIN (`26-XXXXXXXXXX`), persistiendo la obra en estado inicial "Pre-Diseño" (ID 1), registrando la trazabilidad en la bitácora `log_planobra` y desplegando el modal interactivo de éxito y la notificación en la cabecera superior de la plataforma, (✅ Entregado)
* **Valor / Beneficio (Para):** Prevenir la creación de obras fuera de presupuesto o por encima de la capacidad anual asignada al subproyecto, asegurar la integridad referencial y formalizar el nacimiento del Itemplan para que la contrata asignada inicie la etapa de cotización. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):** Perfiles autorizados con Permiso DB ID 92 (`fija:pin:gestor`, `fija:redes:gestor`, `fija:jefe:aprobador`, etc.) o REF-604 (`fija:pin:nacional`).
* **Segregación de Funciones (SoD):** Contratistas EECC estrictamente excluidos de la creación de obras.

---

## 2. Contexto de Negocio y Reglas Aplicables

### 2.1 Resumen Operativo y Flujo de Negocio
1. Tras completar los campos territoriales (`HU-FIJ-255`) y técnicos (`HU-FIJ-256`), el Gestor hace clic en el botón **"Save Changes"** (`#btnSavePlanobra`).
2. **Validación de Completitud de Formulario:** El sistema verifica que todos los campos mandatorios estén diligenciados: Proyecto, Subproyecto, Central, Zonal, EECC, Lugar, Fecha Inicio y Fecha Prevista. Si falta alguno, emite notificación reactiva y enfoca el campo omitido (`MSG-FIJ-9202`, `MSG-FIJ-9203`).
3. **Validación Preventiva Bloqueante de Cupo por Subproyecto (`RN-FIJ-038`):**
   * El backend evalúa la cantidad de Itemplans activos ya creados para el subproyecto en la fase/año vigente frente al límite máximo o cupo autorizado (`cantFactor`):
     $$	ext{Itemplans Activos Creados} \ge 	ext{Cupo Máximo Configurado}$$
   * **Caso Cupo Superado:** El sistema bloquea de inmediato la transacción, no genera código ni persiste en base de datos, y despliega una **alerta modal bloqueante**:
     ```text
     "El subproyecto superó el límite de creación de itemplan para el subproyecto." (MSG-FIJ-038A)
     ```
     El formulario permanece abierto permitiendo al Gestor seleccionar un subproyecto alternativo con cupo disponible.
4. **Persistencia Transaccional y Emisión de Itemplan PIN (`RN-FIJ-039`):**
   * Si el cupo está disponible, el backend ejecuta en una transacción ACID:
     1. Descuenta / reserva el cupo en el subproyecto.
     2. Invoca el generador de secuencia unívoco para emitir el código oficial de Itemplan PIN (ej. `26-0000000189`).
     3. Inserta el registro en `planobra`:
        - `idEstadoPlan = 1` (Estado inicial canónico: **`PRE-DISEÑO`** / `Pre-Diseño`).
        - `idTipoPlanta = 2` (Identificador estricto de **Planta Interna**).
        - `nombrePlan`: Cadena concatenada $	ext{[Central]} + 	ext{" - "} + 	ext{[Lugar]}$.
        - `idCentral`, `idZonal`, `idEmpresaColab`, `fechaInicio`, `fechaPrevEjec`, `itemplan_pe`.
     4. En caso de adjunto de sustento, mueve el archivo del staging al bucket permanente en S3 y vincula la URL.
     5. Inserta registro de auditoría en `log_planobra` con timestamp, usuario, IP, y estampa de excepción si fue registrado por la ruta sin restricción de zona.
5. **Confirmación y Despliegue de Resultados:**
   * Despliega la ventana modal interactiva de éxito:
     ```text
     "Operación exitosa: Se registró el nuevo plan de obra con el código [CÓDIGO_ITEMPLAN] correctamente." (MSG-FIJ-9200)
     ```
   * Muestra el código generado en la barra de notificación superior (toast/banner) de la aplicación.
   * Al cerrar el modal de éxito, la obra queda habilitada en el sistema para que la EECC proceda a cotizar en la [Bandeja de Cotización PIN](bandeja_cotizacion_pin.md) (Hito 9.2).

### 2.2 Reglas de Negocio Vinculadas (SSOT)
* **`RN-GLO-001` (Control de Acceso RBAC):** Exige sesión activa y token JWT con scopes autorizados.
* **`RN-GLO-002` (Auditoría Transaccional):** Inserción obligatoria en `log_planobra` con usuario, fecha y trazabilidad de zona.
* **`RN-FIJ-001` (Tipología PIN):** Inserción mandatoria con `idTipoPlanta = 2`.
* **`RN-FIJ-038` (Control Preventivo de Cupo por Subproyecto):** Control de capacidad bloqueante (`MSG-FIJ-038A`).
* **`RN-FIJ-039` (Generación de Código Itemplan PIN):** Emisión correlativa y asignación de estado inicial `Pre-Diseño` [ID: 1] con confirmación modal (`MSG-FIJ-9200`).
* **`MSG-FIJ-038A`:** Alerta modal bloqueante: `"El subproyecto superó el límite de creación de itemplan para el subproyecto."`
* **`MSG-FIJ-9200`:** Confirmación modal de éxito: `"Operación exitosa: Se registró el nuevo plan de obra con el código [CÓDIGO_ITEMPLAN] correctamente."`

---

## 3. Especificación de la Interfaz y Comportamiento (UI/UX)

### 3.1 Disposición Visual y Controles del Formulario (Wireframe Conceptual Markdown)

```text
+----------------------------------------------------------------------------------------------------------+
| [MODAL: AGREGAR PLAN OBRA] (#modalRegistrarPlanobra)                                                     |
| +------------------------------------------------------------------------------------------------------+ |
| | (Campos de selección y datos técnicos debidamente completados...)                                    | |
| |                                                                                                      | |
| | [ Close ]                                            [ Save Changes ] (#btnSavePlanobra)            | |
| +------------------------------------------------------------------------------------------------------+ |
+----------------------------------------------------------------------------------------------------------+
|                                                                                                          |
| ESCENARIO A: ALERTA BLOQUEANTE POR CUPO AGOTADO (RN-FIJ-038)                                            |
| +------------------------------------------------------------------------------------------------------+ |
| | [MODAL DE ALERTA: CUPO EXCEDIDO] (#modalAlertaCupo)                                                  | |
| |                                                                                                      | |
| |   [ ! ] ALERTA DE CAPACIDAD DE SUBPROYECTO:                                                          | |
| |   El subproyecto superó el límite de creación de itemplan para el subproyecto.                       | |
| |                                                                                                      | |
| |                                                                                     [ Entendido ]    | |
| +------------------------------------------------------------------------------------------------------+ |
|                                                                                                          |
| ESCENARIO B: CONFIRMACIÓN EXITOSA DE ALTA DE OBRA PIN (RN-FIJ-039)                                       |
| +------------------------------------------------------------------------------------------------------+ |
| | [MODAL DE ÉXITO: REGISTRO COMPLETADO] (#modalExitoRegistro)                                          | |
| |                                                                                                      | |
| |   [ V ] OPERACIÓN EXITOSA:                                                                           | |
| |   Se registró el nuevo plan de obra con el código 26-0000000189 correctamente.                       | |
| |                                                                                                      | |
| |                                                                                       [ Aceptar ]    | |
| +------------------------------------------------------------------------------------------------------+ |
|                                                                                                          |
| NOTIFICACIÓN SUPERIOR (TOAST / BANNER):                                                                  |
| [ * ] Plan de Obra PIN 26-0000000189 registrado exitosamente. Estado: Pre-Diseño.                       |
+----------------------------------------------------------------------------------------------------------+
```

### 3.2 Catálogo de Componentes y Elementos de Interfaz

| ID Componente UI | Nombre Técnico | Tipo de Control | Estado Inicial | Regla de Interacción y Comportamiento |
| :--- | :--- | :--- | :--- | :--- |
| `btnSavePlanobra` | Botón Guardar Cambios | Botón Primario (`btn`) | Habilitado | Detona validación de campos, chequeo de cupo (`RN-FIJ-038`) y persistencia transaccional. |
| `modalAlertaCupo` | Modal Alerta Cupo Excedido | Ventana Modal Alerta (`mdl`) | Oculto | Desplegado si el cupo del subproyecto está agotado. Muestra `MSG-FIJ-038A` y bloquea guardado. |
| `modalExitoRegistro` | Modal Confirmación Éxito | Ventana Modal Éxito (`mdl`) | Oculto | Desplegado tras la creación del Itemplan. Muestra `MSG-FIJ-9200` con el código generado. |
| `btnAceptarExito` | Botón Aceptar Éxito | Botón Primario (`btn`) | Habilitado | Cierra el modal de éxito, cierra el formulario y refresca la grilla principal de la consola. |
| `toastHeaderNotif` | Toast Notificación Superior | Banner / Toast (`tst`) | Oculto | Muestra el código de Itemplan creado en la parte superior derecha de la plataforma. |

---

## 4. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
Característica: Validación Bloqueante de Cupo por Subproyecto, Emisión de Itemplan PIN y Confirmación Modal

  Criterio 1: Bloqueo transaccional por cupo máximo de subproyecto agotado (RN-FIJ-038)
    Dado que el Gestor ha completado todos los campos del modal "AGREGAR PLAN OBRA"
    Y seleccionó un Subproyecto configurado para un límite de 10 obras que ya cuenta con 10 Itemplans registrados
    Cuando pulsa el botón "Save Changes" (#btnSavePlanobra)
    Entonces el sistema interrumpe inmediatamente la transacción
    Y despliega el modal de alerta bloqueante (#modalAlertaCupo) con el mensaje literal:
      "El subproyecto superó el límite de creación de itemplan para el subproyecto."
    Y no genera ningún código de Itemplan ni inserta registros en la tabla "planobra"
    Y mantiene el modal abierto para que el Gestor pueda seleccionar otro subproyecto.

  Criterio 2: Alta exitosa de Itemplan PIN con cupo disponible (RN-FIJ-039)
    Dado que el Gestor ha seleccionado un Subproyecto con cupo disponible
    Y completó todos los campos obligatorios del formulario
    Cuando pulsa el botón "Save Changes" (#btnSavePlanobra)
    Entonces el backend genera un código unívoco de Itemplan PIN con formato "26-XXXXXXXXXX"
    Y persiste el registro en la tabla "planobra" con:
      | idEstadoPlan | idTipoPlanta | nombrePlan |
      | 1 (Pre-Diseño) | 2 (Planta Interna) | [Central] - [Lugar] |
    Y registra la estampa de auditoría en la tabla "log_planobra"
    Y despliega el modal interactivo de éxito (#modalExitoRegistro) con el mensaje:
      "Operación exitosa: Se registró el nuevo plan de obra con el código [CÓDIGO_ITEMPLAN] correctamente."
    Y muestra el código generado en la notificación superior de la plataforma.

  Criterio 3: Auditoría y trazabilidad en Modalidad Sin Restricción de Zona
    Dado que la obra fue registrada bajo la modalidad especial "/regindPI?zona=true" (Permiso REF-604)
    Y el Gestor seleccionó una EECC distinta a la contrata asignada naturalmente a la central
    Cuando se confirma exitosamente la creación de la obra
    Entonces el sistema registra en la tabla "log_planobra" el flag de excepción de zonificación
    Y vincula el ID del usuario autorizador y la justificación técnica de la asignación.
```

---

## 5. Consideraciones Técnicas y de Modernización (Docs-as-Code)

### 5.1 Contrato de API Tentativo (REST OpenAPI)

```yaml
openapi: 3.0.3
info:
  title: API Transaccional de Alta de Itemplan Planta Interna
  version: 1.0.0
paths:
  /api/v1/fija/planta-interna/itemplan:
    post:
      summary: Registro y formalización de nuevo Itemplan PIN
      security:
        - BearerAuth: ["fija:pin:gestor", "fija:pin:nacional"]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required:
                - idProyecto
                - idSubproyecto
                - idCentral
                - idZonal
                - idEmpresaColab
                - lugar
                - fechaInicio
                - fechaPrevEjec
              properties:
                idProyecto: { type: integer, example: 52 }
                idSubproyecto: { type: integer, example: 310 }
                idCentral: { type: integer, example: 120 }
                idZonal: { type: integer, example: 8 }
                idEmpresaColab: { type: integer, example: 3 }
                lugar: { type: string, example: "SALA DE TRANSMISIÓN PISO 1" }
                fechaInicio: { type: string, format: date, example: "2026-11-10" }
                fechaPrevEjec: { type: string, format: date, example: "2026-12-15" }
                itemplanPe: { type: string, example: "26-0000000452" }
                archivoSustentoTempId: { type: string, example: "tmp-uuid-984723" }
                esModalidadSinZona: { type: boolean, example: false }
      responses:
        "201":
          description: Itemplan PIN registrado exitosamente
          content:
            application/json:
              schema:
                type: object
                properties:
                  itemplan: { type: string, example: "26-0000000189" }
                  idEstadoPlan: { type: integer, example: 1 }
                  estadoPlanDesc: { type: string, example: "Pre-Diseño" }
                  nombrePlan: { type: string, example: "15 DE ENERO - SALA DE TRANSMISIÓN PISO 1" }
                  mensaje: { type: string, example: "Operación exitosa: Se registró el nuevo plan de obra con el código 26-0000000189 correctamente." }
        "400":
          description: Cupo agotado de subproyecto o datos inválidos
          content:
            application/json:
              schema:
                type: object
                properties:
                  codigoError: { type: string, example: "MSG-FIJ-038A" }
                  mensaje: { type: string, example: "El subproyecto superó el límite de creación de itemplan para el subproyecto." }
```

### 5.2 Modelo de Datos / Entidades Involucradas (Referencial)
* **`planobra`:**
  * `itemplan` (PK, varchar 10).
  * `id_proyecto`, `id_subproyecto`, `id_central`, `id_zonal`, `id_empresa_colab`.
  * `lugar`, `nombre_plan`.
  * `fecha_inicio`, `fecha_prev_ejec`, `fecha_registro`.
  * `id_estado_plan` (`1` = Pre-Diseño).
  * `id_tipo_planta` (`2` = Planta Interna).
  * `itemplan_pe`, `ruta_archivo`.
* **`log_planobra`:**
  * `id_log`, `itemplan`, `id_usuario`, `fecha_registro`, `accion`, `detalle`, `es_excepcion_zona`.

### 5.3 Eventos de Integración y Mensajería (Kafka / EDA)
* **Topic:** `fija.planta-interna.itemplan.creado.v1`
* **Payload:**
  ```json
  {
    "eventoId": "evt-pin-0019283",
    "timestamp": "2026-11-05T20:15:00Z",
    "itemplan": "26-0000000189",
    "idTipoPlanta": 2,
    "idSubproyecto": 310,
    "idCentral": 120,
    "idEmpresaColab": 3,
    "idEstadoPlan": 1,
    "nombrePlan": "15 DE ENERO - SALA DE TRANSMISIÓN PISO 1"
  }
  ```

### 5.4 Auditoría, Logs y Trazabilidad (SSOT)
* Todo registro de obra genera traza transaccional indeleble en `log_planobra` para cumplimiento de auditoría SOX y control de proyectos corporativos.\n