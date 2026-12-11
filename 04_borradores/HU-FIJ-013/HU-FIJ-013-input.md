---
id: HU-FIJ-013
title: "Interfaz de Captura de Registro Itemplan Fija: Cascada Reactiva Territorial, Gobernanza de EECC y Nomenclatura del Plan"
epic: Dominio Fija / Gestion de Obras (PO-001)
domain: fija
parent_flow: "FL-FIJ-RT-CONSULTA-OBRAS"
bounded_context: gestion_obras
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
  - HU-FIJ-004
  - HU-FIJ-010
  - HU-FIJ-011
  - HU-FIJ-012
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-036
  - RN-FIJ-037
status: Draft
priority: Critical
parent_epic: PO-001
sibling_stories:
  - HU-FIJ-011
  - HU-FIJ-012
  - HU-FIJ-014
---

# [INPUT BRIEF AVANZADO] HU-FIJ-013: Cascada Reactiva Territorial, Gobernanza de EECC y Nomenclatura del Plan

> **Estado del Documento:** Borrador Funcional - Auditado  
> **Dominio:** `fija` (Red Fija / Plan Obra 2.0 / HubLean)  
> **Fecha de Ingesta:** 2026-09-14  
> **Macro-Proceso:** `PO-001` Plan Obra 2.0 / Despliegue Fija -> Gestion Integratel -> Registro de Itemplan  
> **Flujo de Proceso Asociado:** `02_contexto/flujos/fija/registro_individual_itemplan.md`  
> **Leyenda de Auditoria:**  
> - ✅ **[Dato Entregado]:** Comportamiento confirmado desde analisis del sistema legacy.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Contrato REST/OpenAPI target pendiente de definicion tecnica.  

---

## 1. Identificacion del Requerimiento

- **Codigo / ID de Historia:** `HU-FIJ-013` ✅ **[Dato Entregado]**
- **Titulo:** Cascada Reactiva Territorial, Gobernanza de EECC y Nomenclatura del Plan ✅ **[Dato Entregado]**
- **Sistema Origen:** Plan Obra 2.0 / HubLean ✅ **[Dato Entregado]**
- **Modulo Funcional:** HubLean -> Gestion Integratel -> Registro Obra -> Seccion Territorial y Asignacion de Contrata ✅ **[Dato Entregado]**
- **Rol de Usuario (Como):** Gestor Integratel / Gestor de Obra / Gestor OO.PP ✅ **[Dato Entregado]**
- **Accion / Necesidad (Quiero):** Obtener automaticamente la Zonal, Jefatura territorial y Empresa Colaboradora (EECC) predeterminada al seleccionar o detectar la Central telefonica, disponer del filtrado reactivo de contratas segun el modo zonal y generar el Nombre del Plan estandarizado mediante la regla de combinacion de Indicador y Central ✅ **[Dato Entregado]**
- **Valor / Beneficio (Para):** Garantizar la correcta asignacion territorial y tarifaria de la obra, hacer cumplir la gobernanza corporativa de empresas colaboradoras prohibiendo asignaciones no autorizadas y estandarizar la nomenclatura corporativa del plan de obra ✅ **[Dato Entregado]**

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual (✅ Entregado):** Tras la captura de coordenadas WGS84 y la deteccion espacial de la Central telefonica (MDF) mas cercana (`HU-FIJ-012`), el formulario debe ejecutar la resolucion territorial en cascada. La central determina sin ambiguedad la Zonal administrativa, la Jefatura de campo y la Empresa Colaboradora (EECC) titular asignada a dicha zona.
- **Paso previo en la operacion (✅ Entregado):** Confirmacion o ajuste manual de la Central telefonica (MDF) en el componente de mapa/selector de central (`HU-FIJ-012`).
- **Paso posterior en la operacion (✅ Entregado):** Completado el bloque territorial y de contrata, el gestor procede a ingresar la formalizacion de obra, adjuntar sustentos (40 MB) e iniciar la bifurcacion de estados de obra (`HU-FIJ-014`).
- **Premisa de Estado Operativo (✅ Entregado):** La cascada Central -> Zonal -> Jefatura es inmutable y deterministica. Ningun usuario puede alterar manualmente la Zonal o Jefatura de una Central telefonica asignada. La gobernanza de EECC restringe o bloquea la seleccion de contratistas segun el valor del flag de zona restringida (`zona`).

