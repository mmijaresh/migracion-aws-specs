---
id: "HU-FIJ-217"
title: "Consulta y Filtrado Multicriterio en Bandeja de Pre-Aprobación de Materiales (preAprob)"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-PREAPROB"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_pre_aprobacion.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-USR-001"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-005"
  - "RN-FIJ-029"
status: "Validado_Funcional"
priority: "High"
technical_stack:
  frontend: "Angular 18+ (Standalone Components / Signals / Reactive Forms / Tailwind CSS)"
  backend: "Spring Boot 3.3.x (Java 21 LTS / Spring Data JPA Specifications / Records)"
  database: "Amazon Aurora PostgreSQL 16 (Serverless v2 Read Replicas)"
last_updated: "2026-12-02"
---

# HU-FIJ-217 — Consulta y Filtrado Multicriterio en Bandeja de Pre-Aprobación de Materiales (preAprob)

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor Oficial |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-217` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `gestion_vr` (Gestión de Vales de Reserva y Materiales) |
| **Flujo Asociado** | `FL-FIJ-RT-PREAPROB` |
| **Ruta del Flujo** | [gestion_vr-bandeja_pre_aprobacion.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_pre_aprobacion.md) |
| **Historias Precedentes** | `HU-USR-001` (Autenticación y Perfilamiento de Usuarios) |
| **Historias Consecuentes** | `HU-FIJ-218` (Pre-Aprobación Transaccional, Reasignación Automática de PEP 2 y Grafo SAP) |
| **Estado Actual** | `Generated` |
| **Prioridad** | Alta |

### Narrativa de la Historia de Usuario
**COMO** Gestor de Integratel (TDP) de Territorio e Ingeniería de Planta Fija,  
**QUIERO** acceder a la consola especializada de Pre-Aprobación (`/preAprob`), filtrar órdenes de trabajo (PTR/PO) de materiales que se encuentran pendientes de certificación o con rezago presupuestal mediante selectores superiores depurados (Subproyecto, EECC, Fase con año presupuestal en curso 2026, Zonal, Mes Previsto y Año), visualizar la grilla interactiva de 14 columnas normalizadas (habiendo eliminado las columnas obsoletas de Mano de Obra y tipificación redundante) con buscador rápido en memoria y utilitarios de exportación,  
**PARA** identificar, priorizar y auditar con agilidad técnica las órdenes de materiales que requieren ser elevadas formalmente a estado "PRE-APROBADO", habilitando la reasignación automatizada de estructura financiera SAP (Elemento PEP 2 y Grafo) y garantizando su enrutamiento transparente hacia la Bandeja de Aprobación CAPEX sin cuellos de botella operativos.

### Alcance de la Historia
- **Dentro del Alcance:**
  - Panel superior con 6 filtros multicriterio TO BE: `Subproyecto`, `EECC`, `Fase` (preseleccionada por defecto en el año en curso `2026`), `Zonal`, `Mes Previsto` y `Año`, más botón `"Buscar"`.
  - Depuración arquitectural de 3 filtros AS IS obsoletos: `CON ITEM PLAN` (redundante, 100% tienen Itemplan), `ESTADO` (redundante, bandeja exclusiva para órdenes pendientes) y `ÁREA` (redundante, consola 100% exclusiva de materiales `MAT`).
  - Grilla interactiva de 14 columnas TO BE con ordenamiento en cabecera y formateo numérico de moneda en `MONTO MAT`.
  - Depuración arquitectural de 2 columnas AS IS redundantes: `MONTO MO` (mostraba un guion `"-"` por ser órdenes exclusivas de materiales) y `TIPO` (mostraba el valor fijo `MAT`).
  - Corrección Poka-Yoke de cabecera corrupta de `"AÃ±O. PREVISTO"` a `"AÑO. PREVISTO"`.
  - Columna 1 `ACCIÓN`: Botón circular con ícono check que emite el evento de selección hacia el modal transaccional de pre-aprobación (`HU-FIJ-218`).
  - Buscador rápido reactivo en memoria (`txtBuscarRegistros`) con debounce time.
  - Paginador desplegable (15 por defecto, 30, 45, Todo) y botones utilitarios (`Imprimir`, `Pantalla Completa`, `Exportar Excel`).
  - Segregación estricta de funciones (SoD / `SOD-FIJ-001`): Acceso exclusivo para perfiles TDP con Permiso DB ID `12`. Bloqueo perimetral HTTP 403 Forbidden a contratistas EECC con mensaje `MSG-FIJ-632`.
- **Fuera del Alcance:**
  - Confirmación modal y mutación de estado a "PRE-APROBADO" con reasignación de PEP 2 y Grafo (gestionada en `HU-FIJ-218`).
  - Asignación del Vale de Reserva de 7 dígitos y pase a "EN OBRA" (gestionada en la Bandeja CAPEX en `HU-FIJ-213` y `HU-FIJ-214`).
  - Gestión de órdenes de Mano de Obra (`MO`).

### Flujo Operativo Funcional

```mermaid
flowchart TD
    Start(["🟢 Gestor TDP navega a /preAprob"]) --> CheckRole{"¿Cuenta con Permiso DB ID 12?<br/>(RN-GLO-002 / SoD)"}
    
    CheckRole -- No (EECC o Sin Permiso) --> BlockAccess["🔴 MSG-FIJ-632: Acceso Denegado<br/>Bloqueo y registro de seguridad"]
    
    CheckRole -- Sí --> InitConsole["Inicializar Consola /preAprob"]
    InitConsole --> SetDefaultFase["Preseleccionar Fase = 2026 en cboFase"]
    SetDefaultFase --> RenderFilters["Renderizar 6 Selectores TO BE:<br/>Subproyecto, EECC, Fase, Zonal, Mes, Año"]
    
    RenderFilters --> UserAction{"Acción del Gestor TDP"}
    
    UserAction -- Configura Filtros y Clic 'Buscar' --> ExecQuery["Ejecutar Consulta Multicriterio"]
    ExecQuery --> CheckResults{"¿Existen Órdenes Pendientes?"}
    
    CheckResults -- No --> ShowEmpty["Mostrar mensaje MSG-FIJ-INF-001<br/>Grilla vacía con feedback amigable"]
    CheckResults -- Sí --> RenderTable["Desplegar tblBandejaPreAprob (14 Columnas TO BE)<br/>- 0 Columnas MO o TIPO redundantes<br/>- Cabecera limpia: 'AÑO. PREVISTO'"]
    
    UserAction -- Escribe en buscador rápido --> FastSearch["Filtrar instantáneamente en memoria de cliente"]
    FastSearch --> RenderTable
    
    UserAction -- Exportar a Excel --> GenExcel["Generar y descargar archivo .xlsx"]
    
    RenderTable --> ClickRowAction["Clic en botón circular de pre-aprobación (Columna 1)"]
    ClickRowAction --> TriggerNext["Emitir evento con PO e ItemPlan hacia HU-FIJ-218"]
    TriggerNext --> EndFlow(["🟢 Apertura de Modal de Confirmación HU-FIJ-218"])
