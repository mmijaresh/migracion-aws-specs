---
id: HU-MAS-050
title: "Registro Interactivo Unitario de Bolsa PEP CAPEX con Asignación Múltiple"
epic: "Más Despliegue / Módulo Administrativo (Presupuesto)"
domain: mas_despliegue
bounded_context: presupuesto
parent_flow: "FLUJO-MAS-ADM-PRE-BOLSA-PEP"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-049"
successor_stories:
  - "HU-MAS-010"
  - "HU-MAS-021"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-013"
  - "RN-MAS-016"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getBoPep"
  permission_db_id: 320
  endpoint: "/savePepBol"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / Modal Dialogs / Multi-Select)"
  backend: "Genesis / Spring Boot 3 (Java 21+) / Aurora PostgreSQL Transaccional"
status: Generated
priority: High
estimate_story_points: 8.00
last_updated: "2026-11-11"
---

# HU-MAS-050 -- Registro Interactivo Unitario de Bolsa PEP CAPEX con Asignación Múltiple

> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Presupuesto y Finanzas CAPEX  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `presupuesto`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-PRE-BOLSA-PEP`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bolsa_pep.md)  
> **Ruta Legacy:** `/getBoPep` (Permiso DB: `320`) $\longrightarrow$ `/savePepBol`

---

## 1. Resumen Ejecutivo y Alcance

### 1.1 Propósito y Valor de Negocio
La historia de usuario implementa el componente interactivo de captura y persistencia transaccional para el alta de nuevas **Bolsas Presupuestales PEP** para proyectos de inversión de capital (**CAPEX**) en Más Despliegue. Provee un diálogo modal enriquecido con capacidades de selección múltiple simultánea para asignar un elemento PEP 1 de SAP PS a $N$ Subproyectos, $M$ Fases y $K$ Estaciones técnicas en una única transacción:
1. Permite capturar el código WBS oficial de SAP (`pep1`), fecha límite de programación y tipo de área presupuestaria (`MAT`, `MO` o `MAT Y MO`).
2. Genera de forma automatizada el producto cartesiano de combinatorias ($N \times M \times K$) bajo una transacción atómica ACID en Aurora PostgreSQL.
3. Valida en caliente la ausencia de duplicidad respecto a combinatorias activas previas en `bolsa_pep` conforme a la regla de clave única de negocio, abortando la operación con la alerta `MSG-MAS-PEP-009` ante colisiones.
4. Asegura que la fecha de programación sea estrictamente futura ($\text{días operativos} > 0$) conforme a `RN-MAS-016`, garantizando que la bolsa nazca operativa (`estado = 1`) y disponible de inmediato para respaldar la emisión de órdenes de compra.

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Analista GETEC / Supervisor Financiero CAPEX (`ROLE_ANALISTA_GETEC`, `ROLE_ADMIN_FINANCIERO_QUIEBRES`).
* **Quiero:** Registrar una nueva Bolsa Presupuestal PEP de manera interactiva a través de un diálogo modal, ingresando el código PEP 1 oficial de SAP, la fecha límite de vigencia y el tipo de área, asociando simultáneamente múltiples Subproyectos, Fases y Estaciones técnicas.
* **Para:** Formalizar de forma ágil y masiva los elementos WBS de inversión de SAP, asegurando la disponibilidad presupuestal inmediata para respaldar la cotización y contratación de obras CAPEX sin redundancia operativa.

---

## 2. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-050 @smoke @happy_path
Escenario: Registro unitario exitoso de bolsa PEP con asignación múltiple
  Dado que el analista de GETEC con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:bolsa_pep:write" abre el modal de registro de bolsa
  Cuando ingresa el código PEP 1 "P-2026-01-9988"
  Y selecciona el proyecto "DESPLIEGUE FIBRA 2026"
  Y marca los subproyectos "FTTH_LIMA" y "FTTH_CALLAO"
  Y marca la fase "2026"
  Y marca las estaciones "FO" y "COAXIAL"
  Y selecciona una fecha de programación "2026-12-31" posterior a la fecha actual
  Y selecciona el tipo de área "MO"
  Y pulsa el botón "Guardar"
  Entonces el backend inserta 4 registros en "bolsa_pep" correspondientes a la combinatoria de subproyectos y estaciones
  Y asigna "estado = 1", usuario de sesión y fecha de registro
  Y cierra el modal mostrando el toast oficial "MSG-MAS-SUC-050"
  Y refresca la grilla de bolsas PEP

@HU-MAS-050 @negative @duplicity
Escenario: Rechazo de registro por combinación de bolsa PEP duplicada
  Dado que ya existe en la base de datos una bolsa activa para el PEP 1 "P-2026-01-9988", subproyecto "FTTH_LIMA", fase "2026" y estación "FO"
  Cuando el analista intenta registrar nuevamente la misma combinación
  Entonces el sistema detiene la inserción transaccional
  Y muestra la alerta oficial de duplicidad "MSG-MAS-PEP-009"
  Y mantiene el modal abierto para corrección de datos

@HU-MAS-050 @negative @validation
Escenario: Bloqueo de registro por campos obligatorios incompletos
  Dado que el usuario abre el modal de registro de bolsa
  Cuando intenta presionar el botón "Guardar" dejando el campo "txtCodigoPep1" vacío o sin seleccionar estaciones
  Entonces el sistema bloquea el envío transaccional
  Y resalta en color de advertencia los controles incompletos mostrando "MSG-MAS-ERR-002"

@HU-MAS-050 @alternative @cancel
Escenario: Cancelación del registro de bolsa PEP
  Dado que el usuario abrió el modal e ingresó datos preliminares
  Cuando presiona el botón "Cancelar" o pulsa la tecla Escape
  Entonces el diálogo modal se cierra inmediatamente
  Y no se realiza ninguna inserción en la tabla "bolsa_pep"
```

