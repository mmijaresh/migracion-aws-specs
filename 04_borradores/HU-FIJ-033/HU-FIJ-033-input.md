---
id: HU-FIJ-033
title: "Bandeja de Consulta, Filtrado Multicriterio y Visor de Rechazo de Cotización Individual de Sisegos"
epic: Dominio Fija / Cotizaciones y Gestión de Obra (PO-001)
domain: fija
bounded_context: cotizaciones_oc
antecessor_stories:
  - HU-FIJ-001
  - HU-FIJ-002
successor_stories:
  - HU-FIJ-034
child_drafts:
  - HU-FIJ-034
participants_raci:
  R: Gestor Integratel / EECC
  A: Gestor Integratel (Perfil 92)
  C: Gestor Quiebres (Perfil 102)
  I: Orquestador Target HubLean
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-013
  - RN-FIJ-026
status: Draft
priority: High
parent_epic: PO-001
master_flow: FLUJO-FIJ-MAESTRO-SISEGOS
parent_flow: "FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL"
---

# [INPUT BRIEF AVANZADO] HU-FIJ-033: Bandeja de Consulta, Filtrado Multicriterio y Visor de Rechazo de Cotización Individual de Sisegos

> **Estado del Documento:** Borrador Funcional - Ingestado y Auditado  
> **Dominio Piloto:** `fija` (Red Fija / Plan Obra 2.0 / HubLean)  
> **Fecha de Ingesta:** 2026-09-17  
> **Macro-Proceso:** Plan Obra 2.0 -> Despliegue -> Cotización de Sisegos -> Bandeja Cotización Individual (`getBandejaCotizacionIndividual`)  
> **Flujo Maestro:** [`maestro_sisegos.md`](../../02_contexto/flujos/fija/maestro_sisegos.md) (`FLUJO-FIJ-MAESTRO-SISEGOS`)  
> **Flujo Atómico Asociado:** [`sisegos-consultar_cotizacion.md`](../../02_contexto/flujos/fija/sisegos-consultar_cotizacion.md) (`FL-FIJ-RT-GETCONSULTACOTIZACIONIND`)  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información confirmada en la transcripción de audio, capturas de pantalla e insumos del sistema Plan Obra 2.0.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Parámetros y contratos REST/OpenAPI target pendientes de definición técnica por Arquitectura.  

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-033` ✅ **[Dato Entregado]**
- **Título de la Historia:** Bandeja de Consulta, Filtrado Multicriterio y Visor de Rechazo de Cotización Individual de Sisegos ✅ **[Dato Entregado]**
- **Sistema Origen (Legacy):** Plan Obra 2.0 / HubLean / Web SMART ✅ **[Dato Entregado]**
- **Módulo Funcional:** Módulos -> Despliegue -> Cotización de Sisegos -> Bandeja Cotización Individual (`getBandejaCotizacionIndividual`) ✅ **[Dato Entregado]**
- **Rol de Usuario (Como):** Gestor Integratel / Empresa Colaboradora (EECC) / Gestor de Quiebres ✅ **[Dato Entregado]**
- **Acción / Necesidad (Quiero):** Consultar y filtrar el universo de cotizaciones individuales de Sisegos mediante selectores multicriterio (`SUB PROYECTO`, `SITUACIÓN`, `EECC`, `JEFATURA`, `STATUS BANDEJA CONFIRMACIÓN`, `Sisego`, `Cotizacion`), visualizar la grilla DataTable con indicadores operacionales y acceder al modal informativo de "RECHAZADO" (al dar clic en el ícono de portapapeles) o derivar al formulario de cotización individual (al presionar el ícono "Lapicito"). ✅ **[Dato Entregado]**
- **Valor / Beneficio (Para):** Auditar el estado de las cotizaciones B2B, auditar los motivos de rechazo dictaminados por Jefatura y permitir el ingreso fluido hacia el formulario de cotización (`HU-FIJ-034`). ✅ **[Dato Entregado]**

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  La Bandeja de Cotización Individual centraliza las solicitudes comerciales de conectividad Sisegos enviadas desde Web SMART. El usuario supervisa el catálogo de obras ordenadas por provincia/jefatura (Arequipa, Ayacucho, Cajamarca, Trujillo, Lima, etc.) y filtra por estado operativo (`PDT COTIZACIÓN`, `PDT APROBACION`, `PDT CONFIRMACION`). La tabla expone las valorizaciones de Mano de Obra (`COSTO MO`) y Materiales (`COSTO MAT`), permitiendo consultar observaciones de rechazo dictaminadas por la jefatura.

- **Paso previo en la operación (✅ Entregado):**  
  El usuario ingresa al sistema Plan Obra 2.0 / HubLean y selecciona en el menú: `Plan Obras` -> `Módulos` -> `Despliegue` -> `Cotización de Sisegos` -> `Bandeja Cotización Individual`.

- **Paso posterior en la operación (✅ Entregado):**  
  - Al presionar el ícono de **Portapapeles** (`btnVerRechazo`), el sistema despliega el modal flotante **RECHAZADO** con el detalle de la observación.
  - Al presionar el ícono **Lapicito** (`btnEditarCotizacion`), el sistema redirige al Formulario de Registro y Envío de Cotización Individual ([`HU-FIJ-034`](../HU-FIJ-034/HU-FIJ-034-input.md)).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Filtros Principales de Cabecera (`getBandejaCotizacionIndividual`)

| Campo en Pantalla | Tipo de Control UI | ¿Obligatorio? | Comportamiento y Reglas Funcionales | Estado / Auditoría |
| :--- | :--- | :---: | :--- | :---: |
| `SUB PROYECTO` | Select Dropdown | No | Filtra por tipología de subproyecto (`EMPRESA`, `NEGOCIO`, `MAYORISTA`). | ✅ **[Entregado]** |
| `SITUACIÓN` | Select Dropdown | No | Filtra por estado de cotización (`PDT COTIZACIÓN`, `PDT APROBACIÓN`, `PDT CONFIRMACIÓN`). | ✅ **[Entregado]** |
| `EECC` | Select Dropdown | No | Filtra por Empresa Colaboradora asignada (`COBRA`, `DOMINION`, etc.). | ✅ **[Entregado]** |
| `JEFATURA` | Select Dropdown | No | Filtra por jefatura territorial (`LIMA`, `AREQUIPA`, `TRUJILLO`, `AYACUCHO`, `CAJAMARCA`). | ✅ **[Entregado]** |
| `STATUS BANDEJA CONFIRMACIÓN` | Select Dropdown | No | Filtra por el dictamen de confirmación (`Sisego`, `Cotizacion`). | ✅ **[Entregado]** |
| `Buscar registros...` | Input Text Live Search | No | Filtrado dinámico por texto en tiempo real sobre la tabla. | ✅ **[Entregado]** |
| Botón `CONSULTAR` | Botón Acción (`#btnConsultar`) | Sí | Ejecuta la petición AJAX y renderiza los resultados en el DataTable. | ✅ **[Entregado]** |