```

---

## Sección 2: Criterios de Aceptación y Escenarios BDD (Gherkin)

### Escenario 1: Inicialización de la consola con filtros depurados y fase en curso preseleccionada
- **Dado que** un Gestor de Integratel con perfil `TERRITORIO_INGENIERIA_GESTOR` (Permiso ID `12`) inicia sesión y accede a la ruta `/preAprob`,
- **Cuando** el sistema carga la pantalla de Bandeja de Pre-Aprobación,
- **Entonces** el selector superior de Fase (`cboFase`) presenta preseleccionado de forma automática el año presupuestal en curso `"2026"`,
- **Y** los controles de filtro se limitan estrictamente a: `SUB PROYECTO`, `EECC`, `FASE`, `ZONAL`, `MES PREVISTO EJECUCIÓN`, `AÑO` y el botón `"Buscar"`,
- **Y** el sistema no muestra los filtros obsoletos `CON ITEM PLAN`, `ESTADO` ni `ÁREA`,
- **Y** la grilla principal muestra inicialmente el listado de órdenes de materiales pendientes o vacía hasta ejecutar la búsqueda.

### Escenario 2: Ejecución de búsqueda multicriterio y despliegue de las 14 columnas TO BE
- **Dado que** el gestor se encuentra en la consola `/preAprob`,
- **Cuando** selecciona un subproyecto en `cboSubProyecto` (ej. `"PARTICIONES SATURACION"`), una contrata en `cboEecc` (ej. `"COBRA"`) y presiona el botón `btnBuscar`,
- **Entonces** el sistema actualiza la grilla interactiva `tblBandejaPreAprob` mostrando únicamente las órdenes de materiales que coinciden con los criterios,
- **Y** la grilla presenta exactamente **14 columnas**: `ACCIÓN`, `PO`, `ITEM PLAN`, `MONTO MAT`, `SUB PROY`, `ZONAL`, `EECC`, `FASE`, `FEC SOL.`, `TPO. ESP`, `MES. PREVISTO`, `AÑO. PREVISTO`, `AREA` y `ESTADO`,
- **Y** la grilla no incluye las columnas redundantes del AS IS `MONTO MO` ni `TIPO`.

### Escenario 3: Búsqueda rápida en tiempo real en memoria de interfaz
- **Dado que** la grilla `tblBandejaPreAprob` se encuentra poblada con 15 o más órdenes de trabajo,
- **Cuando** el gestor ingresa una cadena de texto en el cuadro `txtBuscarRegistros` (ej. `"LIMA OESTE"` o `"19-0111100492"`),
- **Entonces** la tabla filtra instantáneamente las filas visibles en pantalla coincidiendo con el texto ingresado,
- **Y** actualiza de forma reactiva el contador de registros encontrados sin recargar la página completa.

### Escenario 4: Disparo del evento de pre-aprobación desde la primera columna
- **Dado que** el gestor visualiza una orden de materiales pendiente en la grilla,
- **Cuando** hace clic sobre el botón circular con check (`btnAccionPreAprobar`) en la columna `ACCIÓN`,
- **Entonces** el sistema captura el identificador de la orden (`PO`) y el `ITEM PLAN`,
- **Y** emite el evento para la apertura del modal de advertencia y confirmación gestionado por `HU-FIJ-218`.

### Escenario 5: Bloqueo de acceso por segregación de funciones SoD a contratistas EECC
- **Dado que** un usuario con perfil de Empresa Colaboradora (`JEFE DE OBRA EECC` o `TECNICO EECC`) intenta navegar hacia `/preAprob`,
- **Cuando** el sistema evalúa su perfil y permisos de sesión,
- **Entonces** deniega inmediatamente el acceso impidiendo el renderizado de la consola y la invocación de datos,
- **Y** despliega la notificación de seguridad `MSG-FIJ-632`: `"Acceso denegado: El usuario no cuenta con el permiso para la Bandeja de Pre Aprobación."`.

---

## Sección 3: Arquitectura Técnica y Contratos Cloud Target

### 3.1 Arquitectura de Implementación
- **Microservicio Target:** `fija-gestion-vr-service` desplegado en AWS ECS Fargate bajo Spring Boot 3.3.x (Java 21 LTS).
- **Endpoint Principal:** `GET /api/v1/fija/gestion-vr/pre-aprob/ordenes` (filtros por query params: `fase`, `idSubProyecto`, `idEmpresaColab`, `idZonal`, `mesPrevisto`, `anio`, `page`, `size`).
- **Persistencia:** Amazon Aurora PostgreSQL 16 (Serverless v2) con consultas `@Transactional(readOnly = true)` dirigidas a réplicas de lectura (Reader Endpoint) mediante Spring Data JPA Specifications dinámicas.
- **Frontend SPA:** Angular 18+ Standalone Components, Signal-based state management, Reactive Forms con preselección de fase 2026 y Tailwind CSS.

### 3.2 Estructura de las 14 Columnas TO BE en `tblBandejaPreAprob`

| N° | Cabecera Oficial | Identificador UI | Tipo de Dato | Formato / Valores |
| :---: | :--- | :--- | :--- | :--- |
| 1 | `ACCIÓN` | `btnAccionPreAprobar` | Botón interactivo | Icono circular con check. Emite evento a `HU-FIJ-218`. |
| 2 | `PO` | `lblPo` | Alfanumérico | `AAAA-NNNNNNNNN` (ej. `2020-011301193`). Inmutable. |
| 3 | `ITEM PLAN` | `lblItemPlan` | Alfanumérico | Código unívoco del proyecto (13 caracteres). |
| 4 | `MONTO MAT` | `lblMontoMat` | Moneda decimal | `S/ #,##0.00` (ej. `S/ 1,675.51`). |
| 5 | `SUB PROY` | `lblSubProy` | Texto estándar | Nombre de subproyecto (ej. `PARTICIONES SATURACION`). |
| 6 | `ZONAL` | `lblZonal` | Texto estándar | Zonal territorial (ej. `LIMA OESTE`). |
| 7 | `EECC` | `lblEecc` | Texto estándar | Razón social de la contrata (ej. `COBRA`). |
| 8 | `FASE` | `lblFase` | Numérico | Año presupuestal (ej. `2026`). |
| 9 | `FEC SOL.` | `lblFecSol` | Fecha y hora | `DD/MM/AAAA HH:MM:SS`. |
| 10 | `TPO. ESP` | `lblTpoEsp` | Texto / Horas | `HHH:MM` (ej. `838:59`). |
| 11 | `MES. PREVISTO` | `lblMesPrevisto` | Texto estándar | Mes en 3 letras (`ENE` .. `DIC`). |
| 12 | `AÑO. PREVISTO` | `lblAnioPrevisto` | Numérico | Año proyectado (ej. `2026`). Cabecera corregida Poka-Yoke. |
| 13 | `AREA` | `lblArea` | Texto estándar | Especialidad técnica (`MAT_COAX`, `MAT_FO`). |
| 14 | `ESTADO` | `bdgEstado` | Badge semántico | Estado en bandeja (`Pendiente` / `Registrado`). |

