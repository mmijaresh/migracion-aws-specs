---
id: "HU-FIJ-217"
title: "Especificación Funcional: Consulta y Filtrado Multicriterio en Bandeja de Pre-Aprobación de Materiales (preAprob)"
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
last_updated: "2026-12-02"
---

# HU-FIJ-217 — Especificación Funcional: Consulta y Filtrado Multicriterio en Bandeja de Pre-Aprobación de Materiales (preAprob)

> **Módulo:** HubLean → Gestión VR → Bandeja de Pre-Aprobación (`/preAprob`)  
> **Flujo Origen:** `FL-FIJ-RT-PREAPROB`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Resumen Ejecutivo y Metadatos de la Historia

| Atributo | Detalle Oficial |
| :--- | :--- |
| **Identificador Único** | `HU-FIJ-217` |
| **Título Funcional** | Consulta y Filtrado Multicriterio en Bandeja de Pre-Aprobación de Materiales (`preAprob`) |
| **Módulo del Sistema** | Gestión VR / Bandeja de Pre-Aprobación de Materiales (`/preAprob`) |
| **Perfil Responsable (RACI)** | Gestor de Integratel (TDP) — Roles: `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`, `ADMINISTRADOR`, `GESTOR DE OBRA`, `CAP` |
| **Permiso de Sistema** | Permiso de Base de Datos ID `12` (`Bandeja Pre Aprob`, Permiso Padre `229` Gestión VR) |
| **Flujo de Negocio Vinculado** | `FL-FIJ-RT-PREAPROB` ([gestion_vr-bandeja_pre_aprobacion.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_pre_aprobacion.md)) |
| **Historia Precedente** | `HU-USR-001` (Autenticación y Perfilamiento de Usuarios) |
| **Historia Consecuente** | `HU-FIJ-218` (Pre-Aprobación Transaccional, Reasignación Automática de PEP 2 y Grafo SAP) |
| **Estado del Entregable** | `Generated` |

### Declaración de la Historia de Usuario (User Story)
**COMO** Gestor de Integratel (TDP) de Territorio e Ingeniería de Planta Fija,  
**QUIERO** acceder a la consola especializada de Pre-Aprobación (`/preAprob`), filtrar órdenes de trabajo (PTR/PO) de materiales que se encuentran pendientes de certificación o con rezago presupuestal mediante selectores superiores depurados (Subproyecto, EECC, Fase con año presupuestal en curso 2026, Zonal, Mes Previsto y Año), visualizar la grilla interactiva de 14 columnas normalizadas (habiendo eliminado las columnas obsoletas de Mano de Obra y tipificación redundante) con buscador rápido en memoria y utilitarios de exportación,  
**PARA** identificar, priorizar y auditar con agilidad técnica las órdenes de materiales que requieren ser elevadas formalmente a estado "PRE-APROBADO", habilitando la reasignación automatizada de estructura financiera SAP (Elemento PEP 2 y Grafo) y garantizando su enrutamiento transparente hacia la Bandeja de Aprobación CAPEX sin cuellos de botella operativos.

---

## 2. Contexto de Negocio y Alineación con el Flujo Operativo

En la operación de despliegue y mantenimiento de Planta Fija, existen órdenes de trabajo de materiales que, tras su registro o reajuste técnico, quedan en estado pendiente o sin asignación completa de estructura contable (carecen de vinculación con un Elemento PEP de segundo nivel o con un Grafo de operaciones SAP).