### 3.2 Tabla Principal de Cotizaciones Individuales

| Columna en Tabla | Tipo de Dato | Comportamiento y Reglas Funcionales | Estado / Auditoría |
| :--- | :--- | :--- | :---: |
| `ACCIÓN` | Acción Visual / Íconos | Expose 2 íconos operativos:<br>1. **Ícono Portapapeles:** Abre el modal de Rechazo (si la cotización fue rechazada).<br>2. **Ícono Lapicito:** Deriva al formulario de registro de cotización (`HU-FIJ-034`). | ✅ **[Entregado]** |
| `CÓDIGO` | Text / Link (`CL-XXXXXX`) | Código de Carta de Liquidación de la obra Sisego. | ✅ **[Entregado]** |
| `SUBPROYECTO` | Text | Subproyecto asociado (`EMPRESAS`, `NEGOCIO`, `MAYORISTA`). | ✅ **[Entregado]** |
| `SISEGO` | Text | Identificador del requerimiento comercial Sisego (ej. `2025-05-359071`). | ✅ **[Entregado]** |
| `EECC` | Text | Empresa Colaboradora adjudicada. | ✅ **[Entregado]** |
| `MDF` | Text | Código de Central / MDF (`MOU1`, `SAN BORJA`, `SBU0`, `ARLJ`). | ✅ **[Entregado]** |
| `DISTRITO` | Text | Distrito geográfico de la obra. | ✅ **[Entregado]** |
| `JEFATURA` | Text | Jefatura zonal responsable. | ✅ **[Entregado]** |
| `TIPO SISEGO` | Text | Clasificación del servicio (`RESPALDO`, `PRINCIPAL`, `DIRECTO`). | ✅ **[Entregado]** |
| `COSTO MAT` | Moneda (S/.) | Costo acumulado de materiales cotizados. | ✅ **[Entregado]** |
| `COSTO MO` | Moneda (S/.) | Costo acumulado de mano de obra cotizado. | ✅ **[Entregado]** |
| `CLASIFICACIÓN` | Text | Clasificación del estudio (ej. `Estudio Especial Gris`). | ✅ **[Entregado]** |
| `FECHA CREACION` | Timestamp | Fecha y hora de alta de la cotización en el sistema. | ✅ **[Entregado]** |
| `BANDEJA` | Text | Bandeja operacional actual (`BANDEJA EECC`, `BANDEJA INTEGRATEL`). | ✅ **[Entregado]** |
| `BAND. CONFIRMACIÓN` | Text | Estado en la bandeja de confirmación (`VALIDADO`, `RECHAZADO`). | ✅ **[Entregado]** |
| `FECHA ENVIO COTIZACIÓN` | Timestamp | Fecha en que la EECC envió la propuesta. | ✅ **[Entregado]** |
| `USUARIO ENVIO COTIZACIÓN`| Text | Nombre del usuario que registró el envío de cotización. | ✅ **[Entregado]** |
| `ESTADO` | Tag Estado | Estatus del requerimiento (`PDT COTIZACIÓN`, `COTIZADO`). | ✅ **[Entregado]** |
| `PAQ` | Flag (`SI` / `NO`) | Indica si la cotización corresponde a un preciario paquetizado. | ✅ **[Entregado]** |

