---
id: HU-FIJ-021
title: "Registro de Itemplan O&M Sin Restricción de Zona y Liberación de Contratista por Territorio"
epic: Dominio Fija / Operaciones y Mantenimiento (PO-001)
domain: fija
parent_flow: "FL-FIJ-RT-ACTIVIDADES_Y_FIRMANTES_EECC"
bounded_context: operaciones_mantenimiento
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-016
  - HU-FIJ-017
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-034
  - RN-FIJ-035
  - RN-FIJ-039
  - RN-FIJ-040
  - RN-FIJ-045
status: Draft
priority: High
parent_epic: PO-001
sibling_stories:
  - HU-FIJ-016
  - HU-FIJ-017
  - HU-FIJ-018
  - HU-FIJ-019
  - HU-FIJ-020
---

# [INPUT BRIEF AVANZADO] HU-FIJ-021: Registro de Itemplan O&M Sin Restricción de Zona y Liberación de Contratista por Territorio

> **Estado del Documento:** Borrador Funcional - Auditado  
> **Dominio:** `fija` (Red Fija / Plan Obra 2.0 / HubLean)  
> **Fecha de Ingesta:** 2026-09-14  
> **Macro-Proceso:** `PO-001` Plan Obra 2.0 / Despliegue Fija -> Gestión O&M -> Registro de Itemplan No Zonal  
> **Flujo de Proceso Asociado:** `02_contexto/flujos/fija/registro_itemplan_oim.md`  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Comportamiento confirmado desde análisis funcional de O&M No Zonal.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Delimitación geográfica formal de Territorios y especificación de endpoints REST target Spring Boot 3.  

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-021` ✅ **[Dato Entregado]**
- **Título:** Registro de Itemplan O&M Sin Restricción de Zona y Liberación de Contratista por Territorio ✅ **[Dato Entregado]**
- **Sistema Origen:** Plan Obra 2.0 / HubLean (Módulo de Registro Obra O&M No Zonal) ✅ **[Dato Entregado]**
- **Módulo Funcional:** HubLean -> División -> Plan de Obras -> Operaciones y Mantenimiento -> Registro Obra OIM -> Modalidad No Zonal ✅ **[Dato Entregado]**
- **Rol de Usuario (Como):** Gestor Integratel / Administrador O&M (Permiso 405) ✅ **[Dato Entregado]**
- **Acción / Necesidad (Quiero):** Registrar una obra de mantenimiento en modalidad "Sin Restricción de Zona" (No Zonal), liberando el selector de Empresas Colaboradoras (EECC) para permitir adjudicar la obra a cualquier contratista homologada a nivel nacional independientemente del Territorio o Central seleccionada ✅ **[Dato Entregado]**
- **Valor / Beneficio (Para):** Posibilitar la atención de reparaciones críticas o reequilibrio de carga operacional mediante contratistas especializadas o nacionales cuando la EECC territorial no cuente con capacidad instalada inmediata ✅ **[Dato Entregado]**

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual (✅ Entregado):** En el flujo O&M estándar (`HU-FIJ-017`), la selección del Territorio macro restringe las EECCs a aquellas con contrato marco en la zona. La variante **No Zonal O&M** habilita una vista flexibilizada donde el catálogo de contratas se presenta completo a nivel nacional.
- **Paso previo en la operación (✅ Entregado):** Autenticación de sesión con Permiso 405 activo y selección de la Gerencia O&M elegible (PEX, STC Lima o Planta Externa) (`HU-FIJ-016`).
- **Paso posterior en la operación (✅ Entregado):** Ejecutada la asignación libre, el registro preserva todas las reglas de O&M: geocercado Bounding Box Perú (`RN-FIJ-035`), tipificación por siniestro/rutas/ordinarios (`RN-FIJ-041`), salto a `EN OBRA` si aplica pase automático (`RN-FIJ-042`), umbral > S/ 30.00 (`RN-FIJ-043`), marcación de quiebre SAP por falta de saldo (`RN-FIJ-044`) y registro en bitácora de trazabilidad territorial bajo el régimen de asignación libre.
- **Premisa de Estado Operativo (✅ Entregado):** Todos los filtros de seguridad, gerencias y tipificación O&M se aplican strictly; la única desinhibición intencional es el alcance geográfico de selección de la contrata.

---

## 3. Comportamiento de Pantalla y Matriz de Controles

### 3.1 Comparativa de Selección de EECC: Modo Territorial vs Modo No Zonal O&M (`RN-FIJ-045`)

| Control / Elemento | Modo Estándar O&M (Territorial) | Modo No Zonal O&M (Sin Restricción) | Estado Auditoría |
| :--- | :--- | :--- | :---: |
| **Punto de Entrada** | Formulario Estándar O&M. | Formulario O&M Sin Restricción de Zona. | ✅ **[Dato Entregado]** |
| **Selector de Territorio** | Filtra obligatoriamente la lista de EECCs por la jurisdicción del Territorio. | Permite seleccionar Territorio pero **desbloquea** la lista de EECCs. | ✅ **[Dato Entregado]** |
| **Catálogo de EECC** | Despliega únicamente las contratas con contrato marco en el Territorio. | Despliega el **catálogo nacional completo** de EECCs homologadas activas. | ✅ **[Dato Entregado]** |
| **Preselección Sugerida** | Muestra la EECC territorial asignada. | Muestra la EECC territorial como sugerencia pero permite reasignación libre. | ✅ **[Dato Entregado]** |
| **Exclusión EECC ID 11** | Inhabilitada con `disabled="disabled"`. | Inhabilitada con `disabled="disabled"`. | ✅ **[Dato Entregado]** |
| **Marcación de Bitácora** | Persiste bajo régimen de Asignación Zonal Estándar. | Persiste bajo régimen de Asignación Libre Territorial (No Zonal). | ✅ **[Dato Entregado]** |

### 3.2 Preservación de Reglas Generales de O&M en Modalidad No Zonal

| Regla de Negocio | Aplicación en Modo No Zonal O&M | Estado Auditoría |
| :--- | :--- | :---: |
| **Filtro de Gerencias (`RN-FIJ-039`)** | Restringido a PEX, STC Lima y Planta Externa/Despliegue. | ✅ **[Dato Entregado]** |
| **Geocercado Bounding Box (`RN-FIJ-035`)** | Exige Latitud `[-18.35, -0.038]` y Longitud `[-81.33, -68.65]`. | ✅ **[Dato Entregado]** |
| **Tipificación y Cotización PDF (`RN-FIJ-041`)** | Proyectos Especiales por Daños/Cortes exigen cotización PDF y tarifa de mano de obra activa. | ✅ **[Dato Entregado]** |
| **Pase Automático EN OBRA (`RN-FIJ-042`)** | Si el subproyecto tiene pase automático activo, pasa de inmediato a `EN OBRA` con log. | ✅ **[Dato Entregado]** |
| **Umbral Financiero OC (`RN-FIJ-043`)** | Omite la emisión de OC en SAP si el costo MO es `<= S/ 30.00`. | ✅ **[Dato Entregado]** |
| **Quiebre Presupuestal SAP (`RN-FIJ-044`)** | Si falta saldo en la bolsa PEP de SAP, asigna marca de Quiebre Presupuestal sin hacer rollback. | ✅ **[Dato Entregado]** |

---

## 4. Reglas de Negocio Específicas (`01_glosario/reglas_negocio/fija.md`)

- **`RN-FIJ-045` - Asignación Territorial de EECC en O&M y Excepción Libre en Modalidad No Zonal:** En el módulo O&M, la asignación de la Empresa Colaboradora opera por defecto bajo restricción territorial. Al ingresar en la modalidad "Sin Restricción de Zona" (No Zonal), el sistema libera el catálogo de EECCs permitiendo adjudicar la obra a cualquier contratista homologada a nivel nacional, preservando intactas todas las demás validaciones de seguridad, gerencias, tipificación, pase a obra y quiebres de SAP, y registrando la operación bajo régimen de asignación libre territorial en el log de trazabilidad geográfica.

---

## 5. Mensajes de Sistema (`01_glosario/dominios/fija.md`)

- **`MSG-FIJ-045`:** "Modalidad No Zonal activada: Catálogo nacional de Empresas Colaboradoras liberado para asignación flexible O&M."
- **`MSG-FIJ-045A`:** "Auditoría geográfica registrada: Obra O&M {itemplan} persistida bajo régimen de asignación libre territorial."

---

## 6. Integraciones, Servicios y Auditoría de Brechas (Target REST / OpenAPI)

| Servicio Target | Método REST | Descripción Funcional | Estado |
| :--- | :---: | :--- | :--- |
| `/api/v1/fija/oim/eecc/catalogo-no-zonal` | `GET` | Consulta el catálogo nacional completo de EECCs para asignación libre No Zonal O&M. | ⚠️ **[FALTA AGREGAR / POR DEFINIR]** |
| `/api/v1/fija/oim/territorios/delimitacion` | `GET` | Endpoint target para consultar la delimitación geográfica formal de Territorio 1, Territorio 2 y Territorio 3. | ⚠️ **[FALTA AGREGAR / POR DEFINIR]** |

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
Característica: Registro de Itemplan O&M Sin Restricción de Zona y Liberación de Contratista por Territorio

  Escenario: Liberación del catálogo nacional de EECC en modalidad No Zonal O&M
    Dado que el gestor con Permiso 405 accede a la vista "Registro O&M - Modalidad No Zonal"
    Cuando selecciona el Territorio "LIMA SUR" y despliega el combo de Empresa Colaboradora
    Entonces el sistema presenta el catálogo completo de contratas homologadas a nivel nacional
    Y permite seleccionar una EECC sin contrato territorial en Lima Sur

  Escenario: Preservación de cotización obligatoria en Proyectos Especiales No Zonal
    Dado que la obra O&M se registra en modalidad No Zonal para un proyecto de "Cortes de Fibra"
    Cuando el gestor intenta guardar sin adjuntar el archivo PDF de cotización
    Entonces el sistema detiene la transacción exigiendo el expediente de sustento
    Y preserva todas las reglas de validación de tipificación O&M

  Escenario: Marcación de auditoría zonal para alta No Zonal
    Dado que el gestor completa exitosamente el alta No Zonal de un Itemplan O&M
    Cuando la transacción atómica realiza el commit en la base de datos
    Entonces el sistema inserta el registro de trazabilidad geográfica con la clasificación de asignación libre territorial
    Y notifica la confirmación con el mensaje MSG-FIJ-045A
```