La **Bandeja de Pre-Aprobación (`/preAprob`)** constituye una antecámara operativa y técnica de gobernanza:
1. **Filtro de Preparación Financiera:** Permite al Gestor de Integratel evaluar de forma centralizada aquellas Peticiones de Trabajo (PO/PTR) de materiales que requieren re-enrutamiento financiero antes de su aprobación definitiva.
2. **Depuración del Modelo Objetivo (TO BE):**
   - *Filtros AS IS Eliminados:* En el sistema heredado existían los filtros `CON ITEM PLAN`, `ESTADO` y `ÁREA`. En el modelo TO BE se depuran totalmente: toda PO en esta bandeja pertenece forzosamente a un Itemplan formal; la bandeja opera exclusivamente sobre órdenes en estado pendiente; y la bandeja procesa única y exclusivamente órdenes de **Materiales (`MAT`)**, nunca órdenes de Mano de Obra (`MO`).
   - *Columnas AS IS Eliminadas:* La grilla heredada contenía 16 columnas. Se eliminan las columnas `MONTO MO` (que solo mostraba un guion `"-"`) y `TIPO` (que mostraba el valor fijo `MAT`). La grilla resultante TO BE consta de **14 columnas limpias**.
   - *Corrección Léxica Poka-Yoke:* Se erradica el error histórico de codificación que mostraba `"AÃ±O. PREVISTO"`, consolidando la cabecera limpia **`"AÑO. PREVISTO"`**.
3. **Compuerta Hacia la Bandeja CAPEX (`/liqui`):** Esta historia provee la consulta y auditoría visual de las órdenes. El clic en el botón circular de la primera columna (`ACCIÓN`) enlaza con la historia hermana `HU-FIJ-218`, la cual transiciona la orden a "PRE-APROBADO" y dispara la asignación de PEP 2 y Grafo SAP. Al cumplir simultáneamente con PEP 2, Grafo y estado "Pre-aprobado", la orden satisface la **triple condición obligatoria** para ingresar a la Bandeja de Aprobación CAPEX (`HU-FIJ-211` y `HU-FIJ-213`).

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Actores Autorizados (Gestión Exclusiva TDP)
La operación en la Bandeja de Pre-Aprobación está restringida exclusivamente a colaboradores autorizados de Telefónica del Perú / Integratel con el Permiso de Sistema ID `12`:

| Rol / Perfil Funcional | Código / ID | Responsabilidad en la Bandeja |
| :--- | :---: | :--- |
| **`TERRITORIO_INGENIERIA_GESTOR`** | `145` | **Operador Principal:** Auditoría técnica de importes y selección de órdenes de materiales para pre-aprobación. |
| **`TERRITORIO_INGENIERIA_SOPORTE`** | `126` | **Soporte Zonal:** Asistencia operativa y resolución de órdenes con quiebre de pre-aprobación en provincias y Lima. |
| **`DESPLIEGUE_SOPORTE`** | `106` | **Soporte Despliegue:** Monitoreo transversal de órdenes de materiales sin grafo asignado. |
| **`TI_SOPORTE`** | `149` | **Soporte de Sistemas:** Atención técnica ante anomalías de comunicación o replicación con sistemas de gestión. |
| **`ADMINISTRADOR`** | `4` | **Gobierno Global:** Supervisión general, configuración de parámetros y auditoría transversal. |
| **`GESTOR DE OBRA`** | `92` | **Gestor de Campo:** Priorización y revisión de órdenes críticas para continuidad de obra. |
| **`CAP`** | `45` | **Control Presupuestal:** Validación de bolsas presupuestales y disponibilidad de partidas previo a la imputación. |

### 3.2 Segregación de Funciones Estricta (SoD) con Empresas Colaboradoras
Conforme a la regla corporativa `RN-GLO-002` y la política de segregación `SOD-FIJ-001`:
- **Bloqueo Total a Contratas:** Los perfiles de contratas (`JEFE DE OBRA EECC`, `TECNICO EECC`, `CONSULTOR COTIZACIONES`) **no tienen acceso ni visibilidad** a esta consola. Las empresas colaboradoras no pueden auto-evaluar ni pre-aprobar órdenes financieras asociadas a sus propias asignaciones.
- **Respuesta ante Intento de Acceso:** Si un usuario con perfil contratista intenta acceder directamente a la ruta `/preAprob`, el sistema bloquea inmediatamente la visualización, mostrando el mensaje de seguridad `MSG-FIJ-632` y denegando la consulta.

---

