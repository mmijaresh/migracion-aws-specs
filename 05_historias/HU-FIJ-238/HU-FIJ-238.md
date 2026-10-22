---
id: HU-FIJ-238
title: "Georreferenciación Cartográfica y Asignación de EECC en Registro de Obra Pública"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-FIJ-237
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-OP-01
  - RN-FIJ-OP-02
status: Validado_Funcional
priority: High
technical_stack:
  frontend: "Angular 18+ (@angular/google-maps / Reactive Forms / Signals)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ con PostGIS (Amazon Aurora Serverless v2)"
last_updated: 2026-10-20
---

# HU-FIJ-238 — Georreferenciación Cartográfica y Asignación de EECC en Registro de Obra Pública

## 1. Historia de Usuario

### 1.1 Declaración Canónica
* **Como:** Gestor de Integratel (TDP) autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE` o `TI_SOPORTE`).
* **Quiero:** Interactuar con el mapa cartográfico interactivo de Google Maps marcando la ubicación física del nuevo tramo de obra pública o ingresando manualmente sus coordenadas X/Y en formato WGS84, resolviendo de forma automática la Central telefónica (MDF), Jefatura y Zonal mediante intersección geoespacial de polígonos KMZ/PostGIS, y gestionando la asignación de la Empresa Colaboradora (EECC) según la modalidad de acceso: autocompletada y bloqueada por la cobertura territorial de la central en la ruta estándar `/getRegItemOp` exigiendo estricta consistencia con la EECC del ItemPlan Madre (`RN-FIJ-OP-01`), o habilitada como selector interactivo libre sin bloqueo en la ruta sin restricción `/getRegItemOp?zona=true` (`RN-FIJ-OP-02`).
* **Para:** Garantizar la precisión cartográfica del trazado de red, asegurar el cumplimiento contractual y la concordancia de la contrata adjudicataria respecto al expediente macro de ingeniería, y permitir la redistribución operativa de carga o atención de contingencias técnicas mediante la modalidad sin restricción autorizada.

### 1.2 Alcance y Desacoplamiento (Modelo Jerárquico HL-133)
* **Macro-Proceso / Flujo Origen:** `FL-FIJ-RT-GETREGITEMOP` ([registro_itemplan_op_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/registro_itemplan_op_madre.md)), Capacidad 2: Georreferenciación Cartográfica y Asignación de EECC.
* **Dentro del Alcance:**
  * Integración del componente interactivo de mapas Google Maps (`pnlMapaGeoreferenciacion`) con marcador arrastrable y centrado en territorio nacional.
  * Captura bidireccional reactiva de coordenadas numéricas WGS84 (`txtCoordX` y `txtCoordY`) con máscara decimal.
  * Resolución geoespacial asíncrona de Central telefónica (`txtCentral`), Jefatura (`txtJefatura`) y Zonal operativa (`txtZonal`) mediante evaluación de polígonos KMZ/PostGIS.
  * Comportamiento condicional de la Empresa Colaboradora según la variante de ruta técnica invocada:
    * **Ruta Estándar (`/getRegItemOp` - Permiso 284):** El campo `txtEmpresaColaboradora` se autocompleta con la contrata adjudicataria de la central y se bloquea como solo lectura. Evalúa la regla de negocio `RN-FIJ-OP-01` (consistencia obligatoria con la EECC del ItemPlan Madre seleccionado en `HU-FIJ-237`).
    * **Ruta Sin Restricción (`/getRegItemOp?zona=true` - Permiso 423):** Se renderiza el selector `cboEmpresaColaboradora` interactivo y editable, cargando el catálogo completo de contratas activas y aplicando el bypass de consistencia territorial `RN-FIJ-OP-02`.
* **Fuera del Alcance:**
  * Filiación inicial del subproyecto y filtrado de obras macro elegibles (cubierto formalmente en `HU-FIJ-237`).
  * Captura de metadatos de cronograma, validación de fechas no retroactivas, autogeneración del código de obra y pase a DISEÑO (delegado a `HU-FIJ-239`).

---

## 2. Reglas de Negocio Oficiales

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo | Mensaje Asociado |
|---|---|---|:---:|:---:|
| `RN-GLO-001` | Autenticación y Autorización Centralizada | Toda invocación al servicio cartográfico y geográfico exige token JWT vigente con scope `fija:registro_itemplan_op:read` (Permiso 284) o `fija:registro_itemplan_op:unrestricted_zone` (Permiso 423). La carencia del claim emite `MSG-FIJ-691` o `MSG-FIJ-692`. | Seguridad | `MSG-FIJ-691` / `MSG-FIJ-692` |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Las coordenadas geográficas capturadas y la central telefónica resuelta quedan inmutablemente vinculadas al registro de auditoría de la obra. | Trazabilidad | — |
| `RN-FIJ-001` | Control de Acceso por Módulo y SoD | Prohibición estricta a usuarios con rol de contrata externa (`TERRITORIO_INGENIERIA_CONTRATAS`, ID 127) para acceder o manipular la georreferenciación de la obra. | Seguridad / SoD | `MSG-FIJ-692` |
| `RN-FIJ-002` | Trazabilidad y Auditoría de Estados | La consistencia espacial y territorial se audita y valida en tiempo real en la capa de persistencia espacial. | Integridad de Datos | — |
| `RN-FIJ-OP-01` | Consistencia de Contrata en Ruta Estándar | En `/getRegItemOp`, al procesar la obra, la EECC resuelta por coordenadas geográficas debe ser estrictamente idéntica a la EECC del ItemPlan Madre asociado (`eecc_hijo == eecc_madre`). Si existe discrepancia, el sistema bloquea con la alerta modal `MSG-FIJ-702`. | Control Bloqueante | `MSG-FIJ-702` |
| `RN-FIJ-OP-02` | Excepción en Ruta Sin Restricción de Zona | En `/getRegItemOp?zona=true`, la validación bloqueante de concordancia territorial de contrata queda desactivada, permitiendo al gestor seleccionar manualmente cualquier EECC activa. | Excepción Operativa | — |

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad y Permisos:**
  * Modalidad Estándar: Permiso DB `284`, Claim JWT `fija:registro_itemplan_op:read`.
  * Modalidad Sin Restricción: Permiso DB `423`, Claim JWT `fija:registro_itemplan_op:unrestricted_zone`.
* **Endpoints API (OpenAPI Contract):**
  * `POST /api/v1/obras-publicas/registro-itemplan/resolver-coordenadas`: Recibe coordenadas `{ latitud: -12.0464, longitud: -77.0365 }` y retorna la central, jefatura, zonal y contrata adjudicataria por intersección PostGIS.
  * `GET /api/v1/obras-publicas/registro-itemplan/empresas-colaboradoras`: Retorna el catálogo maestro de contratas activas de red fija para poblar `cboEmpresaColaboradora` en modalidad sin restricción.
* **Modelo Relacional / Espacial (DDL PostgreSQL Aurora):**
  * Consulta espacial en tabla `fija_cobertura.central_poligono` con función `ST_Contains(geometria, ST_SetSRID(ST_Point(:longitud, :latitud), 4326))`.
  * Índice GiST espacial optimizado `idx_central_poligono_gist`.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-FIJ-238 @smoke @happy_path
Escenario: Georreferenciación exitosa y concordancia de contrata en modalidad estándar
  Dado que el Gestor opera en la ruta estándar "/getRegItemOp" con permiso 284
  Y ha seleccionado un ItemPlan Madre asignado a la contrata "DOMINION"
  Cuando hace clic en el mapa Google Maps sobre coordenadas pertenecientes a una central atendida por "DOMINION"
  Entonces el sistema autocompleta "txtCoordX" y "txtCoordY"
  Y resuelve y despliega la Central, Jefatura y Zonal correspondientes
  Y autocompleta el campo "txtEmpresaColaboradora" con "DOMINION" en modo bloqueado
  Y autoriza la transición hacia la sección de datos operativos sin alertas

@HU-FIJ-238 @negative @business_rule
Escenario: Bloqueo de consistencia de contrata en modalidad estándar
  Dado que el Gestor opera en "/getRegItemOp" con un ItemPlan Madre asignado a "DOMINION"
  Cuando marca en el mapa coordenadas que resuelven una central atendida por "TECHTRONIC"
  Y el sistema autocompleta "txtEmpresaColaboradora" con "TECHTRONIC" en modo solo lectura
  Y el usuario intenta proceder con el guardado
  Entonces el sistema bloquea la transacción
  Y despliega la alerta modal "MSG-FIJ-702": "La EECC del Itemplan hijo debe ser igual a la del Itemplan Madre."

@HU-FIJ-238 @exception @unrestricted_zone
Escenario: Asignación libre de EECC en modalidad sin restricción de zona
  Dado que el Gestor accede a "/getRegItemOp?zona=true" con permiso 423
  Y ha seleccionado un ItemPlan Madre asignado a "DOMINION"
  Cuando marca coordenadas en una central perteneciente a "TECHTRONIC"
  Entonces el sistema mantiene habilitado el menú desplegable "cboEmpresaColaboradora"
  Cuando el usuario selecciona manualmente la contrata "DOMINION" (o mantiene "TECHTRONIC")
  Entonces el sistema aplica la regla de excepción "RN-FIJ-OP-02"
  Y permite continuar el proceso de registro sin bloqueo por discrepancia territorial
```

---

## 5. Trazabilidad de Arquitectura y Lineamientos CoE

* **Gobierno API:** Servicios RESTful síncronos con endpoints en kebab-case, validación de coordenadas numéricas WGS84 dentro del cuadrante territorial del Perú (`lat` entre -18.5 y 0.0, `lng` entre -81.5 y -68.5).
* **CoE Seguridad & DevSecOps:** Separación estricta de perfiles y SoD. El flag de excepción territorial (`zona=true`) no puede ser auto-asignado por el cliente frontend; es validado criptográficamente contra el claim JWT `fija:registro_itemplan_op:unrestricted_zone`.
* **CoE Observabilidad:** Traza distribuida en AWS X-Ray para el tiempo de cómputo de la consulta geoespacial PostGIS, garantizando latencias menores a 120 ms.
