---
flow_id: FLUJO-FIJ-REGISTRO-INDIVIDUAL
name: "Flujo Oficial de Registro Individual de Itemplan (Red Fija)"
domain: fija
application: Plan Obra 2.0 / HubLean
version: 1.0.0
status: APROBADO
participants:
  - Gestor Integratel
  - HubLean (Sistema Orquestador)
  - Administrador del Sistema (Kill-Switch)
  - GETEC / RPA / SAP ERP
applicable_business_rules:
  - RN-GLO-002
  - RN-GLO-006
  - RN-FIJ-001
  - RN-FIJ-010
  - RN-FIJ-011
  - RN-FIJ-012
  - RN-FIJ-013
  - RN-FIJ-014
  - RN-FIJ-015
  - RN-FIJ-016
  - RN-FIJ-018
  - RN-FIJ-023
  - RN-FIJ-025
  - RN-FIJ-034
  - RN-FIJ-035
  - RN-FIJ-036
  - RN-FIJ-037
  - RN-FIJ-038
related_stories:
  - HU-FIJ-011
  - HU-FIJ-012
  - HU-FIJ-013
  - HU-FIJ-014
  - HU-FIJ-015
---

# Flujo Oficial de Registro Individual de Itemplan (Red Fija)

> **Identificador del Flujo:** `FLUJO-FIJ-REGISTRO-INDIVIDUAL`
> **Dominio de Negocio:** `fija` (Red Fija)
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`
> **Historia de Usuario Asociada:** `HU-FIJ-011` / `HU-FIJ-015`
> **Fuente de Verdad:** Módulo de Registro Obra (Plan Obra 2.0 / HubLean)

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Definir el flujo integral del proceso de **Alta Individual de Itemplan** en el dominio de Red Fija, cubriendo el ciclo completo desde la validación de acceso y carga del formulario maestro, hasta la creación transaccional del Itemplan, la generación automática de Posiciones de Orden (POs) y Solicitudes de Creación de OC, y el registro de auditoría dual (log de obra + log de zona). El flujo abarca las 8 tipologías de obra del dominio Fija (Planta Externa, Planta Interna, Rutas, Sisegos, Emergencias, Mayorista, Cableado de Edificios y Obra Pública), e integra la **arquitectura de doble modalidad operativa de asignación de contratista**:

- **Modalidad A (Estándar - Con Restricción Zonal / `HU-FIJ-011` / `HU-FIJ-013`):** El campo Empresa Colaboradora (EECC) queda inmutablemente bloqueado en modo solo lectura, fijado por la asignación natural de la Central telefónica (MDF).
- **Modalidad B (Flexibilidad - Sin Restricción de Zona / `HU-FIJ-015`):** El campo Empresa Colaboradora se habilita como un selector desplegable editable (dropdown), mostrando por defecto la contrata natural sugerida pero facultando al gestor para reasignar la obra libremente a cualquier contrata homologada activa para balanceo de carga o proyectos especiales.

### 1.2 Alcance
Aplica a los equipos de **Gestión de Red de Integratel** (Gestor Integratel) que necesiten registrar una nueva obra individual en la plataforma HubLean bajo cualquiera de las dos modalidades oficiales. Involucra las plataformas **HubLean** (orquestador), **Site Inventory** (catálogo de centrales y coordenadas), **SAP ERP / RPA** (generación de POs y OC) y la herramienta de **GeoJSON / Google Maps** para selección cartográfica.

---

## 2. Diagrama de Proceso Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_gestor ["Actor: Gestor Integratel"]
        start_node(["🟢 Inicio: Accede a Registro Obra Fija"])
        act_form["📋 Formulario de Registro Individual"]
        act_sel_proyecto["🔽 Selección de Proyecto\n(Filtrado por gerencias elegibles RN-FIJ-034)"]
        act_sel_subproy["🔽 Selección de Subproyecto\n(Dependiente del proyecto seleccionado)"]
        act_coordenadas["📍 Ingreso o Selección de Coordenadas\n(Entrada manual o pin en mapa GeoJSON)"]
        act_sel_central["🏢 Selección de Central (MDF)\n(Manual o por proximidad geográfica)"]
        act_fecha["📅 Selección Fecha de Inicio\n(Dispara cálculo Fecha Prevista RN-FIJ-038)"]
        act_adjunto["📎 Carga de Archivo de Cotización\n(Opcional o Requerido según tipología)"]
        act_submit["✅ Confirmar y Guardar Registro"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        val_rbac{"🔐 Validación RBAC / JWT\n(RN-GLO-002)"}
        val_maint{"❓ Módulo en Modo Mantenimiento?\n(RN-FIJ-034)"}
        blk_maint["🔴 Bloqueo Módulo: MSG-FIJ-034"]
        proc_catalogos["⚙️ Carga Catálogos Iniciales:\nProyectos elegibles, Centrales,\nEmpresas Eléctricas, Fases, GeoJSON"]
        proc_cascade_sp["⚙️ Cascada: Proyecto → Subproyectos activos"]
        proc_factor["⚙️ Factor de Medición dinámico (RN-FIJ-036):\nRutas / Líneas / Cotizaciones / Sin Factor"]
        proc_cascade_cen["⚙️ Cascada Central → Zonal + Jefatura\n(RN-FIJ-036: Determinística, Jefatura oculta)"]
        val_modo_zona{"❓ Modalidad Sin Restricción de Zona?\n(RN-FIJ-037 / HU-FIJ-015)"}
        proc_eecc_fixed["🔒 EECC Campo Fijo Bloqueado\n(Fijado inmutablemente por la Central)"]
        proc_eecc_flex["🔓 EECC Selector Desplegable Editable\n(Sugerencia inicial + Reasignación libre)"]
        val_eecc{"❓ Modo Zona Restringida?\n(RN-FIJ-037)"}
        proc_eecc_std["⚙️ Lista EECCs activas\n(EECC ID 11: deshabilitada RN-FIJ-037)"]
        proc_eecc_noz["⚙️ Lista EECCs no zonales"]
        proc_sla_date["⚙️ Fecha Prevista = Fecha Inicio + SLA días\n(RN-FIJ-038, MSG-FIJ-038B)"]
        val_cupo{"❓ Cupo disponible en fase activa?\n(RN-FIJ-023 preventivo)"}
        blk_cupo["🔴 Botón Guardar bloqueado en frontend\nMSG-FIJ-038A (Cupo preventivo agotado)"]
        val_geo{"❓ Coordenadas dentro\nde Bounding Box Perú?\n(RN-FIJ-035)"}
        blk_geo["🔴 Rechazo: MSG-FIJ-035\n(Fuera territorio Perú)"]
        val_tipo{"❓ Bifurcación por Tipología de Obra"}
        proc_estado_init["⚙️ Estado Inicial Variable (RN-FIJ-038):\nPRE-REGISTRO / PRE-DISEÑO / EN OBRA"]
        proc_trans["🔒 Transacción DB:\nCorrelativo Itemplan + Inserción +\nAdjunto cotización + Commit"]
        proc_po_capex["⚙️ Genera PO MAT + PO MO\ny Solicitud OC CAPEX"]
        proc_po_opex["⚙️ Genera PO MO\ny Solicitud OC OPEX / DSLAM / B2B"]
        proc_po_cv["⚙️ Genera PO Cotización\ny Solicitud Creación CV"]
        proc_auditoria["📝 Auditoría Dual:\nLog Itemplan (RN-FIJ-025)\n+ Log Zona (RN-FIJ-037)"]
        proc_ok["✅ Itemplan creado: {correlativo}"]
    end

    subgraph sub_bifurcaciones ["Bifurcaciones por Tipología"]
        tip_pext["🏗️ PEXT: Estado PRE-REGISTRO\nDiseño → Licencias → VR → Obra\n(RN-FIJ-010)"]
        tip_pin["🏢 PIN: Estado PRE-DISEÑO\nSin licencias municipales\n(RN-FIJ-011)"]
        tip_rutas["🛣️ RUTAS: Exige Cantidad Rutas\nMO 23109-6 + 12 materiales auto → PDT. OC\n(RN-FIJ-012)"]
        tip_sisegos["📡 SISEGOS: JSON desde Web SMART\nCódigo CL + SIROPE 3 y 4\n(RN-FIJ-013)"]
        tip_emer["🚨 EMERGENCIAS: VR Express sin OC\nEN OBRA inmediato, OC ex-post\n(RN-FIJ-014)"]
        tip_mayor["🏭 MAYORISTA: Exige PEP/Combinatoria + Grafo\n(RN-FIJ-015)"]
        tip_edif["🏬 EDIFICIOS: Carga masiva CV\n+ Partidas 10001-3 / DC\n(RN-FIJ-016)"]
        tip_oopp["🏛️ OBRA PUBLICA: Hijo vinculado a Madre\nMadre: diseño 11000-0/11001-9/11002-7\n(RN-FIJ-018)"]
    end

    start_node --> val_rbac
    val_rbac -->|"Sin Permiso"| end_denied(["🔴 Acceso denegado"])
    val_rbac -->|"Autenticado"| val_maint
    val_maint -->|"Activo"| blk_maint
    val_maint -->|"Inactivo"| proc_catalogos
    proc_catalogos --> act_form
    act_form --> act_sel_proyecto
    act_sel_proyecto --> proc_cascade_sp
    proc_cascade_sp --> act_sel_subproy
    act_sel_subproy --> proc_factor
    proc_factor --> val_cupo
    val_cupo -->|"Sin Cupo"| blk_cupo
    val_cupo -->|"Cupo OK"| act_coordenadas
    act_coordenadas --> act_sel_central
    act_sel_central --> proc_cascade_cen
    proc_cascade_cen --> val_modo_zona
    val_modo_zona -->|"SÍ (Sin Restricción)"| proc_eecc_flex
    val_modo_zona -->|"NO (Con Restricción)"| proc_eecc_fixed
    proc_eecc_flex --> val_eecc
    proc_eecc_fixed --> val_eecc
    val_eecc -->|"Zona Restringida"| proc_eecc_noz
    val_eecc -->|"Modo Estándar"| proc_eecc_std
    proc_eecc_noz --> act_fecha
    proc_eecc_std --> act_fecha
    proc_eecc_std --> act_fecha
    act_fecha --> proc_sla_date
    proc_sla_date --> act_adjunto
    act_adjunto --> act_submit
    act_submit --> val_geo
    val_geo -->|"Fuera Perú"| blk_geo
    val_geo -->|"Válidas"| val_tipo
    val_tipo -->|"PEXT"| tip_pext
    val_tipo -->|"PIN"| tip_pin
    val_tipo -->|"Rutas"| tip_rutas
    val_tipo -->|"Sisegos"| tip_sisegos
    val_tipo -->|"Emergencias"| tip_emer
    val_tipo -->|"Mayorista"| tip_mayor
    val_tipo -->|"Edificios"| tip_edif
    val_tipo -->|"Obra Pública"| tip_oopp
    tip_pext --> proc_estado_init
    tip_pin --> proc_estado_init
    tip_rutas --> proc_estado_init
    tip_sisegos --> proc_estado_init
    tip_emer --> proc_estado_init
    tip_mayor --> proc_estado_init
    tip_edif --> proc_estado_init
    tip_oopp --> proc_estado_init
    proc_estado_init --> proc_trans
    proc_trans --> proc_po_capex
    proc_trans --> proc_po_opex
    proc_trans --> proc_po_cv
    proc_po_capex --> proc_auditoria
    proc_po_opex --> proc_auditoria
    proc_po_cv --> proc_auditoria
    proc_auditoria --> proc_ok
    proc_ok --> end_ok(["🔴 Fin: Itemplan Registrado"])
```

