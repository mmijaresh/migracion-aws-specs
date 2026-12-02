---
id: "HU-FIJ-290"
title: "Especificación Funcional: Consulta y Filtrado Multicriterio en Bandeja Solicitud VR con Contador y Diagnóstico RPA"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-GETBANDEJASOLICITUDVR"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_solicitud_vr.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-219"
  - "HU-FIJ-220"
  - "HU-FIJ-221"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-023"
  - "RN-FIJ-026"
  - "RN-FIJ-027"
  - "RN-FIJ-035"
  - "RN-FIJ-078"
  - "RN-FIJ-079"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-290 — Especificación Funcional: Consulta y Filtrado Multicriterio en Bandeja Solicitud VR con Contador y Diagnóstico RPA

> **Módulo:** HubLean → Gestión VR → Bandeja Solicitud VR (`/getBandejaSolicitudVr`)  
> **Flujo Origen:** `FL-FIJ-RT-GETBANDEJASOLICITUDVR`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Resumen Ejecutivo y Metadatos de la Historia

| Atributo | Detalle Oficial |
| :--- | :--- |
| **Identificador Único** | `HU-FIJ-290` |
| **Título Funcional** | Consulta y Filtrado Multicriterio en Bandeja Solicitud VR con Contador y Diagnóstico RPA |
| **Módulo del Sistema** | Gestión VR / Bandeja Solicitud VR (`/getBandejaSolicitudVr`) |
| **Perfil Responsable (RACI)** | Gestor de Integratel (TDP) — 16 perfiles activos autorizados con Permiso `128` (bloqueo estricto a contratas EECC) |
| **Permiso de Sistema** | Permiso de Acceso ID `128` (`Bandeja Solicitud VR`, Agrupador Padre `229` Gestión VR) |
| **Flujo de Negocio Vinculado** | `FL-FIJ-RT-GETBANDEJASOLICITUDVR` ([gestion_vr-bandeja_solicitud_vr.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_solicitud_vr.md)) |
| **Historias Precedentes** | `HU-FIJ-219`, `HU-FIJ-220` y `HU-FIJ-221` (Generación de Solicitudes de Vale de Reserva por Contrata) |
| **Historias Consecuentes** | `HU-FIJ-291` (Modal de Atención de Materiales, Despacho RPA, Validación Exclusiva y Rechazo) y `HU-FIJ-292` (Modal de Actualización de `VR ROBOT`) |
| **Estado del Entregable** | `Generated` |

### Declaración de la Historia de Usuario (User Story)
**COMO** Gestor de Integratel (TDP) autorizado en el módulo de Gestión de Vales de Reserva,  
**QUIERO** acceder a la consola Bandeja Solicitud VR, aplicar obligatoriamente al menos un criterio de filtrado (`Jefatura`, `EECC`, `Fase`, `Tipo de Solicitud`, `Estado de Atención` o `ItemPlan`) para habilitar la consulta sin sobrecargar la plataforma, y visualizar la grilla interactiva de 21 columnas con el diagnóstico de automatización (`RPA 100%` / `CHECK RPA PENDIENTE`), el contador dinámico de tiempo de atención (`HH:MM:SS`), los tipos de movimiento concatenados y los controles de acción condicionados por perfil y autorización de usuario,  
**PARA** auditar, priorizar y monitorear el flujo de resolución de las solicitudes de cambio de materiales emitidas por las Empresas Colaboradoras sobre órdenes con Vale de Reserva asignado, supervisando la actividad del agente automatizado (`RPASAPUSER`), previniendo demoras operativas en campo y garantizando la segregación estricta de privilegios sobre la actualización del código de Vale de Reserva del robot.

---

## 2. Contexto de Negocio y Alineación con el Flujo Operativo

