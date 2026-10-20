---
id: HU-FIJ-237
title: "Filiación de Proyecto y Selección de ItemPlan Madre en Registro de Obra Pública"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
shared_dependencies:
  - usuarios
prerequisites: []
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-018
  - RN-FIJ-OP-05
status: Validado_Funcional
priority: High
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / MatSelect / Angular Signals)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
last_updated: 2026-10-20
---

# HU-FIJ-237 — Filiación de Proyecto y Selección de ItemPlan Madre en Registro de Obra Pública

## 1. Historia de Usuario

### 1.1 Declaración Canónica
* **Como:** Gestor de Integratel (TDP) autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE` o `TI_SOPORTE`).
* **Quiero:** Acceder a la sección superior del formulario de registro de obra pública donde el campo Proyecto se encuentra fijado de forma inmutable en "OBRAS PUBLICAS", seleccionar interactivamente un Subproyecto de la cartera y desplegar en el selector de "ITEMPLAN MADRE" únicamente las obras macro que pertenezcan a dicho subproyecto, se encuentren activas y no estén en estado "Certificado", autocompletando el campo de Indicador con el código único del Itemplan Madre seleccionado.
* **Para:** Establecer el vínculo jerárquico indispensable entre el nuevo tramo físico de obra pública y su expediente madre de financiamiento de ingeniería, evitando la asignación errónea de proyectos o expedientes macro inhabilitados.

### 1.2 Alcance y Desacoplamiento (Modelo Jerárquico HL-133)
* **Macro-Proceso / Flujo Origen:** `FL-FIJ-RT-GETREGITEMOP` ([registro_itemplan_op_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/registro_itemplan_op_madre.md)), Capacidad 1: Filiación de Proyecto y Selección de ItemPlan Madre.
* **Dentro del Alcance:**
  * Acceso condicionado al permiso RBAC 284 (`fija:registro_itemplan_op:read`) o 423 (`fija:registro_itemplan_op:unrestricted_zone`).
  * Bloqueo inmutable del campo `txtProyecto` con el valor `OBRAS PUBLICAS` (ID = 4).
  * Carga dinámica reactiva del catálogo de subproyectos de obras públicas (`cboSubproyecto`).
  * Filtrado estricto en cascada de ItemPlan Madre (`cboItemplanMadre`) bajo las 3 condiciones de `RN-FIJ-OP-05` (mismo subproyecto, activo y no certificado).
  * Autocompletado del campo `txtIndicador` con el código unívoco de la madre seleccionada (`M-AA-MM-XXX`).
  * Almacenamiento en el estado del formulario de la Empresa Colaboradora (EECC) asignada a la madre para validaciones posteriores.
* **Fuera del Alcance:**
  * Georreferenciación cartográfica en Google Maps y resolución espacial de EECC (delegado formalmente a `HU-FIJ-238`).
  * Validación de cronograma, alta transaccional de obra en PRE-REGISTRO y pase automático a DISEÑO (delegado a `HU-FIJ-239`).

---

## 2. Reglas de Negocio Oficiales

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo | Mensaje Asociado |
|---|---|---|:---:|:---:|
| `RN-GLO-001` | Autenticación y Autorización Centralizada | Todo acceso al formulario exige token JWT vigente con scope `fija:registro_itemplan_op:read` (Permiso 284) o `fija:registro_itemplan_op:unrestricted_zone` (Permiso 423). La ausencia del claim emite `MSG-FIJ-691` o `MSG-FIJ-692`. | Seguridad | `MSG-FIJ-691` / `MSG-FIJ-692` |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | La asociación del ItemPlan Madre queda registrada inmutablemente para auditoría al completarse el alta de la obra. | Trazabilidad | — |
| `RN-FIJ-001` | Control de Acceso por Módulo y SoD | El acceso está reservado exclusivamente para personal TDP. Las Empresas Colaboradoras (`TERRITORIO_INGENIERIA_CONTRATAS`) tienen prohibido el acceso a la creación de obras. | Seguridad / SoD | `MSG-FIJ-692` |
| `RN-FIJ-002` | Trazabilidad y Auditoría de Estados | Los estados del ItemPlan Madre se evalúan en tiempo real en base de datos para impedir vinculaciones inconsistentes. | Integridad de Datos | — |
| `RN-FIJ-018` | Principio de Desacoplamiento Madre vs. Hijo | El Itemplan Hijo hereda la filiación de Obras Públicas pero se desvincula presupuestalmente de los expedientes de ingeniería de la madre para ejecutar obras físicas en campo (MO y MAT). | Arquitectura Negocio | — |
| `RN-FIJ-OP-05` | Filtrado Exclusivo de ItemPlan Madre en Combo | `cboItemplanMadre` lista únicamente expedientes macro que cumplan simultáneamente: (1) `subproyecto_id == subproyecto_seleccionado`, (2) `estado != 'CANCELADO'`, y (3) `estado != 'CERTIFICADO'`. | Filtro de Catálogo | — |

### Mensajería Oficial del Sistema
* `MSG-FIJ-691`: *"Su sesión ha expirado, ingrese nuevamente al sistema."*
* `MSG-FIJ-692`: *"Acceso denegado: No cuenta con el permiso requerido para esta acción."*
* `MSG-FIJ-704`: *"Debe completar todos los campos obligatorios del formulario"*

---

## 3. Especificación Técnica

### 3.1 Seguridad, Roles y Scopes JWT
* **Ruta Estándar (`/getRegItemOp`):** Scope `fija:registro_itemplan_op:read` (Permiso DB Base 284).
* **Ruta Sin Restricción (`/getRegItemOp?zona=true`):** Scope `fija:registro_itemplan_op:unrestricted_zone` (Permiso DB Base 423).
* **Perfiles Autorizados TDP:** `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID 130), `TERRITORIO_INGENIERIA_GESTOR` (ID 145), `TERRITORIO_INGENIERIA_JEFE` (ID 132), `TERRITORIO_PEX_HFC_OPERACIONES` (ID 151), `TERRITORIO_INGENIERIA_SOPORTE` (ID 126), `DESPLIEGUE_SOPORTE` (ID 106), `TI_SOPORTE` (ID 149).
* **Perfil Prohibido:** `TERRITORIO_INGENIERIA_CONTRATAS` (ID 127).