---

## 3. Descripción de las 8 Fases del Proceso

### Fase 1: Acceso y Validaciones Previas
- **RBAC (`RN-GLO-002`):** Solo usuarios con sesión activa y rol autorizado (`GESTOR`, `GESTOR DE OBRA`, `GESTOR OO.PP`) acceden al módulo de registro.
- **Kill-Switch de Modo Mantenimiento (`RN-FIJ-034`):** El interceptor de backend consulta la bandera de modo mantenimiento del módulo en la configuración del sistema. Si está activa, bloquea la interfaz con `MSG-FIJ-034` y rechaza todas las peticiones de creación sin excepción.

### Fase 2: Carga del Formulario con Catálogos Iniciales
- **Proyectos elegibles (`RN-FIJ-034`):** Solo proyectos activos con subproyectos paquetizados de Planta Externa. Las gerencias no elegibles configuradas en el sistema se excluyen del selector.
- **Centrales Paquetizadas:** Catálogo completo de MDFs disponibles para el módulo paquetizado.
- **Empresas Eléctricas:** Catálogo de empresas de suministro eléctrico zonal.
- **Fases:** Catálogo de fases operativas (años históricos + año activo).
- **GeoJSON de Coordenadas:** Estructura geográfica para el visor interactivo de Google Maps.