Durante la ejecución de obras de Planta Fija que ya cuentan con un Vale de Reserva (VR) de 7 dígitos asignado, las Empresas Colaboradoras (EECC) registran solicitudes de **Adición**, **Devolución** o **Modificación** de materiales desde el módulo de Solicitud VR (`HU-FIJ-219`, `HU-FIJ-220` y `HU-FIJ-221`).

Dichas solicitudes se encolan en la **Bandeja Solicitud VR** (`/getBandejaSolicitudVr`), consola central de supervisión de Integratel (TDP) donde los gestores:
1. **Acotan el universo de búsqueda con control preventivo (`RN-FIJ-078`):** Para salvaguardar el desempeño operativo, el módulo impide consultas sin filtros; al cargar la pantalla o accionar el botón de consulta sin criterios seleccionados, la grilla permanece vacía (`No data available in table`).
2. **Monitorean el estado consolidado y el diagnóstico RPA:** Permiten verificar en un solo vistazo qué solicitudes están listas para procesamiento automático (`RPA 100%`), cuáles requieren activación manual (`CHECK RPA PENDIENTE`), cuánto tiempo llevan en cola (`HH:MM:SS`) y cuál es su estado agregado (`ATENCIÓN PENDIENTE`, `ATENCIÓN PARCIAL`, `ATENCIÓN RECHAZADA` o `ATENCIÓN TOTAL`).
3. **Derivan acciones según privilegios asignados (`RN-FIJ-079`):**
   - Todo gestor autorizado visualiza la acción principal de gestión de materiales (`btnGestionarMateriales`), que da paso al modal de atención, despacho RPA, validación exclusiva o rechazo (`HU-FIJ-291`).
   - Exclusivamente los usuarios con privilegio especial de administración de VR de automatización visualizan adicionalmente la acción secundaria (`btnEditarVrRobot`), que abre el modal de actualización de `VR ROBOT` (`HU-FIJ-292`).

### Estados Consolidados de Atención (Columna `ESTADO`)
El estado consolidado de cada solicitud en la bandeja refleja el dictamen agregado sobre la totalidad de sus partidas (`RN-FIJ-027`):
- **`ATENCIÓN PENDIENTE`:** Ningún movimiento ha sido resuelto o aún existen partidas sin dictaminar (el estado consolidado recién cambia al completarse el 100% de los ítems de la solicitud).
- **`ATENCIÓN PARCIAL`:** En solicitudes multipropósito o multi-ítem, al menos una partida fue aprobada y otra fue rechazada.
- **`ATENCIÓN RECHAZADA`:** La totalidad de partidas de la solicitud fue rechazada formalmente con sustento.
- **`ATENCIÓN TOTAL`:** La totalidad de partidas de la solicitud fue atendida y validada favorablemente (vía robot RPA o validación manual conforme).

---

## 3. Actores, Matriz de Responsabilidades (SoD) y Definición de Gobernanza

### 3.1 Actores Autorizados (Permiso de Acceso ID `128`)

| Familia Funcional | Perfiles Oficiales Autorizados (IDs) | Facultad Operativa en la Bandeja |
| :--- | :--- | :--- |
| **Despliegue Red Fija y Móvil** | `DESPLIEGUE_APAGADOS_GESTOR` (`104`), `DESPLIEGUE_ENERGIA_GESTOR` (`105`), `DESPLIEGUE_MOVIL_GESTOR` (`108`), `DESPLIEGUE_REDES_GESTOR` (`110`) | Consulta filtrada, monitoreo de tiempos y acceso a gestión de materiales (`btnGestionarMateriales`). |
| **Territorio e Ingeniería PEX** | `TERRITORIO_INGENIERIA_SISEGOS_GESTOR` (`131`), `TERRITORIO_INGENIERIA_VERTICAL_GESTOR` (`129`), `TERRITORIO_INGENIERIA_GESTOR` (`145`), `TERRITORIO_INGENIERIA_SOPORTE` (`126`), `TERRITORIO_INGENIERIA_JEFE` (`132`), `TERRITORIO_PEX_GESTOR` (`124`), `TERRITORIO_PEX_CERTIFICADOR` (`150`), `TERRITORIO_PEX_HFC_OPERACIONES` (`151`) | Operación territorial, auditoría de solicitudes de contratas, diagnóstico RPA y seguimiento de atención. |
| **Operación y Mantenimiento (O&M)** | `OYM_NORORIENTE_GESTOR` (`115`) | Auditoría y supervisión territorial de solicitudes de materiales en región Nororiente. |
| **Soporte Operativo, RPA y Administración** | `DESPLIEGUE_SOPORTE` (`106`), `TI_SOPORTE` (`149`), `ADMINISTRADOR` (`4`) | Soporte operativo avanzado, auditoría global y supervisión del canal automatizado. |
| **Agente Automatizado Complementario** | `RPASAPUSER` (Cuenta de sistema desatendida) | No inicia sesión interactiva web; procesa en segundo plano las partidas marcadas para automatización y registra su trazabilidad de atención. |