## 4. Criterios de Aceptación (Escenarios BDD Gherkin)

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
- **Y** la grilla presenta exactamente **14 columnas**:
  1. `ACCIÓN`: Botón circular con ícono de check para pre-aprobación formal.
  2. `PO`: Código identificador de la orden de compra/materiales (ej. `2020-011301193`).
  3. `ITEM PLAN`: Código único de obra de 13 dígitos (ej. `19-0111100492`).
  4. `MONTO MAT`: Importe valorizado acumulado de materiales con formato moneda (ej. `S/ 1,675.51`).
  5. `SUB PROY`: Denominación del subproyecto técnico de Planta Fija.
  6. `ZONAL`: Demarcación zonal territorial (ej. `LIMA OESTE`, `TRUJILLO`).
  7. `EECC`: Razón social de la Empresa Colaboradora asignada.
  8. `FASE`: Año operativo de la obra (ej. `2026`).
  9. `FEC SOL.`: Fecha y hora de solicitud (formato `DD/MM/AAAA HH:MM:SS`).
  10. `TPO. ESP`: Tiempo acumulado en horas (ej. `838:59`).
  11. `MES. PREVISTO`: Mes programado de ejecución (`ENE` a `DIC`).
  12. `AÑO. PREVISTO`: Año programado de ejecución sin caracteres corruptos en cabecera.
  13. `AREA`: Código técnico de especialidad de materiales (`MAT_COAX`, `MAT_FO`).
  14. `ESTADO`: Estado operativo actual en la bandeja (`Pendiente` / `Registrado`),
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

## 5. Especificación Detallada de Campos y Reglas de Interfaz

### 5.1 Panel Superior de Filtros Multicriterio (`pnlFiltrosPreAprob`)

| Control UI | Tipo de Componente | Obligatorio | Catálogo / Opciones | Comportamiento Funcional |
| :--- | :--- | :---: | :--- | :--- |
| `cboSubProyecto` | Selector desplegable (`Select2`) | No | Catálogo de Subproyectos activos de Planta Fija | Permite seleccionar una especialidad o proyecto técnico para acotar la búsqueda. |
| `cboEecc` | Selector desplegable (`Select2`) | No | Catálogo de Contratas (COBRA, DOMINION, LARI, etc.) | Filtra las órdenes asociadas a una empresa colaboradora específica. |
| `cboFase` | Selector desplegable (`Select2`) | No | Fases anuales presupuestales | **Preselecciona por defecto la fase actual 2026**. Permite cambiar a fases anteriores para auditoría histórica. |
| `cboZonal` | Selector desplegable (`Select2`) | No | Catálogo de zonales territoriales técnicas | Filtra por demarcación geográfica (LIMA OESTE, TRUJILLO, LIMA ESTE, etc.). |
| `cboMesPrevisto` | Selector desplegable (`Select2`) | No | Meses del calendario (`ENE` a `DIC`) | Filtra según el mes de ejecución programado. |
| `cboAnio` | Selector desplegable (`Select2`) | No | Serie anual cronológica | Filtra según el año de registro del proyecto. |
| `btnBuscar` | Botón de acción principal | Sí | Estilo corporativo azul con texto `"Buscar"` | Dispara la consulta combinando los filtros activos y recarga la grilla interactiva. |

### 5.2 Controles Utilitarios de Cabecera de la Grilla

| Control UI | Tipo de Componente | Función Operativa | Comportamiento en Pantalla |
| :--- | :--- | :--- | :--- |
| `txtBuscarRegistros` | Cuadro de texto con lupa | Búsqueda reactiva instantánea | Filtra en caliente sobre todas las columnas visibles con tiempo de respuesta inmediato. |
| `cboPaginacion` | Selector de filas | Control de paginado en pantalla | Opciones: **15 filas (por defecto)**, 30 filas, 45 filas o `"Todo"`. |
| `btnPrint` | Botón de acción | Vista de impresión | Abre el diálogo de impresión del navegador con estilos CSS limpios optimizados para hoja membretada. |
| `btnFullScreen` | Botón de acción | Pantalla completa | Alterna la visualización de la grilla ocupando todo el monitor y ocultando temporalmente la cabecera del portal. |
| `btnExportExcel` | Botón de acción | Exportación de datos | Genera y descarga un archivo `.xlsx` estructurado con la totalidad de registros que coinciden con los filtros vigentes. |

