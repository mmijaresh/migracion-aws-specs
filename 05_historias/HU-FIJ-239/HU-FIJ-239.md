---
id: HU-FIJ-239
title: "Validación de Cronograma, Alta Transaccional y Confirmación de Itemplan Hijo"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-FIJ-237
  - HU-FIJ-238
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-018
  - RN-FIJ-OP-03
  - RN-FIJ-OP-04
status: Validado_Funcional
priority: High
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / MatDialog / Signals)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
last_updated: 2026-10-20
---

# HU-FIJ-239 — Validación de Cronograma, Alta Transaccional y Confirmación de Itemplan Hijo

## 1. Historia de Usuario

### 1.1 Declaración Canónica
* **Como:** Gestor de Integratel (TDP) autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE` o `TI_SOPORTE`).
* **Quiero:** Capturar los datos operativos del formulario (Empresa Eléctrica, Nombre estructurado del Plan y Fecha de Inicio), verificando reactivamente que la fecha programada no sea retroactiva frente al sistema (`RN-FIJ-OP-03`), para procesar el guardado definitivo que autogenera el código unívoco de 10 dígitos con prefijo de fase activa (`[FASE]-[10 DÍGITOS]`) en estado PRE-REGISTRO y lo envía automáticamente a DISEÑO (`RN-FIJ-OP-04`), desplegando una ventana modal con check verde de confirmación y conteo de registros correctos.
* **Para:** Concluir formalmente el alta del tramo físico de obra pública garantizando la coherencia de cronogramas, la asignación de identificadores canónicos no colisionables y la inicialización correcta del ciclo constructivo en estado DISEÑO para su inmediata cotización y formulación de ingeniería técnica de detalle.

### 1.2 Alcance y Desacoplamiento (Modelo Jerárquico HL-133)
* **Macro-Proceso / Flujo Origen:** `FL-FIJ-RT-GETREGITEMOP` ([registro_itemplan_op_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/registro_itemplan_op_madre.md)), Capacidad 3: Validación de Cronograma, Alta Transaccional y Confirmación.
* **Dentro del Alcance:**
  * Captura y validación reactiva de `cboEmpresaElectrica`, `txtNombrePlan` (`[Cod Madre] - [Distrito] - [Texto libre]`) y `dtpFechaInicio`.
  * Cálculo dinámico de la `txtFechaPrevistaEjecucion` mediante suma automática del SLA técnico de subproyecto sobre la fecha de inicio.
  * Fijación de `txtFase` con el año operativo en curso (ej: `2026` para prefijo `26-`).
  * Validación bloqueante de fecha no retroactiva (`RN-FIJ-OP-03`): si `fechaInicio < fechaActual`, interrumpe con `MSG-FIJ-701` (*"Verificar la fecha ingresada"*).
  * Autogeneración de código canónico no colisionable con patrón `^[0-9]{2}-[0-9]{10}$` (ej: `26-1549101018`).
  * Persistencia en dos etapas transaccionales inmediatas: generación en estado `PRE-REGISTRO` y pase automático al estado `DISEÑO` (`RN-FIJ-OP-04`).
  * Ventana modal de confirmación con check verde (`mdlConfirmacionExito`): despliega `"Se ha creado con éxito el ITEMPLAN [CÓDIGO]"` y `"Registros correctos: 1"` (`MSG-FIJ-703`).
* **Fuera del Alcance:**
  * Filiación del subproyecto y filtrado de obras madre elegibles (cubierto en `HU-FIJ-237`).
  * Georreferenciación cartográfica en mapa Google Maps y resolución espacial de contrata (cubierto en `HU-FIJ-238`).
  * Gestión de bandejas de cotización técnica, emisión de órdenes de compra (OC) y liquidación de obra.

---

## 2. Reglas de Negocio Oficiales

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo | Mensaje Asociado |
|---|---|---|:---:|:---:|
| `RN-GLO-001` | Autenticación y Autorización Centralizada | Toda invocación al endpoint de alta exige token JWT con scope `fija:registro_itemplan_op:write`. | Seguridad | `MSG-FIJ-691` / `MSG-FIJ-692` |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | El alta persiste inmutablemente usuario creador, fecha de alta, coordenadas, EECC y vínculo a la madre. | Auditoría | — |
| `RN-FIJ-001` | Control de Acceso por Módulo y SoD | Prohibición absoluta a perfiles de contrata (`TERRITORIO_INGENIERIA_CONTRATAS`) para dar de alta obras. | SoD | `MSG-FIJ-692` |
| `RN-FIJ-002` | Trazabilidad y Auditoría de Estados | Toda transición de estado (`PRE-REGISTRO` $\rightarrow$ `DISEÑO`) se registra en la bitácora histórica. | Integridad de Datos | — |
| `RN-FIJ-018` | Desacoplamiento Madre vs. Hijo | El Itemplan Hijo nace para ejecutar la obra física en campo (MO y MAT), vinculado a la madre de financiamiento macro. | Modelo de Negocio | — |
| `RN-FIJ-OP-03` | Cronograma No Retroactivo | La `FECHA DE INICIO` debe ser estrictamente $\ge$ fecha actual del sistema. Si es anterior, bloquea emitiendo `MSG-FIJ-701`. | Validación Bloqueante | `MSG-FIJ-701` |
| `RN-FIJ-OP-04` | Estructura Canónica, Estado Inicial y Pase a DISEÑO | Código con estructura `[FASE]-[10 DÍGITOS]`. Se genera en `PRE-REGISTRO` y se envía automáticamente a `DISEÑO`, desplegando modal con check verde. | Ciclo de Vida / UI | `MSG-FIJ-703` |

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad y Permisos:**
  * Requiere scope OAuth2 `fija:registro_itemplan_op:write` evaluado mediante `@PreAuthorize`.
* **Endpoints API (OpenAPI Contract):**
  * `POST /api/v1/obras-publicas/itemplan-hijo`
    * Headers: `Authorization: Bearer <JWT>`, `Content-Type: application/json`
    * Retorna: `201 Created` con payload `{ itemplan: "[CODIGO]", status: "OK", count: 1 }`
    * Respuestas de error: `400 Bad Request` (`MSG-FIJ-701`), `422 Unprocessable Entity` (`MSG-FIJ-702`), `403 Forbidden` (`MSG-FIJ-692`).
* **Modelo Relacional (DDL SQL Aurora Serverless v2):**
  * Inserción en `fija_obras_publicas.planobra` (`estado = 'PRE-REGISTRO'`).
  * Actualización transaccional inmediata `UPDATE fija_obras_publicas.planobra SET estado = 'DISEÑO'`.
  * Inserción en `fija_auditoria.trazabilidad_obra`.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-FIJ-239 @smoke @happy_path
Escenario: Alta exitosa de Itemplan Hijo generado en PRE-REGISTRO y enviado a DISEÑO
  Dado que el Gestor de Integratel ha seleccionado un ItemPlan Madre válido y completado la georreferenciación
  Y selecciona la empresa eléctrica "ENEL"
  Y define una fecha de inicio igual o posterior a la fecha actual del sistema
  Cuando hace clic en el botón azul "btnGuardarDatos"
  Entonces el sistema valida que la fecha de inicio no sea retroactiva
  Y autogenera el código unívoco de obra con prefijo de fase activa "26-XXXXXXXXXX" en estado "PRE-REGISTRO"
  Y actualiza automáticamente el nuevo Itemplan Hijo al estado "DISEÑO"
  Y despliega la ventana modal "mdlConfirmacionExito" con check verde
  Y muestra el título "Se ha creado con éxito el ITEMPLAN 26-XXXXXXXXXX" y el subtítulo "Registros correctos: 1"

@HU-FIJ-239 @negative @business_rule
Escenario: Bloqueo de alta por ingreso de fecha de inicio retroactiva
  Dado que el Gestor intenta registrar la obra con una fecha de inicio anterior a la fecha actual
  Cuando presiona el botón "btnGuardarDatos"
  Entonces el sistema detiene inmediatamente el proceso antes de la persistencia
  Y despliega la alerta modal "MSG-FIJ-701": "Verificar la fecha ingresada"
  Y no inserta ningún registro en la base de datos

@HU-FIJ-239 @negative @validation
Escenario: Bloqueo por omisión de campos requeridos
  Dado que el Gestor deja sin seleccionar la empresa eléctrica o no ingresa el nombre de la obra
  Cuando intenta presionar "btnGuardarDatos"
  Entonces el sistema resalta los controles vacíos
  Y muestra la alerta "MSG-FIJ-704": "Debe completar todos los campos obligatorios del formulario"
```

---

## 5. Trazabilidad de Arquitectura y Lineamientos CoE

* **Gobierno API:** Transacción idempotente con cabecera de control `Idempotency-Key` opcional para prevenir creaciones duplicadas por reintentos de red.
* **CoE Seguridad & DevSecOps:** Validación de políticas de SoD en el Gateway y anotación `@PreAuthorize` en la capa de controlador Spring Boot. Sanitize estricto del campo `txtNombrePlan` contra ataques XSS y SQLi.
* **CoE Observabilidad:** Evento de telemetría emitido a CloudWatch Metrics: `metric("obras_publicas.itemplan_hijo.creados", count=1)` con tags de `subproyecto`, `zonal` y `fase`.