### 3.2 Segregación de Funciones (SoD) y Privilegio Especial `RN-FIJ-079`
- **Bloqueo Perimetral a Contratas EECC (`RN-FIJ-026`, `RN-GLO-002`):** Las Empresas Colaboradoras que originan solicitudes en `/getSolicitudVR` están completamente excluidas de esta consola. Cualquier intento de acceso emite la notificación de bloqueo `MSG-FIJ-VR-001`.
- **Restricción Especial para Acción `btnEditarVrRobot` (`RN-FIJ-079`):**
  - **Comportamiento Línea Base (AS-IS):** La visibilidad de la acción secundaria de edición de `VR ROBOT` está restringida nominalmente a únicamente dos (2) usuarios autorizados: **`JROMERO`** y **`AROMANI`**. Ningún otro usuario, aun contando con el permiso de acceso `128`, visualiza esta segunda acción.
  - **Definición de Negocio Pendiente (Integratel / TDP):** Para la evolución TO-BE se somete a confirmación oficial del área de negocio elegir entre:
    1. *Opción A (Conservadora):* Mantener una lista configurable de usuarios nominales autorizados (`JROMERO`, `AROMANI`).
    2. *Opción B (Recomendada por Gobernanza de Seguridad):* Migrar el privilegio a un permiso funcional RBAC asignable desde la administración de perfiles (evitando cuentas nominales fijas).

---

## 4. Criterios de Aceptación (Escenarios BDD Gherkin)

### Escenario 1: Bloqueo preventivo de consulta por omisión de filtros de búsqueda (`RN-FIJ-078`)
- **Dado que** un Gestor TDP autorizado con permiso `128` accede a la consola Bandeja Solicitud VR,
- **Cuando** la interfaz inicializa los 6 controles de filtro en estado vacío,
- **Y** el gestor acciona el botón `btnConsultar` sin seleccionar Jefatura, EECC, Fase, Tipo de Solicitud, Estado de Atención ni digitar un ItemPlan,
- **Entonces** el sistema impide la ejecución de la consulta masiva,
- **Y** la grilla `tblBandejaSolicitudVr` permanece vacía mostrando la leyenda `"No data available in table"`.

### Escenario 2: Consulta exitosa aplicando al menos un criterio de filtrado (Happy Path)
- **Dado que** el gestor autorizado se encuentra en la consola Bandeja Solicitud VR,
- **Cuando** selecciona `"Atencion Pendiente"` en `cboEstadoAtencion`,
- **Y** acciona el botón `btnConsultar`,
- **Entonces** el sistema recupera las solicitudes coincidentes y las despliega en la grilla `tblBandejaSolicitudVr` con sus 21 columnas completas,
- **Y** presenta el indicador de estado RPA (`RPA 100%` o `CHECK RPA PENDIENTE`), el contador dinámico de tiempo de atención (`HH:MM:SS`) y los tipos de movimiento concatenados cuando corresponda.