### 5.3 Grilla Principal de 14 Columnas TO BE (`tblBandejaPreAprob`)

| N° | Cabecera Oficial | Identificador UI | Tipo de Visualización | Formato / Valores Permitidos | Regla de Presentación |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | `ACCIÓN` | `btnAccionPreAprobar` | Botón circular con ícono check | Clic habilitado | Columna sin rótulo visible en cabecera. Dispara el flujo de pre-aprobación formal en `HU-FIJ-218`. |
| 2 | `PO` | `lblPo` | Texto alfanumérico | `AAAA-NNNNNNNNN` (ej. `2020-011301193`) | Código unívoco de la Petición de Trabajo de materiales. Inmutable. |
| 3 | `ITEM PLAN` | `lblItemPlan` | Texto alfanumérico | 13 caracteres (ej. `19-0111100492`) | Identificador del proyecto de despliegue en Planta Fija. |
| 4 | `MONTO MAT` | `lblMontoMat` | Importe numérico | Moneda con decimales: `S/ #,##0.00` | Valorización económica acumulada de los materiales formulados. |
| 5 | `SUB PROY` | `lblSubProy` | Texto estándar | Nombre de subproyecto (ej. `PARTICIONES SATURACION`) | Especialidad técnica de la red de acceso. |
| 6 | `ZONAL` | `lblZonal` | Texto estándar | Zonal territorial (ej. `LIMA OESTE`) | Ámbito geográfico técnico. |
| 7 | `EECC` | `lblEecc` | Texto estándar | Razón social de la contrata | Empresa encargada del despliegue en campo. |
| 8 | `FASE` | `lblFase` | Numérico | Año presupuestal (ej. `2026`) | Ejercicio presupuestal al que se imputa la obra. |
| 9 | `FEC SOL.` | `lblFecSol` | Fecha y hora | `DD/MM/AAAA HH:MM:SS` | Marca de tiempo oficial de creación de la solicitud. |
| 10 | `TPO. ESP` | `lblTpoEsp` | Texto / Horas | `HHH:MM` (ej. `838:59`) | Horas transcurridas de espera en bandeja desde su solicitud. |
| 11 | `MES. PREVISTO` | `lblMesPrevisto` | Texto estándar | Mes en 3 letras (`ENE` .. `DIC`) | Mes proyectado para el uso de los materiales. |
| 12 | `AÑO. PREVISTO` | `lblAnioPrevisto` | Numérico | Año proyectado (ej. `2026`) | **Cabecera corregida Poka-Yoke** sin caracteres corruptos. |
| 13 | `AREA` | `lblArea` | Texto estándar | Código de especialidad (`MAT_COAX`, `MAT_FO`) | Familia de materiales de la orden. |
| 14 | `ESTADO` | `bdgEstado` | Badge semántico | `Pendiente` / `Registrado` | Estado operativo de la orden en esta bandeja. |

---

## 6. Reglas de Negocio Oficiales

| Código Regla | Nombre Oficial | Condición Operativa y Comportamiento en la HU |
| :--- | :--- | :--- |
| `RN-GLO-001` | Inmutabilidad de Identificadores y Auditoría | Los códigos de orden (`PO`) e `ITEM PLAN` son estrictamente inmutables durante la visualización, filtrado y exportación. No pueden alterarse bajo ninguna circunstancia. |
| `RN-GLO-002` | Segregación de Funciones y Tenencia (SoD) | La consola `/preAprob` está habilitada únicamente para operadores internos autorizados de Telefónica (Permiso ID `12`). Las empresas colaboradoras (EECC) tienen bloqueo perimetral absoluto. |
| `RN-FIJ-005` | Verificación Presupuestal Previa | Las órdenes desplegadas en esta bandeja corresponden a materiales que requieren evaluación y verificación presupuestal previa para garantizar respaldo financiero antes de su pase a aprobación CAPEX. |
| `RN-FIJ-029` | Precondición de Orden de Compra y Materiales | Las órdenes visibles en esta bandeja deben contar con solicitud de Orden de Compra (OC) registrada y operar exclusivamente sobre partidas de materiales (`MAT`). |