---

## 3. Comportamiento de Pantalla y Matriz de Controles

### 3.1 Cascada Deterministica Central -> Zonal y Jefatura (`RN-FIJ-036`)

| Control / Campo | Tipo | Obligatorio | Comportamiento Funcional | Estado |
| :--- | :--- | :---: | :--- | :--- |
| **Central (MDF)** | Selector / Evento reactivo | **Si** | Al confirmarse la Central (ya sea por autoseleccion espacial o por seleccion manual del gestor), el sistema dispara el evento `getHTMLChoiceZonal`. Consulta la relacion Central-Zonal y retorna unívocamente la Zonal y Jefatura. | ✅ **[Dato Entregado]** |
| **Zonal** | Campo de texto de solo lectura | **Si** | Muestra el nombre de la Zonal asignada a la Central (ej. `LIMA`, `AREQUIPA`, `TRUJILLO`, `CHICLAYO`). No es modificable manualmente por el gestor. | ✅ **[Dato Entregado]** |
| **Jefatura Territorial** | Campo oculto de sistema | **Si** | Determinado automaticamente por el sistema a partir de la Zonal asignada: si la Zonal es `LIMA` asigna ID `1`; si la Zonal pertenece a regiones asigna ID `2` (`PROVINCIA`). Este valor es clave para el calculo de baremos y costeo de mano de obra en fases posteriores. | ✅ **[Dato Entregado]** |

### 3.2 Gobernanza y Restriccion de EECC (`RN-FIJ-037`)

| Control / Campo | Tipo | Obligatorio | Comportamiento Funcional | Estado |
| :--- | :--- | :---: | :--- | :--- |
| **Empresa Colaboradora (EECC)** | Selector desplegable (Dropdown) | **Si** | Carga el catalogo de empresas colaboradoras asociadas a la Central y al Subproyecto seleccionado. Al cargar la Central, preselecciona de forma automatica la EECC natural/titular asignada a la zona. | ✅ **[Dato Entregado]** |
| **Modo Estandar (`zona = false`)** | Logica de filtrado | -- | Cuando el flag `zona` del subproyecto es `false` (comportamiento por defecto), se cargan todas las EECC activas asociadas a la central, pero el sistema aplica obligatoriamente el atributo `disabled="disabled"` al item de la EECC con ID 11 (`NO ASIGNADA` / `RESTRIGIDA`). El gestor no puede seleccionar dicha contrata. | ✅ **[Dato Entregado]** |
| **Modo Zona Restringida (`zona = true`)** | Logica de filtrado | -- | Cuando el flag `zona` del subproyecto es `true`, el sistema ejecuta un filtro estricto y despliega **unicamente** aquellas contratistas clasificadas como no zonales sin asignacion geografica fija (contratas nacionales o especializadas). Despliega el aviso `MSG-FIJ-037`: "Atencion: Subproyecto en modo zona restringida. Se listan unicamente Empresas Colaboradoras nacionales no zonales." | ✅ **[Dato Entregado]** |
| **Padron de Firmantes EECC** | Verificacion de contexto | -- | La EECC seleccionada debe contar con firmantes activos registrados en el padron de contratistas (`HU-FIJ-010`). Si la EECC no registra firmantes activos, se notifica advertencia al gestor antes de continuar. | ✅ **[Dato Entregado]** |

### 3.3 Nomenclatura Reactiva del Plan de Obra