### Escenario 3: Renderizado condicional de acciones para usuario estándar
- **Dado que** un gestor estándar con permiso `128` sin privilegio especial de administración de `VR ROBOT` ejecuta una consulta con resultados,
- **Cuando** se renderizan las filas en `tblBandejaSolicitudVr`,
- **Entonces** en la columna `ACCIÓN` se muestra únicamente el control principal `btnGestionarMateriales`,
- **Y** el control secundario `btnEditarVrRobot` no se renderiza ni resulta accesible para el usuario.

### Escenario 4: Renderizado condicional de acciones para usuario especial autorizado (`RN-FIJ-079`)
- **Dado que** el usuario autenticado cuenta con la autorización especial de administración de `VR ROBOT` (`JROMERO` / `AROMANI` en línea base AS-IS o permiso funcional equivalente en TO-BE),
- **Cuando** ejecuta una consulta y se despliegan las filas en `tblBandejaSolicitudVr`,
- **Entonces** en la columna `ACCIÓN` se muestran simultáneamente los dos controles operativos:
  - Acción principal (`btnGestionarMateriales`): habilita la apertura del modal de gestión y validación de materiales (`HU-FIJ-291`).
  - Acción secundaria (`btnEditarVrRobot`): habilita la apertura del modal de actualización de `VR ROBOT` (`HU-FIJ-292`).

### Escenario 5: Búsqueda puntual por código de ItemPlan y filtrado rápido en memoria
- **Dado que** el gestor requiere localizar las solicitudes de una obra específica,
- **Cuando** ingresa el código `"26-7987999620"` en `txtItemPlan` y acciona `btnConsultar`,
- **Entonces** la grilla acota los resultados exclusivamente a las solicitudes vinculadas a dicho ItemPlan,
- **Y** al escribir texto en el buscador rápido `txtBuscarRegistros`, la vista filtra dinámicamente los registros cargados sobre cualquiera de las 21 columnas.

### Escenario 6: Consulta sin coincidencias de negocio
- **Dado que** el gestor aplica una combinación de filtros válida (ej. Fase `"2026"` y Estado `"Atencion Rechazada"`) para la cual no existen solicitudes registradas,
- **Cuando** acciona `btnConsultar`,
- **Entonces** el sistema informa al usuario mediante `MSG-FIJ-VR-002` (`"No se encontraron solicitudes de Vale de Reserva coincidentes con los filtros seleccionados."`) y mantiene la grilla sin filas.

### Escenario 7: Bloqueo perimetral para Empresas Colaboradoras (`RN-FIJ-026`)
- **Dado que** un usuario perteneciente a una Empresa Colaboradora (EECC) intenta ingresar directamente a la ruta `/getBandejaSolicitudVr`,
- **Cuando** el sistema evalúa sus privilegios de acceso,
- **Entonces** rechaza el ingreso emitiendo el mensaje oficial `MSG-FIJ-VR-001` (`"Acceso denegado: El usuario no cuenta con el permiso para la Bandeja Solicitud VR."`) y bloquea la visualización de la consola.

---

## 5. Especificación Detallada de Campos y Reglas de Interfaz

### 5.1 Panel Superior de Filtros y Controles de Navegación (`pnlFiltrosSolicitudVr`)