### 3.3 Modal Informativo "RECHAZADO" (Visor de Observaciones de Jefatura)

| Campo en Modal | Tipo de Control UI | Descripción y Reglas de Negocio | Estado / Auditoría |
| :--- | :--- | :--- | :---: |
| `USUARIO` | Text Readonly | Nombre del usuario/jefe que emitió el rechazo (ej. `ANTONIO ROMANI`). | ✅ **[Entregado]** |
| `FECHA` | Timestamp Readonly | Fecha y hora exacta de registro del rechazo (ej. `2025-11-21 08:45:32`). | ✅ **[Entregado]** |
| `OBSERVACIÓN` | Textarea Readonly | Texto detallado de la causal de rechazo (ej. `CARGAR EL PERFIL`). | ✅ **[Entregado]** |
| Botón `Cerrar` | Botón Acción | Cierra la ventana modal flotante. | ✅ **[Entregado]** |

---

## 4. Reglas de Negocio Aplicables

- **`RN-GLO-001`**: Autenticación Bearer JWT y control de sesión activa.
- **`RN-GLO-002`**: Permisos RBAC con scopes de consulta sobre la bandeja de cotizaciones.
- **`RN-FIJ-001`**: Inmutabilidad de cotizaciones en estado `TERMINADO` o `CERTIFICADO`.
- **`RN-FIJ-002`**: Auditoría de consulta y exportación de registros de cotización.
- **`RN-FIJ-013`**: Vinculación obligatoria del Código CL en las cotizaciones individuales.
- **`RN-FIJ-026`**: Visibilidad del estatus de confirmación de Jefatura (`VALIDADO` / `RECHAZADO`).

---

## 5. Mensajería del Sistema

- **`MSG-FIJ-001`**: *"No se encontraron registros de cotización para los filtros seleccionados."*
- **`MSG-FIJ-002`**: *"Cargando cotizaciones individuales de Sisegos..."*

---

## 6. Referencias Visuales y Auditoría de Brechas

- **Evidencias Visuales:** Captura de grilla `Cotización Individual` y modal `RECHAZADO` en `assets/`.
- **Auditoría de Brechas:**
  - ✅ **[Dato Entregado]:** Grilla DataTable con 19 columnas, filtros de cabecera y modal de observaciones de rechazo.
  - ⚠️ **[POR DEFINIR]:** Endpoint OpenAPI target para la consulta paginada (`GET /api/v1/fija/sisegos/cotizaciones`).

---

## 7. Criterios de Aceptación BDD (Gherkin)

```gherkin
@smoke @happy_path
Escenario: Consulta exitosa de cotizaciones pendientes de cotización
  Dado que el Gestor Integratel accede a la Bandeja de Cotización Individual de Sisegos
  Cuando selecciona el Subproyecto "EMPRESAS" y la Situación "PDT COTIZACIÓN" y presiona "CONSULTAR"
  Entonces el sistema consulta las cotizaciones registradas
  Y muestra la grilla DataTable con los registros correspondientes y sus valorizaciones en soles S/.

@negative
Escenario: Visualización de observaciones en cotización rechazada
  Dado que una cotización posee estatus de confirmación "RECHAZADO"
  Cuando el usuario presiona el ícono de Portapapeles en la fila de la cotización
  Entonces el sistema despliega el modal "RECHAZADO" mostrando el Usuario, Fecha y la Observación del rechazo

@validation
Escenario: Derivación al formulario de cotización individual al presionar el lapicito
  Dado que el usuario visualiza la bandeja de cotización
  Cuando hace clic en el ícono de "Lapicito" en un registro en estado "PDT COTIZACIÓN"
  Entonces el sistema redirige al usuario hacia el Formulario de Cotización Individual (HU-FIJ-034)
```