---

## Sección 4: Reglas de Negocio Oficiales y Mensajería

### 4.1 Reglas de Negocio Aplicables

| Código Regla | Nombre de la Regla | Descripción y Comportamiento en la HU |
| :--- | :--- | :--- |
| `RN-GLO-001` | Inmutabilidad de Identificadores y Auditoría | Los códigos de orden (`PO`) e `ITEM PLAN` son estrictamente inmutables durante la visualización, filtrado y exportación. No pueden alterarse bajo ninguna circunstancia. |
| `RN-GLO-002` | Segregación de Funciones y Tenencia (SoD) | La consola `/preAprob` está habilitada únicamente para operadores internos autorizados de Telefónica (Permiso ID `12`). Las empresas colaboradoras (EECC) tienen bloqueo perimetral absoluto. |
| `RN-FIJ-005` | Verificación Presupuestal Previa | Las órdenes desplegadas en esta bandeja corresponden a materiales que requieren evaluación y verificación presupuestal previa para garantizar respaldo financiero antes de su pase a aprobación CAPEX. |
| `RN-FIJ-029` | Precondición de Orden de Compra y Materiales | Las órdenes visibles en esta bandeja deben contar con solicitud de Orden de Compra (OC) registrada y operar exclusivamente sobre partidas de materiales (`MAT`). |