| Identificador UI | Tipo de Componente | Obligatorio | Opciones / Formato | Comportamiento Funcional |
| :--- | :--- | :---: | :--- | :--- |
| `cboJefatura` | Selector desplegable con buscador | No* | Catálogo territorial de jefaturas (Arequipa, Lima, Trujillo, etc.) | Acota solicitudes por demarcación territorial. Valor inicial vacío. |
| `cboEecc` | Selector desplegable con buscador | No* | Catálogo de Empresas Colaboradoras activas (COBRA, DOMINION, LARI, etc.) | Acota solicitudes por contrata ejecutora. Valor inicial vacío. |
| `cboFase` | Selector desplegable | No* | Catálogo de años operativos (`2021` a `2026+`) | Acota solicitudes por año de despliegue. Valor inicial vacío. |
| `cboTipoSolicitud` | Selector desplegable | No* | `Adicionar`, `Devolucion`, `Modificar` | Acota solicitudes que contengan el tipo de movimiento elegido. |
| `cboEstadoAtencion` | Selector desplegable | No* | `Atencion Parcial`, `Atencion Pendiente`, `Atencion Rechazada`, `Atencion Total` | Acota solicitudes según su estado consolidado de atención. |
| `txtItemPlan` | Campo de texto | No* | 13 caracteres alfanuméricos (ej. `26-7987999620`) | Búsqueda puntual de obra. Admite disparo mediante tecla `Enter`. |
| `btnConsultar` | Botón de acción principal | Sí | Etiqueta `"CONSULTAR"` | Valida `RN-FIJ-078` (al menos 1 filtro de los 6 anteriores con valor). Si todos están vacíos, no ejecuta consulta y conserva `"No data available in table"`. |
| `txtBuscarRegistros` | Campo de búsqueda rápida | No | Texto libre (retardo 300 ms) | Filtra dinámicamente en memoria sobre las 21 columnas cargadas. |
| `cboPaginacion` | Selector de paginación | Sí | `10`, `15` (defecto), `25`, `50`, `100` filas | Ajusta la cantidad de registros visibles por página en la grilla. |

*Nota (`RN-FIJ-078`): Ningún filtro es obligatorio de forma individual, pero es obligatorio completar al menos uno de los seis criterios para habilitar la consulta.*

### 5.2 Catálogo Oficial de Columnas de la Grilla Principal (`tblBandejaSolicitudVr` - 21 Columnas)