---

## 7. Catálogo Oficial de Mensajes

| Código Mensaje | Tipo | Texto Oficial del Mensaje | Contexto de Presentación en Pantalla |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-632` | Error / Seguridad | *"Acceso denegado: El usuario no cuenta con el permiso para la Bandeja de Pre Aprobación."* | Se despliega al detectar intento de acceso de contratas EECC o usuarios sin Permiso ID `12`. |
| `MSG-FIJ-631` | Advertencia | *"Su sesión ha caducado, actualizar la página"* | Notificación emitida si la sesión del operador expira mientras interactúa con los filtros o la grilla. |
| `MSG-FIJ-INF-001` | Informativo | *"No se encontraron órdenes de materiales que cumplan con los criterios de búsqueda seleccionados."* | Desplegado en el cuerpo de la grilla cuando la búsqueda no arroja registros coincidentes. |

---

## 8. Diagrama de Flujo de Interacción Funcional

```mermaid
flowchart TD
    Start(["🟢 Gestor TDP navega a /preAprob"]) --> CheckRole{"¿Cuenta con Permiso DB ID 12?<br/>(RN-GLO-002 / SoD)"}
    
    CheckRole -- No (EECC o No Autorizado) --> BlockAccess["🔴 MSG-FIJ-632: Acceso Denegado<br/>Bloqueo y registro de seguridad"]
    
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

## 9. Interacción con Historias Hermanas y Dependencias

```
┌─────────────────────────────────────────────────────────────────┐
│ HU-USR-001: Autenticación, JWT Scopes y Perfilamiento           │
└────────────────────────────────┬────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-217: Consulta y Filtrado en Bandeja de Pre-Aprobación    │
│ • Consola /preAprob con 6 filtros superiores depurados          │
│ • Grilla interactiva de 14 columnas TO BE (solo materiales)     │
│ • Búsqueda rápida reactiva y exportación a Excel                │
└────────────────────────────────┬────────────────────────────────┘
                                 │ (Clic en botón circular Columna 1)
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-218: Pre-Aprobación Transaccional y Reasignación SAP     │
│ • Modal de advertencia y confirmación ("Asegurese de validar")  │
│ • Mutación de estado a "PRE-APROBADO"                           │
│ • Reasignación automática de Elemento PEP 2 y Grafo SAP         │
└────────────────────────────────┬────────────────────────────────┘
                                 │
                                 ▼ (Triple Condición Cumplida)
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-211 / HU-FIJ-213: Bandeja de Aprobación CAPEX (/liqui)   │
│ • Visualización de la orden habilitada con PEP 2 y Grafo        │
│ • Gestor asigna Vale de Reserva (7 dígitos) y pase a "EN OBRA"  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 10. Evidencias Visuales de Referencia (Assets Locales)

### 10.1 Panel Superior de Filtros Multicriterio
La siguiente evidencia ilustra el panel de filtros y los controles de cabecera de la consola:

![Panel de Filtros Superiores](assets/Filtros.png)

*Figura 1: Panel superior con selectores multicriterio (`cboSubProyecto`, `cboEecc`, `cboFase` preseleccionado en 2026, `cboZonal`, `cboMesPrevisto`, `cboAnio`), botón `"Buscar"`, paginador de 15 filas, buscador reactivo y utilitarios de exportación.*

### 10.2 Grilla Principal de Órdenes Pendientes
La siguiente evidencia muestra el listado de órdenes con la acción de pre-aprobación en la primera columna:

![Grilla Principal de Bandeja Pre-Aprobación](assets/Grilla%20Principal.png)

*Figura 2: Grilla interactiva de órdenes de trabajo de materiales pendientes. Se aprecia la primera columna con el botón circular de check para disparar la pre-aprobación hacia `HU-FIJ-218`, los importes valorizados y la información técnica asociada.*