### 3.2 Contratos de Servicio OpenAPI (Spring Boot 3 / Java 21)

#### A. Inicialización del Formulario de Registro
* **Endpoint:** `GET /api/v1/obras-publicas/registro-itemplan/init?zona={bool}`
* **PreAuthorize:** `hasAnyAuthority('fija:registro_itemplan_op:read', 'fija:registro_itemplan_op:unrestricted_zone')`
* **Response 200 OK:**
```json
{
  "proyecto": {
    "id": 4,
    "nombre": "OBRAS PUBLICAS",
    "bloqueado": true
  },
  "subproyectos": [
    { "id": 101, "nombre": "MTC" },
    { "id": 102, "nombre": "ATU" },
    { "id": 103, "nombre": "SEDECOS/EDOS" },
    { "id": 104, "nombre": "PROYECTOS ESPECIALES MTC" }
  ],
  "modalidadSinRestriccion": false,
  "fase": "2026"
}
```

#### B. Consulta Reactiva de ItemPlan Madre Elegibles (`RN-FIJ-OP-05`)
* **Endpoint:** `GET /api/v1/obras-publicas/registro-itemplan/itemplans-madre?subproyectoId={id}`
* **PreAuthorize:** `hasAnyAuthority('fija:registro_itemplan_op:read', 'fija:registro_itemplan_op:unrestricted_zone')`
* **Response 200 OK:**
```json
[
  {
    "itemplanMadre": "M-26-10-016",
    "nombre": "REUBICACION LINEAS MTC TRAMO 01",
    "idEmpresaColab": 8,
    "empresaColab": "DOMINION",
    "estado": "Diseño",
    "cui": "2498112"
  },
  {
    "itemplanMadre": "M-26-10-022",
    "nombre": "INTERFERENCIA ELECTRICA MTC",
    "idEmpresaColab": 14,
    "empresaColab": "TECHTRONIC",
    "estado": "Registrado",
    "cui": "2501099"
  }
]
```