| N° | Cabecera Oficial | Identificador UI | Tipo / Formato | Propósito y Comportamiento Operativo |
| :---: | :--- | :--- | :--- | :--- |
| 1 | `ACCIÓN` | `btnGestionarMateriales` / `btnEditarVrRobot` | 1 o 2 controles de acción | **Control principal:** `btnGestionarMateriales` (visible para todos los usuarios autorizados; abre modal `HU-FIJ-291`). **Control secundario:** `btnEditarVrRobot` (condicionado exclusivamente por `RN-FIJ-079`; abre modal `HU-FIJ-292`). |
| 2 | `PTR` | `lblPtr` | Alfanumérico | Código identificador de la orden de trabajo de materiales (ej. `202602140012`). Solo lectura. |
| 3 | `ITEMPLAN` | `lblItemPlan` | Alfanumérico (13 car.) | Código único de la obra en Planta Fija (ej. `26-7987999620`). Solo lectura. |
| 4 | `CODIGO` | `lblCodigo` | Numérico correlativo | Identificador único de la solicitud de VR (`RN-FIJ-035`, ej. `201935988`). Solo lectura. |
| 5 | `VR` | `lblVr` | Numérico (7 dígitos) | Código vigente del Vale de Reserva asignado a la orden (`RN-FIJ-023`). Solo lectura. |
| 6 | `VR ROBOT` | `lblVrRobot` | Numérico (7 dígitos) | Código de Vale de Reserva asignado o actualizado para operación del robot RPA. Solo lectura en grilla. |
| 7 | `JEFATURA` | `lblJefatura` | Texto | Demarcación territorial de la obra (ej. `Arequipa`). Solo lectura. |
| 8 | `EECC` | `lblEecc` | Texto | Razón social de la Empresa Colaboradora solicitante (ej. `COBRA`). Solo lectura. |
| 9 | `FASE` | `lblFase` | Numérico (Año) | Año operativo de la fase del proyecto (ej. `2025`, `2026`). Solo lectura. |
| 10 | `TIPO SOLICITUD` | `lblTipoSolicitud` | Texto concatenado | Movimientos incluidos en la solicitud; si agrupa múltiples tipos, se separan por coma (ej. `ADICIONAR,MODIFICAR`). |
| 11 | `ESTADO RPA` | `bdgEstadoRpa` | Indicador de estado | Diagnóstico de automatización: `RPA 100%` (listo para bot) o `CHECK RPA PENDIENTE` (requiere marcado manual). |
| 12 | `TIEMPO ATENCIÓN` | `lblTiempoAtencion` | Contador `HH:MM:SS` | Tiempo transcurrido desde el registro de la solicitud hasta su atención o el instante actual. |
| 13 | `USUARIO VALIDACIÓN` | `lblUsuarioValidacion` | Texto | Nombre o identificador del gestor que dictaminó la solicitud (o cuenta `RPASAPUSER` si fue automático). |
| 14 | `FECHA REGISTRO` | `lblFechaRegistro` | `YYYY-MM-DD HH:MM:SS` | Marca temporal de creación de la solicitud por la contrata. |
| 15 | `FECHA ATENCIÓN` | `lblFechaAtencion` | `YYYY-MM-DD HH:MM:SS` | Marca temporal de cierre y dictamen final de la solicitud. |
| 16 | `ESTADO` | `bdgEstado` | Indicador de estado | Estado consolidado (`RN-FIJ-027`): `ATENCIÓN PENDIENTE`, `ATENCIÓN PARCIAL`, `ATENCIÓN RECHAZADA` o `ATENCIÓN TOTAL`. |
| 17 | `PEP1` | `lblPep1` | Alfanumérico | Elemento PEP nivel 1 de imputación contable. Solo lectura. |
| 18 | `PEP2` | `lblPep2` | Alfanumérico | Elemento PEP nivel 2 presupuestal asignado a la obra. Solo lectura. |
| 19 | `GRAFO` | `lblGrafo` | Alfanumérico | Código de grafo de operaciones SAP. Solo lectura. |
| 20 | `PROYECTO` | `lblProyecto` | Texto | Denominación del proyecto macro de inversión. Solo lectura. |
| 21 | `SUBPROYECTO` | `lblSubProyecto` | Texto | Denominación del subproyecto técnico específico. Solo lectura. |

---

## 6. Reglas de Negocio Oficiales

| Código Regla | Nombre Oficial | Condición Operativa y Comportamiento en la HU |
| :--- | :--- | :--- |
| `RN-GLO-001` | Auditoría e Inmutabilidad de Identificadores | Los códigos de ItemPlan, PTR, Solicitud y Vale de Reserva expuestos en la grilla son estrictamente de solo lectura e inmutables en esta vista. |
| `RN-GLO-002` | Autenticación, Perfil Activo y Tenencia | El acceso requiere sesión autenticada activa y posesión del Permiso `128`, respetando restricciones territoriales de jefatura si el perfil lo amerita. |
| `RN-FIJ-023` | Formato de Vale de Reserva | Tanto el campo `VR` como `VR ROBOT` deben corresponder estrictamente a códigos numéricos de 7 dígitos. |
| `RN-FIJ-026` | Segregación de Funciones (SoD) | Las Empresas Colaboradoras que originan solicitudes VR tienen bloqueado el acceso a la bandeja de supervisión y dictamen. |
| `RN-FIJ-027` | Determinación de Estado Consolidado | El estado general de la fila refleja el resultado agregado al completarse el 100% de sus partidas (`ATENCIÓN TOTAL`, `ATENCIÓN PARCIAL` o `ATENCIÓN RECHAZADA`), permaneciendo en `ATENCIÓN PENDIENTE` mientras existan ítems abiertos. |
| `RN-FIJ-035` | Correlativo Único de Solicitud | Cada solicitud desplegada posee un código correlativo numérico unívoco que agrupa sus tipos de movimiento concatenados. |
| `RN-FIJ-078` | Obligatoriedad de Criterio de Filtrado en Consulta | El sistema exige aplicar obligatoriamente al menos un (1) criterio de búsqueda antes de invocar la consulta; ante omisión de filtros, mantiene la grilla vacía (`No data available in table`) evitando consultas masivas. |
| `RN-FIJ-079` | Restricción Exclusiva de Visibilidad para Edición VR ROBOT | La visualización del control `btnEditarVrRobot` está restringida en línea base AS-IS a los usuarios nominales `JROMERO` y `AROMANI`. Para el TO-BE se propone gobernar bajo un permiso RBAC específico, sujeto a definición oficial de negocio. |