### Fase 3: Interacción Reactiva del Formulario
- **Cascada Proyecto → Subproyecto:** Al seleccionar un proyecto, se actualiza dinámicamente el selector de subproyectos mostrando únicamente subproyectos activos paquetizados del proyecto elegido.
- **Factor de Medición Dinámico (`RN-FIJ-036`):** Al seleccionar el subproyecto, se determina el factor de medición configurado:
  - `Factor Rutas`: Muestra campo `Cantidad de Rutas` (requerido).
  - `Factor Líneas`: Muestra campo `Cantidad de Líneas` (requerido para DSLAM).
  - `Factor Cotizaciones B2B`: Muestra campo `Cantidad de Cotizaciones` (requerido).
  - `Sin Factor de Medición (99)`: No muestra campos adicionales; flujo estándar.
  - También determina la visibilidad de controles de Coaxial, FO y adjudicación automática.
- **Cascada Central → Zonal + EECC + Jefatura (`RN-FIJ-036`):**
  - Al seleccionar la Central (manual o por proximidad geográfica desde el mapa), el sistema resuelve de forma determinística: Zonal asociada, EECC natural de la central, lista de EECCs permitidas y Jefatura (`LIMA` / `PROVINCIA`) inyectada como campo oculto para costeo de MO.
  - El campo `Nombre del Plan` se autocompone con el Indicador + descripción de la Central seleccionada, quedando editable por el gestor.