---

## 3. Reglas de Negocio y Validaciones (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La Bolsa PEP es una estructura exclusiva para financiamiento de capital (**CAPEX**) vinculada a elementos WBS de SAP PS. | Clasificación Presupuestal |
| `RN-MAS-013` | Gobernanza de Bolsas Presupuestales PEP | Cada registro en `bolsa_pep` autoriza la imputación presupuestaria para un subproyecto, fase y estación específicos. Al confirmarse, nace con `estado = 1` (ACTIVO). | Integridad Presupuestal |
| `RN-MAS-016` | Control de Días Operativos y Vencimiento | La fecha de programación ingresada debe ser estrictamente futura respecto a la fecha actual ($\text{días operativos} > 0$). | Validación Temporal |
| **Control Duplicidad** | Unicidad de Asignación de Bolsa PEP | Se valida que la combinación `(pep1, id_subproyecto, id_fase, id_estacion)` no exista con `estado = 1`. En caso de colisión, se aborta la transacción emitiendo `MSG-MAS-PEP-009`. | Integridad de Clave Única |
| `RN-GLO-001` | Auditoría Inmutable | Cada registro insertado persiste de forma indeleble el usuario de sesión (`usuario_registro`) y el timestamp actual (`fecha_registro`). | Trazabilidad y Auditoría |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y scope `mas_despliegue:presupuesto:bolsa_pep:write`. | Seguridad / Autorización |

### Mensajería Oficial del Sistema
* `MSG-MAS-SUC-050`: `"La bolsa PEP {pep1} y sus asignaciones fueron registradas exitosamente."`
* `MSG-MAS-PEP-001`: `"Su sesión ha caducado, actualizar la página."`
* `MSG-MAS-PEP-009`: `"La combinación de Bolsa PEP, Subproyecto, Fase y Estación ya se encuentra registrada."`
* `MSG-MAS-ERR-002`: `"Debe completar todos los campos obligatorios antes de guardar."`
* `MSG-MAS-CNF-050`: `"¿Está seguro de registrar la bolsa PEP {pep1} para las combinatorias seleccionadas?"`