---

## 7. Catálogo Oficial de Mensajes

| Código Mensaje | Tipo | Texto Oficial del Mensaje | Contexto de Presentación en Pantalla |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-VR-001` | Error / Seguridad | `"Acceso denegado: El usuario no cuenta con el permiso para la Bandeja Solicitud VR."` | Emitido ante intentos de ingreso de usuarios sin permiso `128` o cuentas de contratistas EECC. |
| `MSG-FIJ-VR-002` | Informativo | `"No se encontraron solicitudes de Vale de Reserva coincidentes con los filtros seleccionados."` | Desplegado cuando la consulta ejecutada con filtros válidos no arroja registros coincidentes. |
| `MSG-FIJ-VR-015` | Éxito / Cierre | `"Solicitud [CODIGO_SOLICITUD] completada al 100%. Nuevo estado de atención: [ESTADO_CONSOLIDADO]."` | Notificación reflejada en la bandeja al retornar de la gestión completa de partidas en `HU-FIJ-291`. |
| Leyenda Preventiva | Estado Inicial | `"No data available in table"` | Texto mostrado dentro de la grilla al ingresar por primera vez o pulsar `CONSULTAR` sin filtros (`RN-FIJ-078`). |

---

## 8. Diagrama de Flujo de Interacción Funcional

```mermaid
flowchart TD
    Start(["🟢 Usuario accede a /getBandejaSolicitudVr"]) --> CheckAccess{"¿Posee Permiso 128 y<br/>no es perfil EECC?<br/>(RN-GLO-002 / RN-FIJ-026)"}
    
    CheckAccess -- No --> DenyAccess["🔴 Bloqueo de acceso<br/>MSG-FIJ-VR-001: Acceso denegado"]
    DenyAccess --> EndBlocked(["🔴 Fin de Sesión Denegada"])
    
    CheckAccess -- Sí --> LoadFilters["Renderizar pnlFiltrosSolicitudVr (6 filtros vacíos)<br/>Grilla inicial vacía: No data available in table"]
    LoadFilters --> ClickConsultar["Gestor presiona botón 'CONSULTAR'"]
    
    ClickConsultar --> CheckMinFilter{"¿Aplicó al menos un (1) filtro?<br/>(RN-FIJ-078)"}
    CheckMinFilter -- No --> KeepEmpty["Bloquear petición al servidor<br/>Mantener grilla vacía (No data available in table)"]
    KeepEmpty --> LoadFilters
    
    CheckMinFilter -- Sí --> QuerySolicitudes["Ejecutar consulta filtrada de solicitudes VR"]
    QuerySolicitudes --> HasResults{"¿Existen coincidencias?"}
    
    HasResults -- No --> ShowNoResults["Desplegar MSG-FIJ-VR-002<br/>Grilla sin filas"]
    ShowNoResults --> LoadFilters
    
    HasResults -- Sí --> CheckSpecialUser{"¿Usuario con autorización especial<br/>VR ROBOT? (RN-FIJ-079)"}
    
    CheckSpecialUser -- No (Usuario Estándar) --> RenderOneBtn["Renderizar grilla de 21 columnas<br/>Columna ACCIÓN: solo btnGestionarMateriales"]
    CheckSpecialUser -- Sí (JROMERO / AROMANI o Permiso RBAC) --> RenderTwoBtns["Renderizar grilla de 21 columnas<br/>Columna ACCIÓN: btnGestionarMateriales + btnEditarVrRobot"]
    
    RenderOneBtn --> ActionSelect{"Acción elegida por el Gestor"}
    RenderTwoBtns --> ActionSelect
    
    ActionSelect -- Filtrar en memoria / Paginar --> LocalFilter["Aplicar txtBuscarRegistros o cboPaginacion"]
    LocalFilter --> ActionSelect
    
    ActionSelect -- Clic en btnGestionarMateriales --> OpenModal291["Abrir Modal de Atención de Materiales<br/>(Transición hacia HU-FIJ-291)"]
    ActionSelect -- Clic en btnEditarVrRobot --> OpenModal292["Abrir Modal de Actualización VR ROBOT<br/>(Transición hacia HU-FIJ-292)"]
    
    OpenModal291 --> EndFlow(["🟢 Fin de Interacción en Bandeja"])
    OpenModal292 --> EndFlow