### 4.2 Catálogo Oficial de Mensajes

| Código Mensaje | Tipo | Texto Oficial del Mensaje | Contexto de Presentación en Pantalla |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-632` | Error / Seguridad | *"Acceso denegado: El usuario no cuenta con el permiso para la Bandeja de Pre Aprobación."* | Se despliega al detectar intento de acceso de contratas EECC o usuarios sin Permiso ID `12`. |
| `MSG-FIJ-631` | Advertencia | *"Su sesión ha caducado, actualizar la página"* | Notificación emitida si la sesión del operador expira mientras interactúa con los filtros o la grilla. |
| `MSG-FIJ-INF-001` | Informativo | *"No se encontraron órdenes de materiales que cumplan con los criterios de búsqueda seleccionados."* | Desplegado en el cuerpo de la grilla cuando la búsqueda no arroja registros coincidentes. |

---

## Sección 5: Matriz de Trazabilidad y Enlaces Relativos

### 5.1 Evidencias Visuales de Referencia (Assets Locales)
- [Filtros.png](assets/Filtros.png) — Panel superior con selectores multicriterio, paginación, buscador y exportación.
- [Grilla Principal.png](assets/Grilla%20Principal.png) — Grilla interactiva de órdenes con la acción circular de pre-aprobación en la primera columna.

### 5.2 Documentación Relativa Vinculada
- Especificación Funcional: [HU-FIJ-217-funcional.md](HU-FIJ-217-funcional.md) | Visor: [HU-FIJ-217-funcional.html](HU-FIJ-217-funcional.html)
- Especificación Técnica: [HU-FIJ-217-tecnica.md](HU-FIJ-217-tecnica.md) | Visor: [HU-FIJ-217-tecnica.html](HU-FIJ-217-tecnica.html)
- Flujo de Negocio: [gestion_vr-bandeja_pre_aprobacion.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_pre_aprobacion.md)
- Historia Consecuente: [HU-FIJ-218.md](../HU-FIJ-218/HU-FIJ-218.md)