### 3.3 Modelo de Base de Datos (PostgreSQL Aurora)
* **Tablas Consultadas:** `subproyecto`, `itemplan_madre`, `empresa_colaboradora`.
* **Criterio SQL de Filtrado (`RN-FIJ-OP-05`):**
```sql
SELECT ipm.itemplan_madre, ipm.nombre, ipm.id_empresa_colab, ec.empresa_colab_desc, ipm.estado, ipm.cui
FROM fija_obras_publicas.itemplan_madre ipm
JOIN fija_catalogo.empresa_colaboradora ec ON ipm.id_empresa_colab = ec.id_empresa_colab
WHERE ipm.id_subproyecto = :subproyectoId
  AND ipm.estado NOT IN ('CANCELADO', 'Certificado')
ORDER BY ipm.fecha_registro DESC;
```

---

## 4. Criterios de Aceptación (BDD Gherkin)

```gherkin
@HU-FIJ-237 @smoke @happy_path
Escenario: Inicialización de formulario y filtrado exitoso de ItemPlan Madre elegible
  Dado que el usuario con perfil "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" y scope "fija:registro_itemplan_op:read" accede a "/getRegItemOp"
  Entonces el sistema presenta el formulario con el campo "txtProyecto" bloqueado en "OBRAS PUBLICAS"
  Y el selector "cboItemplanMadre" permanece deshabilitado
  Cuando el usuario selecciona el subproyecto "MTC" en "cboSubproyecto"
  Entonces el sistema consulta al backend y habilita "cboItemplanMadre"
  Y lista únicamente los ItemPlan Madre que pertenecen a "MTC", tienen estado diferente a "CANCELADO" y diferente a "CERTIFICADO"
  Cuando el usuario selecciona el ItemPlan Madre "M-26-10-016"
  Entonces el campo "txtIndicador" se autocompleta inmediatamente con "M-26-10-016"

@HU-FIJ-237 @business_rule @filter
Escenario: Exclusión estricta de ItemPlan Madre cancelados o certificados
  Dado que existe un ItemPlan Madre "M-26-05-001" en estado "CANCELADO"
  Y existe un ItemPlan Madre "M-26-06-002" en estado "CERTIFICADO", ambos pertenecientes al subproyecto "MTC"
  Cuando el gestor selecciona el subproyecto "MTC" en "cboSubproyecto"
  Entonces el selector "cboItemplanMadre" excluye de la lista tanto a "M-26-05-001" como a "M-26-06-002"
  Y muestra únicamente expedientes en estados operativos vigentes ("Registrado", "Diseño", "Terminado", "En Certificación")

@HU-FIJ-237 @security @sod
Escenario: Bloqueo de acceso a usuario de Empresa Colaboradora (EECC)
  Dado que un usuario con perfil "TERRITORIO_INGENIERIA_CONTRATAS" intenta ingresar a la ruta "/getRegItemOp"
  Cuando el frontend evalúa los permisos del token JWT
  Entonces el sistema bloquea el renderizado de la pantalla
  Y redirige al usuario a la vista principal emitiendo el mensaje de seguridad "MSG-FIJ-692"
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

### 5.1 Requisitos No Funcionales (NFR)
* **Rendimiento:** Tiempo de respuesta del endpoint de consulta de madres inferior a 200 ms mediante índice en `(id_subproyecto, estado)`.
* **Usabilidad:** Autocompletado del código de indicador en menos de 50 ms mediante enlace bidireccional reactivo en Angular.
* **Seguridad:** Aislamiento absoluto contra usuarios de contratistas externas (SoD).

### 5.2 Definition of Ready (DoR)
- [x] Flujo de negocio homologado en `02_contexto/flujos/fija/despliegue_fija/obras_publicas/registro_itemplan_op_madre.md`.
- [x] Reglas de negocio identificadas (`RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-018`, `RN-FIJ-OP-05`).
- [x] Contratos OpenAPI REST y DTOs definidos sin scripts legacy `php`.
- [x] Criterios BDD Gherkin estructurados en escenarios positivos, de filtro y seguridad.

### 5.3 Definition of Done (DoD)
- [ ] Componente Angular 18+ implementado con `FormGroup`, `cboSubproyecto` reactivo y `cboItemplanMadre`.
- [ ] Directiva de seguridad verificada bloqueando a usuarios EECC.
- [ ] Endpoint Spring Boot 3 probado con cobertura de pruebas unitarias $\ge 85\%$.
- [ ] Verificación de exclusión de madres canceladas y certificadas validada en staging.
- [ ] Aprobación de QA y Product Owner.