```

---

## 9. Interacción con Historias Hermanas y Dependencias

```
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-219 / HU-FIJ-220 / HU-FIJ-221: Solicitud VR (EECC)       │
│ • Emisión y envío transaccional de solicitudes de materiales    │
└────────────────────────────────┬────────────────────────────────┘
                                 │ (Solicitud encolada)
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-290: Consulta y Filtrado en Bandeja Solicitud VR (TDP)   │
│ • Control obligatorio de al menos 1 filtro (RN-FIJ-078)         │
│ • Grilla de 21 columnas con contador HH:MM:SS y estado RPA      │
│ • Renderizado condicional de acciones por perfil (RN-FIJ-079)   │
└───────────────┬─────────────────────────────────┬───────────────┘
                │ (btnGestionarMateriales)        │ (btnEditarVrRobot)
                ▼                                 ▼
┌───────────────────────────────┐ ┌───────────────────────────────┐
│ HU-FIJ-291: Modal Atención de │ │ HU-FIJ-292: Modal Edición de  │
│ Materiales, RPA y Dictamen    │ │ VR ROBOT (7 Dígitos)          │
└───────────────────────────────┘ └───────────────────────────────┘
```

---

## 10. Evidencias Visuales de Referencia (Assets Locales)

### 10.1 Cabecera de Filtros y Grilla Inicial Vacía (`RN-FIJ-078`)
La siguiente evidencia documenta los seis filtros de cabecera y el estado inicial vacío de la tabla antes de aplicar un criterio de búsqueda:

![Cabecera de Filtros y Estado Inicial](assets/Filtros.png)

*Figura 1: Panel superior `pnlFiltrosSolicitudVr` con los seis criterios de búsqueda y tabla principal vacía con la leyenda `"No data available in table"`.*

### 10.2 Grilla Principal para Usuario Estándar
La siguiente evidencia confirma que los gestores estándar con permiso `128` visualizan únicamente un control táctico (`btnGestionarMateriales`) en la columna `ACCIÓN`:

![Grilla Principal Usuario Estándar](assets/Grilla%20principal.png)

*Figura 2: Grilla `tblBandejaSolicitudVr` tras aplicar filtro de estado, desplegando las 21 columnas y un solo botón en la columna `ACCIÓN`.*

### 10.3 Grilla Principal para Usuario Especial Autorizado (`RN-FIJ-079`)
La siguiente evidencia corrobora el despliegue simultáneo de los dos controles tácticos (`btnGestionarMateriales` y `btnEditarVrRobot`) para usuarios con autorización especial de edición de `VR ROBOT`:

![Grilla Principal Usuario Especial](assets/Grilla%20principal%20-%20usuario%20especial.png)

*Figura 3: Grilla `tblBandejaSolicitudVr` en sesión de usuario autorizado especial, presentando ambos controles operativos en la columna `ACCIÓN`.*