---

## 4. Especificación Técnica de Arquitectura Target

### 4.1 Contrato REST Target
* **Método y Ruta:** `POST /api/v1/mas-despliegue/presupuesto/bolsas-pep`
* **Headers:** `Authorization: Bearer <JWT>`, `Content-Type: application/json`
* **Seguridad:** `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:bolsa_pep:write')")`
* **Request Payload (`CrearBolsaPepRequestDto`):**
  ```json
  {
    "pep1": "P-2026-01-9988",
    "pep2": null,
    "idProyecto": 12,
    "subproyectos": [101, 102],
    "fases": [2026],
    "estaciones": [5, 8],
    "fechaProgramacion": "2026-12-31",
    "tipoPep": "MO"
  }
  ```
* **Response Payload (`CrearBolsaPepResponseDto` - HTTP 201 Created):**
  ```json
  {
    "success": true,
    "codigoMensaje": "MSG-MAS-SUC-050",
    "mensaje": "La bolsa PEP P-2026-01-9988 y sus asignaciones fueron registradas exitosamente.",
    "pep1": "P-2026-01-9988",
    "totalRegistrosCreados": 4,
    "timestamp": "2026-11-11T15:50:00Z"
  }
  ```

### 4.2 Lógica Transaccional ACID en Aurora PostgreSQL
```sql
BEGIN;

-- 1. Validar no existencia de duplicados activos en la combinatoria
SELECT COUNT(*) 
FROM bolsa_pep 
WHERE pep1 = :pep1
  AND id_subproyecto IN (:subproyectos)
  AND id_fase IN (:fases)
  AND id_estacion IN (:estaciones)
  AND estado = 1;

-- Si count > 0 -> ROLLBACK y lanzar excepción MSG-MAS-PEP-009

-- 2. Inserción masiva de combinatorias cartesianas
INSERT INTO bolsa_pep (
    pep1, pep2, id_subproyecto, id_fase, id_estacion,
    fecha_programacion, estado, tipo_pep, usuario_registro, fecha_registro
) VALUES 
  ('P-2026-01-9988', NULL, 101, 2026, 5, '2026-12-31', 1, 'MO', :idUsuario, CURRENT_TIMESTAMP),
  ('P-2026-01-9988', NULL, 101, 2026, 8, '2026-12-31', 1, 'MO', :idUsuario, CURRENT_TIMESTAMP),
  ('P-2026-01-9988', NULL, 102, 2026, 5, '2026-12-31', 1, 'MO', :idUsuario, CURRENT_TIMESTAMP),
  ('P-2026-01-9988', NULL, 102, 2026, 8, '2026-12-31', 1, 'MO', :idUsuario, CURRENT_TIMESTAMP);

COMMIT;
```

---

## 5. Matriz de Trazabilidad y Dependencias

| Código | Tipo | Relación | Descripción del Impacto |
|---|---|---|---|
| [`HU-MAS-049`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-049/HU-MAS-049.md) | Historia Prerrequisito | Invocador UI | Consola principal desde donde se abre el modal `#modalAddPep`. |
| [`HU-MAS-010`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-010/HU-MAS-010.md) | Historia Sucesora | Consumidor Funcional | Obras registradas imputan a las bolsas PEP creadas. |
| [`HU-MAS-021`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-021/HU-MAS-021.md) | Historia Sucesora | Consumidor Funcional | Estaciones y subproyectos móviles vinculados a las bolsas PEP. |
| [`FLUJO-MAS-ADM-PRE-BOLSA-PEP`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bolsa_pep.md) | Proceso de Negocio | Origen Arquitectónico | Define la Capacidad 2 de registro interactivo unitario de bolsas PEP. |

