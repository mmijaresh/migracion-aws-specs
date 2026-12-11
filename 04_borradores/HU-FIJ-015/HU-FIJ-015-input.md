---
id: HU-FIJ-015
title: "Registro Individual de Itemplan Sin Restricción de Zona y Asignación Flexible de Contratista"
epic: Dominio Fija / Gestión de Obras (PO-001)
domain: fija
parent_flow: "FL-FIJ-RT-CONSULTA-OBRAS"
bounded_context: gestion_obras
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-011
  - HU-FIJ-013
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-034
  - RN-FIJ-035
  - RN-FIJ-036
  - RN-FIJ-037
  - RN-FIJ-038
status: Draft
priority: High
parent_epic: PO-001
sibling_stories:
  - HU-FIJ-011
  - HU-FIJ-012
  - HU-FIJ-013
  - HU-FIJ-014
---

# [INPUT BRIEF AVANZADO] HU-FIJ-015: Registro Individual de Itemplan Sin Restricción de Zona y Asignación Flexible de Contratista

> **Estado del Documento:** Borrador Funcional - Auditado  
> **Dominio:** `fija` (Red Fija / Plan Obra 2.0 / HubLean)  
> **Fecha de Ingesta:** 2026-09-14  
> **Macro-Proceso:** `PO-001` Plan Obra 2.0 / Despliegue Fija -> Gestión Integratel -> Registro de Itemplan (Variante Sin Restricción)  
> **Flujo de Proceso Asociado:** `02_contexto/flujos/fija/registro_individual_itemplan.md`  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Comportamiento confirmado desde análisis funcional del sistema de registro.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Criterios de autorización especial o permisos RBAC granulares pendientes de definición técnica target.  

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-015` ✅ **[Dato Entregado]**
- **Título:** Registro Individual de Itemplan Sin Restricción de Zona y Asignación Flexible de Contratista ✅ **[Dato Entregado]**
- **Sistema Origen:** Plan Obra 2.0 / HubLean (Módulo de Registro Obra sin restricción zonal) ✅ **[Dato Entregado]**
- **Módulo Funcional:** HubLean -> División -> Plan de Obras -> Despliegue Fija -> Gestión Integratel -> Registro Obra (Modalidad "Sin Restricción de Zona") ✅ **[Dato Entregado]**
- **Rol de Usuario (Como):** Gestor Integratel / Gestor de Obra / Gestor OO.PP ✅ **[Dato Entregado]**
- **Acción / Necesidad (Quiero):** Registrar una obra de Red Fija en la modalidad sin restricción zonal, disponiendo del campo Empresa Colaboradora (EECC) habilitado como selector desplegable editable (dropdown) en lugar de una etiqueta bloqueada de solo lectura, con la contrata natural sugerida por defecto al posicionar el pin en el mapa y la facultad de reasignar libremente la contratista ejecutante ✅ **[Dato Entregado]**
- **Valor / Beneficio (Para):** Permitir la adjudicación discrecional y flexible de obras a empresas colaboradoras no naturales de la zona geográfica, facilitando el balanceo de carga de trabajo operacional y la atención prioritaria de obras especiales o contingencias territoriales ✅ **[Dato Entregado]**

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual (✅ Entregado):** En el flujo estándar de registro de obras (`HU-FIJ-011` / `HU-FIJ-013`), la Empresa Colaboradora (EECC) viene bloqueada de solo lectura y condicionada de manera inmutable por la asignación natural de la Central telefónica (MDF). En la variante **Sin Restricción de Zona**, el gestor accede a un punto de entrada flexibilizado donde la asignación geográfica de la contrata se vuelve modificable.
- **Paso previo en la operación (✅ Entregado):** El Gestor navega a la opción "Registro Obra - Sin Restricción de Zona", selecciona Proyecto y Subproyecto (`HU-FIJ-011`), y posiciona o busca las coordenadas en el visor de mapa GeoJSON (`HU-FIJ-012`).
- **Paso posterior en la operación (✅ Entregado):** Tras confirmar o cambiar libremente la EECC deseada, el gestor completa la formalización, adjunta el expediente de sustento (hasta 40 MB) e inicia la bifurcación de estado de la obra (`HU-FIJ-014`).
- **Premisa de Estado Operativo (✅ Entregado):** Todos los demás controles del formulario (Fase 2026, Proyecto, Subproyecto, Coordenadas WGS84, Bounding Box Perú, Central, Zonal, Jefatura, Nomenclatura del Plan, Empresa Eléctrica, Requiere Cotización y Sustento) mantienen exactamente el mismo comportamiento estricto que el flujo general. El diferenciador crítico es la desinhibición del selector de EECC.

---

## 3. Comportamiento de Pantalla y Matriz de Controles

### 3.1 Comparativa Estructurada de Campos del Formulario

| Campo / Control | Comportamiento en Modo Estándar (Con Restricción) | Comportamiento en Modo Sin Restricción de Zona | Estado Auditoría |
| :--- | :--- | :--- | :---: |
| **Navegación / Ruta** | Registro Obra Fija Estándar. | Opción / Modalidad explícita: "Sin Restricción de Zona". | ✅ **[Dato Entregado]** |
| **Fase** | Inmutable fija en `2026`. | Inmutable fija en `2026`. | ✅ **[Dato Entregado]** |
| **Proyecto / Subproyecto** | Cascada simple con validación de cupo y SLA (`RN-FIJ-038`). | Cascada simple con validación de cupo y SLA (`RN-FIJ-038`). | ✅ **[Dato Entregado]** |
| **Coordenadas X/Y** | WGS84 decimal en mapa interactivo GeoJSON. | WGS84 decimal en mapa interactivo GeoJSON. | ✅ **[Dato Entregado]** |
| **Geocercado Bounding Box** | Lat `[-18.35, -0.038]`, Lon `[-81.33, -68.65]` (`RN-FIJ-035`). | Lat `[-18.35, -0.038]`, Lon `[-81.33, -68.65]` (`RN-FIJ-035`). | ✅ **[Dato Entregado]** |
| **Central / Zonal / Jefatura** | Resueltas automáticamente por proximidad (`RN-FIJ-036`). | Resueltas automáticamente por proximidad (`RN-FIJ-036`). | ✅ **[Dato Entregado]** |
| **Empresa Colaboradora (EECC)** | **Campo BLOQUEADO (Solo lectura)**. Fijado obligatoriamente por la central. | **Selector DESPLEGABLE ACTIVO (Editable)**. Sugiere por defecto la contrata natural de la central pero permite cambio discrecional. | ✅ **[Dato Entregado]** |
| **Exclusión EECC ID 11** | Atributo `disabled="disabled"` en EECC ID 11 (`RN-FIJ-037`). | Atributo `disabled="disabled"` en EECC ID 11 (`RN-FIJ-037`). | ✅ **[Dato Entregado]** |
| **Nomenclatura del Plan** | Autocompleta `"{INDICADOR} - {CENTRAL}"`. | Autocompleta `"{INDICADOR} - {CENTRAL}"`. | ✅ **[Dato Entregado]** |
| **Atributos Formalización** | Empresa Eléctrica, Cotización, Sustento max 40 MB. | Empresa Eléctrica, Cotización, Sustento max 40 MB. | ✅ **[Dato Entregado]** |
| **Código Itemplan** | Correlativo único `26-XXXXXXXXXX`. | Correlativo único `26-XXXXXXXXXX`. | ✅ **[Dato Entregado]** |

### 3.2 Lógica de Interacción del Campo Empresa Colaboradora (EECC)

| Evento de Interfaz | Acción del Sistema | Estado |
| :--- | :--- | :--- |
| **Ubicación del Pin en Mapa** | El mapa detecta la Central más cercana y preselecciona la EECC natural asociada como sugerencia inicial en el selector desplegable. | ✅ **[Dato Entregado]** |
| **Apertura de Dropdown EECC** | Despliega el catálogo de contratistas homologadas activas en el sistema. | ✅ **[Dato Entregado]** |
| **Reasignación Manual de Contrata** | El gestor selecciona una EECC distinta a la sugerida. El formulario acepta la nueva elección sin rechazar por discrepancia territorial. | ✅ **[Dato Entregado]** |
| **Validación de EECC ID 11** | Si el usuario intenta seleccionar la EECC con ID 11 (`NO ASIGNADA`), el control lo impide por estar inhabilitado (`disabled`). | ✅ **[Dato Entregado]** |
| **Verificación de Firmantes EECC** | Revisa que la contrata seleccionada (ya sea la sugerida o la reasignada) cuente con firmantes activos en el padrón de firmantes (`HU-FIJ-010`). | ✅ **[Dato Entregado]** |

---

## 4. Reglas de Negocio Especificas (`01_glosario/reglas_negocio/fija.md`)

- **`RN-FIJ-037` - Asignación, Restricción y Flexibilidad de Empresa Colaboradora (EECC):**
  - *Escenario Con Restricción (Por Defecto):* La EECC asignada al Itemplan queda bloqueada de forma inmutable a la contrata natural de la central telefónica.
  - *Escenario Sin Restricción de Zona:* El formulario habilita el selector desplegable de EECC en modo editable, permitiendo al gestor aceptar la contrata natural sugerida por el mapa o reasignar manualmente cualquier otra EECC activa homologada, manteniendo la inhabilitación obligatoria de la EECC ID 11.

---

## 5. Mensajes de Sistema (`01_glosario/dominios/fija.md`)

- **`MSG-FIJ-037`:** "Atención: Registro en modalidad sin restricción zonal. La Empresa Colaboradora ha sido reasignada manualmente."
- **`MSG-FIJ-037A`:** "Asignación flexible confirmada: Obra asignada a la contratista {eecc_seleccionada} en lugar de la contrata natural {eecc_sugerida}."

---

## 6. Integraciones, Servicios y Auditoría de Brechas (Target REST / OpenAPI)

| Servicio Target | Método REST | Descripción Funcional | Estado |
| :--- | :---: | :--- | :--- |
| `/api/v1/fija/eecc/catalogo-flex` | `GET` | Consulta el catálogo completo de EECCs homologadas para asignación flexible en modalidad sin restricción zonal. | ⚠️ **[FALTA AGREGAR / POR DEFINIR]** |
| `/api/v1/fija/itemplans/validar-permiso-sin-zona` | `POST` | Verifica si el perfil del gestor cuenta con autorización RBAC para registrar en modalidad sin restricción de zona. | ⚠️ **[FALTA AGREGAR / POR DEFINIR]** |

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
Característica: Registro Individual de Itemplan en Modalidad Sin Restricción de Zona

  Escenario: Preselección de contrata natural sugerida al ubicar pin en mapa
    Dado que el gestor ingresa al formulario en modalidad "Sin Restricción de Zona"
    Cuando ubica el marcador en el mapa y el sistema detecta la Central "LIU0-LINCE"
    Entonces el selector desplegable de EECC se inicializa habilitado
    Y muestra por defecto la contrata natural "COBRA" como sugerencia inicial

  Escenario: Reasignación manual discrecional de Empresa Colaboradora
    Dado que el selector desplegable de EECC sugiere la contrata natural "COBRA"
    Cuando el gestor despliega la lista y selecciona la contrata "LITEYCA"
    Entonces el formulario acepta la reasignación sin emitir bloqueos territoriales
    Y notifica la alerta informativa MSG-FIJ-037A

  Escenario: Bloqueo inmutable de EECC ID 11 en asignación flexible
    Dado que el gestor navega por el selector desplegable de EECC en modalidad sin restricción
    Cuando visualiza la opción de la EECC con ID 11 ("NO ASIGNADA")
    Entonces comprueba que dicha opción mantiene el atributo disabled="disabled"
    Y no puede ser seleccionada para la asignación de la obra

  Escenario: Trazabilidad en auditoría de zona para registro flexible
    Dado que el gestor formaliza el registro con una EECC reasignada libremente
    Cuando presiona el botón "Guardar e Iniciar Obra"
    Entonces el sistema registra la transacción en el Log de Obra y en el Log de Zona bajo la clasificación de asignación libre (sin restricción zonal)
    Y emite el código único de Itemplan con la estructura 26-XXXXXXXXXX
```