| Control / Campo | Tipo | Obligatorio | Comportamiento Funcional | Estado |
| :--- | :--- | :---: | :--- | :--- |
| **Indicador (Codigo de Sitio)** | Campo de entrada de texto | **Si** | Permite ingresar el identificador unico de sitio, nodo o referencia local (ej. `5655`, `PE-MIG-102`). Acepta caracteres alfanumericos y guiones. Dispara la actualizacion reactiva del Nombre del Plan. | ✅ **[Dato Entregado]** |
| **Nombre del Plan** | Campo de texto editable autocompletado | **Si** | Se autocompleta automaticamente concatenando los valores bajo la formula: `"{INDICADOR} - {CENTRAL}"` (ejemplo: si Indicador es `5655` y Central es `LIU0-LINCE`, el nombre autogenerado es `5655 - LIU0-LINCE`). | ✅ **[Dato Entregado]** |
| **Edicion de Nombre del Plan** | Permiso de edicion | No | El gestor puede complementar o editar manualmente la cadena autogenerada si se requiere agregar sufijos descriptivos o detalles especificos de la intervencion (ej. `5655 - LIU0-LINCE - AMPLIACION CABECERA`). | ✅ **[Dato Entregado]** |

---

## 4. Reglas de Negocio Especificas (`01_glosario/reglas_negocio/fija.md`)

- **`RN-FIJ-036` - Cascada Deterministica Central -> Zonal y Jefatura:** Toda Central telefonica (MDF) tiene asignada de forma inmutable una Zonal administrativa y una Jefatura territorial (`LIMA` = ID 1, `PROVINCIA` = ID 2). La seleccion de Central impone obligatoriamente y en modo solo lectura dichos valores.
- **`RN-FIJ-037` - Gobernanza y Restriccion de Empresa Colaboradora (EECC):** La seleccion de EECC esta gobernada por la central y el atributo de zona del subproyecto. En modo estandar (`zona = false`), la EECC ID 11 se deshabilita mandatoriamente. En modo zona restringida (`zona = true`), solo se despliegan contratas nacionales no zonales.

---

## 5. Mensajes de Sistema (`01_glosario/dominios/fija.md`)

- **`MSG-FIJ-036`:** "Cascada territorial actualizada: Central {central} asignada a Zonal {zonal} y Jefatura {jefatura}."
- **`MSG-FIJ-037`:** "Atencion: Subproyecto en modo zona restringida. Se listan unicamente Empresas Colaboradoras nacionales no zonales."

---

## 6. Integraciones y Servicios (Target REST / OpenAPI)

| Servicio Target | Metodo REST | Descripcion Funcional | Estado |
| :--- | :---: | :--- | :--- |
| `/api/v1/fija/ubicaciones/centrales/{idCentral}/zonal` | `GET` | Obtiene la Zonal y Jefatura territorial correspondientes a la Central telefónica. | ⚠️ **[FALTA AGREGAR / POR DEFINIR]** |
| `/api/v1/fija/eecc/disponibles` | `GET` | Consulta el listado de EECC autorizadas por Central, Subproyecto y Flag de Zona Restringida. | ⚠️ **[FALTA AGREGAR / POR DEFINIR]** |

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_fija @registro_itemplan_fija
Característica: Cascada Reactiva Territorial y Gobernanza de EECC en Registro Itemplan Fija

  @smoke @happy_path
  Escenario: Resolución automática de Zonal y Jefatura al seleccionar Central
    Dado que el gestor ha seleccionado la Central "LINCE"
    Cuando el sistema procesa la cascada territorial determinística
    Entonces el campo Zonal se establece en modo solo lectura con el valor "LIMA"
    Y la Jefatura territorial se asigna internamente como "LIMA"

  @validation @negative
  Escenario: Deshabilitación mandatoria de EECC restringida en modo estándar
    Dado que el registro se realiza bajo el modo estándar de asignación zonal
    Cuando el gestor despliega el selector de Empresa Colaboradora (EECC)
    Entonces la lista muestra la contrata natural sugerida
    Y la Empresa Colaboradora inhabilitada operativa se presenta deshabilitada sin opción de selección

  @happy_path
  Escenario: Generación reactiva de Nombre del Plan al ingresar Indicador
    Dado que la Central seleccionada es "LINCE"
    Cuando el gestor ingresa el código "5655" en el campo Indicador
    Entonces el campo Nombre del Plan se autocompleta con "5655 - LINCE"
    Y permite la edición manual complementaria por parte del gestor
```
