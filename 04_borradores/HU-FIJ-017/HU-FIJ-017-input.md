---
id: HU-FIJ-017
title: "Registro Individual de Itemplan O&M: Jurisdicción por Territorio, Asignación de Contratista y Tipología Coax/FO"
epic: Dominio Fija / Operaciones y Mantenimiento (PO-001)
domain: fija
parent_flow: "FL-FIJ-RT-ACTIVIDADES_Y_FIRMANTES_EECC"
bounded_context: operaciones_mantenimiento
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
  - HU-FIJ-016
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-040
status: Draft
priority: High
parent_epic: PO-001
sibling_stories:
  - HU-FIJ-016
  - HU-FIJ-018
  - HU-FIJ-019
  - HU-FIJ-020
---

# [INPUT BRIEF AVANZADO] HU-FIJ-017: Jurisdicción por Territorio, Asignación de Contratista y Tipología Coax/FO

> **Estado del Documento:** Borrador Funcional - Auditado  
> **Dominio:** `fija` (Red Fija / Plan Obra 2.0 / HubLean)  
> **Fecha de Ingesta:** 2026-09-14  
> **Macro-Proceso:** `PO-001` Plan Obra 2.0 / Despliegue Fija -> Gestión O&M -> Registro de Itemplan OIM  
> **Flujo de Proceso Asociado:** `02_contexto/flujos/fija/registro_itemplan_oim.md`  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Comportamiento confirmado desde análisis funcional del módulo de O&M.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Contrato REST target Spring Boot 3 pendiente de definición técnica.  

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-017` ✅ **[Dato Entregado]**
- **Título:** Jurisdicción por Territorio, Asignación de Contratista y Tipología Coax/FO ✅ **[Dato Entregado]**
- **Sistema Origen:** Plan Obra 2.0 / HubLean (Módulo de Registro Obra O&M) ✅ **[Dato Entregado]**
- **Módulo Funcional:** HubLean -> División -> Plan de Obras -> Operaciones y Mantenimiento -> Registro Obra OIM -> Asignación Territorial ✅ **[Dato Entregado]**
- **Rol de Usuario (Como):** Gestor Integratel / Registrador Averías / Gestor Mantenimiento ✅ **[Dato Entregado]**
- **Acción / Necesidad (Quiero):** Resolver la Empresa Colaboradora (EECC) a partir del selector macro de Territorio en lugar de estar supeditado únicamente a la Central MDF, y validar automáticamente los atributos de infraestructura Coaxial (HFC) o Fibra Óptica (FO) del subproyecto seleccionado ✅ **[Dato Entregado]**
- **Valor / Beneficio (Para):** Asignar la contrata mantenedora correcta según el contrato marco territorial de O&M y delimitar las actividades técnicas de reparación permitidas según la tecnología de la planta intervenida ✅ **[Dato Entregado]**

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual (✅ Entregado):** En las obras de mantenimiento (O&M), las contratas operan bajo acuerdos marcos por macro-territorios (ej. Lima Norte, Lima Sur, STC Provincias). La asignación de la EECC debe responder a la jurisdicción territorial seleccionada.
- **Paso previo en la operación (✅ Entregado):** Validación exitosa del Permiso 405 y selección de la Gerencia O&M y Proyecto (`HU-FIJ-016`).
- **Paso posterior en la operación (✅ Entregado):** Definida la contrata y la tecnología, el gestor ingresa la tipificación operativa (Especiales, Rutas u Ordinarios) y las reglas de cotización (`HU-FIJ-018`).
- **Premisa de Estado Operativo (✅ Entregado):** La consulta de EECC por Territorio dispara una petición asíncrona que actualiza reactivamente el selector de contratistas. La evaluación de Coax/FO consulta las estaciones configuradas en el subproyecto.

---

## 3. Comportamiento de Pantalla y Matriz de Controles

### 3.1 Selector Macro de Territorio y Cascada de EECC (`RN-FIJ-040`)

| Control / Campo | Tipo | Obligatorio | Comportamiento Funcional | Estado Auditoría |
| :--- | :--- | :---: | :--- | :---: |
| **Territorio Macro** | Selector desplegable (Dropdown) | **Sí** | Despliega las regiones operativas de O&M (ej. `LIMA NORTE`, `LIMA SUR`, `LIMA CENTRO`, `NORTE`, `SUR`, `CENTRO`, `ORIENTE`). Al cambiar el valor, dispara la llamada a `getEmpresaColabByTerritorio`. | ✅ **[Dato Entregado]** |
| **Empresa Colaboradora (EECC)** | Selector dependiente (Dropdown) | **Sí** | Carga y filtra únicamente aquellas empresas colaboradoras que poseen contrato marco de mantenimiento activo en el Territorio seleccionado. | ✅ **[Dato Entregado]** |
| **Central MDF** | Selector de referencia | **Sí** | Asocia la central física dentro de la jurisdicción del Territorio para efectos de referencia topológica. | ✅ **[Dato Entregado]** |

### 3.2 Diferenciación Tecnológica Coaxial (HFC) vs Fibra Óptica (FO)

| Control / Elemento | Tipo | Comportamiento Funcional | Estado Auditoría |
| :--- | :--- | :--- | :---: |
| **Flag Coaxial (`has_coaxial`)** | Indicador de sistema | Si el subproyecto tiene asignada la estación de Coaxial, habilita el catálogo de actividades técnicas de reparación de red HFC (trobas, amplificadores, conectores). | ✅ **[Dato Entregado]** |
| **Flag Fibra Óptica (`has_fo`)** | Indicador de sistema | Si el subproyecto tiene asignada la estación de FO, habilita el catálogo de actividades técnicas de empalmes ópticos, fusión de hilos y reflectometría OTDR. | ✅ **[Dato Entregado]** |
| **Verificación Combinada** | Evaluación de Subproyecto | Ejecuta `countFOAndCoaxByItemplan` para validar que el subproyecto contenga al menos una de las dos tecnologías de red. Si carece de ambas, notifica advertencia de configuración. | ✅ **[Dato Entregado]** |

---

## 4. Reglas de Negocio Específicas (`01_glosario/reglas_negocio/fija.md`)

- **`RN-FIJ-040` - Asignación y Adjudicación de Contratista por Territorio Macro y Validación Tecnológica Coax/FO:** La determinación de la Empresa Colaboradora en el módulo O&M se resuelve a partir del Territorio macro seleccionado, mostrando únicamente contratas con contrato de mantenimiento vigente en dicha jurisdicción. El sistema valida si el subproyecto corresponde a tecnología Coaxial (HFC) o Fibra Óptica (FO) para habilitar las actividades técnicas operativas de campo autorizadas.

---

## 5. Mensajes de Sistema (`01_glosario/dominios/fija.md`)

- **`MSG-FIJ-040`:** "Territorio actualizado: Empresas colaboradoras filtradas para la jurisdicción {territorio}."
- **`MSG-FIJ-040A`:** "Tecnología de red validada: Subproyecto configurado con soporte para {tecnologia_red}."

---

## 6. Integraciones y Servicios (Target REST / OpenAPI)

| Servicio Target | Método REST | Descripción Funcional | Estado |
| :--- | :---: | :--- | :--- |
| `/api/v1/fija/oim/territorios/{idTerritorio}/eecc` | `GET` | Obtiene el catálogo de contratas mantenedoras homologadas para el Territorio macro. | ⚠️ **[FALTA AGREGAR / POR DEFINIR]** |

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
Característica: Jurisdicción por Territorio, Asignación de EECC y Tipología Coax/FO

  Escenario: Filtrado de EECC al seleccionar Territorio Macro
    Dado que el gestor se encuentra en el formulario de registro O&M
    Cuando selecciona el Territorio "LIMA NORTE"
    Entonces el sistema invoca la consulta de contratas por territorio
    Y el combo de EECC despliega únicamente las empresas colaboradoras mantenedoras homologadas para Lima Norte

  Escenario: Validación de tecnología Fibra Óptica en Subproyecto O&M
    Dado que el gestor selecciona un subproyecto de mantenimiento de cableado troncal
    Cuando el sistema evalúa la configuración del subproyecto
    Entonces detecta que posee activa la estación de Fibra Óptica (has_fo = 1)
    Y habilita las actividades técnicas de fusión y empalmes ópticos
```