### Fase 4: Validación Preventiva de Cupo Pre-Envío (`RN-FIJ-023`)
- Al seleccionar el subproyecto, el frontend consulta la disponibilidad de cupo en la fase anual activa.
- Si `cantRegistrada >= cantPlanificada`, el botón de confirmación se bloquea en el cliente mostrando `MSG-FIJ-038A` **antes de enviar** la petición al servidor.
- Si hay cupo disponible, se habilita el botón de guardado.

### Fase 5: Validaciones en Servidor
- **Coordenadas Geográficas — Bounding Box Perú (`RN-FIJ-035`):**
  - Latitud: rango `[-18.350000, -0.038000]`. Fuera de rango → `MSG-FIJ-035`.
  - Longitud: rango `[-81.330000, -68.650000]`. Fuera de rango → `MSG-FIJ-035`.
- **Campos obligatorios por tipología:** Fecha Prevista, EECC válida, Fase no nula, Central no nula, y campos específicos por tipo de proyecto.
- **Restricción EECC (`RN-FIJ-037`):** En modo estándar, la EECC con restricción operativa queda inhabilitada. En modo zona restringida, solo se permiten EECCs no zonales.

### Fase 6: Creación Transaccional y Estado Inicial Variable (`RN-FIJ-038`)
- **Estado Inicial:** Variable según configuración del subproyecto: `PRE-REGISTRO` (estándar), `EN OBRA` (pase automático activo), `PRE-DISEÑO` (Planta Interna), o `EN APROBACIÓN` / `EN OBRA` directo para Emergencias.
- **Generación de Correlativo:** Código único del Itemplan (ej. `26-3510900001`) mediante la función de numeración del sistema vinculada a la Zonal y el Proyecto.
- **Inserción Transaccional Atómica:** Registro principal + adjunto de cotización + detalles de Obra Pública (si aplica). En caso de excepción → rollback completo.

### Fase 7: Automatizaciones Post-Alta (POs y Solicitudes OC)
- **CAPEX con Ruta:** Genera `PO MAT` y `PO MO`, valida costo mínimo mayor a 30 soles, registra Solicitud de Creación de OC CAPEX en estado `PENDIENTE`. Si no hay saldo → registra quiebre presupuestal.
- **OPEX / DSLAM / B2B:** Calcula costo MO según factor de medición, genera `PO MO` y ejecuta Solicitud de Creación de OC OPEX.
- **Cotizaciones OPEX / CV:** Genera `PO de Cotización` y ejecuta Solicitud de Creación de CV con línea OPEX del año.

### Fase 8: Auditoría Dual
- **Log Transaccional del Itemplan (`RN-FIJ-025`):** Registra el evento de alta con fecha, usuario, tipo de operación, canal/IP de procedencia y datos del nuevo Itemplan.
- **Log de Zona Planobra (`RN-FIJ-037`):** Registro complementario que vincula el Itemplan con la clasificación de zona/sin zona para trazabilidad geográfica y de asignación territorial.

---

## 4. Matriz de Estados Iniciales por Tipología

| Tipología | Flujo Referencia | Estado Inicial | Condición |
| :--- | :--- | :--- | :--- |
| Planta Externa Estándar | `FLUJO-FIJ-PEXT` | `PRE-REGISTRO` | Estándar; requiere Diseño → Licencias → VR |
| Planta Externa (Pase Auto) | `FLUJO-FIJ-PEXT` | `EN OBRA` | Subproyecto con configuración de pase automático activo |
| Planta Interna | `FLUJO-FIJ-PIN` | `PRE-DISEÑO` | Sin licencias municipales; diseño en sala de datos |
| Rutas (CAPEX/OPEX) | `FLUJO-FIJ-RUTAS` | `PDT. OC` | MO 23109-6 + 12 materiales calculados automáticamente |
| Sisegos (Web SMART) | `FLUJO-FIJ-SISEGOS` | `PRE-REGISTRO` | Ingreso por trama JSON; requiere Código CL + SIROPE |
| Emergencias | `FLUJO-FIJ-EMERGENCIAS` | `EN OBRA` | VR Express sin OC previa; regularización ex-post |
| Mayorista | `FLUJO-FIJ-MAYORISTA` | `PRE-REGISTRO` | Requiere PEP/Combinatoria + Grafo en cotización |
| Cableado de Edificios | `FLUJO-FIJ-EDIFICIOS` | `PRE-REGISTRO` | Carga masiva CV + partidas 10001-3 / DC |
| Obra Pública (Hijo) | `FLUJO-FIJ-OBRA-PUBLICA` | `PRE-REGISTRO` | Vinculado a Itemplan Madre de diseño |

---

## 5. Puntos de Integración Asíncrona y Sistemas Externos

- **SAP ERP (Módulo MM/FI):** Recibe Solicitudes de Creación de OC (CAPEX y OPEX) generadas post-alta, procesadas por RPA.
- **Site Inventory:** Validación de coordenadas y búsqueda de central más cercana por geolocalización.
- **Web SMART:** Fuente de tramas JSON para Sisegos (creación automática de Itemplan desde solicitud aprobada).
- **Google Maps / GeoJSON:** Visor cartográfico para selección geográfica y validación de bounding box.
- **AWS MSK:** Tópico Kafka `fija.registro.itemplan_creado` emitido tras commit exitoso para notificación a servicios downstream.

---

## 6. Reglas de Negocio Vinculadas

* [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) — Reglas `RN-FIJ-001`, `RN-FIJ-010` a `RN-FIJ-018`, `RN-FIJ-023`, `RN-FIJ-025`, `RN-FIJ-034` a `RN-FIJ-038`.
* [`01_glosario/dominios/fija.md`](../../../01_glosario/dominios/fija.md) — Mensajes `MSG-FIJ-034` a `MSG-FIJ-038B`.
* [`01_glosario/reglas_negocio/globales.md`](../../../01_glosario/reglas_negocio/globales.md) — `RN-GLO-002` (RBAC), `RN-GLO-006` (Archivos adjuntos).
