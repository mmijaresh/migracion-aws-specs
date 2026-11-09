---
flow_id: "FL-FIJ-RT-REPESTATUSOBRASPUB"
name: "Reporte de Estatus de Obras Públicas"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Reportes de Obras Públicas"
  priority: "Major"
  labels: ["fija", "reportes", "obras_publicas", "convenios"]
  child_stories:
    - "HU-FIJ-REP-OPUB-01"
    - "HU-FIJ-REP-OPUB-02"
legacy_trace:
  route: "/reporteestatusobraspublicas"
  permission_db_id: 100
  controller: "cf_reportes_v/C_reporte_obras_publicas.php"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_reporteestatusobraspublicas.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-REP-001"
  - "RN-FIJ-REP-002"
---

# Reporte de Estatus de Obras Públicas (`/reporteestatusobraspublicas`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPESTATUSOBRASPUB`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_reportes_v/C_reporte_obras_publicas.php`  
> **Permiso ID:** `100` (`Reporte Obras Publicas`, Menú Principal: Reportes) | **Ruta:** `/reporteestatusobraspublicas`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-REP-OPUB-01`, `HU-FIJ-REP-OPUB-02`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-REP-001`, `RN-FIJ-REP-002`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Proveer a la Gerencia de Despliegue de Red Fija, Gestores de Convenios Públicos y Auditores Financieros una consola analítica para el control presupuestal y liquidación económica de convenios de infraestructura celebrados con entidades del sector público (ministerios, municipalidades, gobiernos regionales). El módulo consolida costos acumulados de materiales y mano de obra (MO), órdenes de pago (OP) gravadas sin IGV, montos adjudicados por convenio y saldos pendientes por liquidar, permitiendo la descarga estructurada en hoja de cálculo.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Obra (TDP) | Jefe de Obra EECC | Validador PQT | HubLean Core (Sistema Orquestador) |
|---|---|---|---|---|
| Consulta y filtrado de convenios públicos | **R** (Responsable) | **C** (Consultado) | **I** (Informado) | **A** (Ejecutor) |
| Verificación de costos y órdenes de pago | **R** (Responsable) | **C** (Consultado) | **A** (Validador) | **I** (Informado) |
| Liquidación financiera y conciliación de saldos | **A** (Auditor) | **I** (Informado) | **C** (Consultado) | **R** (Generador) |
| Exportación de indicadores a hoja de cálculo | **R** (Ejecutor) | **I** (Destinatario) | **I** (Informado) | **A** (Servidor de Archivos) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos Previos y Sesión Activa
1. **Autenticación en la Plataforma:** Disponer de una sesión válida en el sistema corporativo.
2. **Asignación de Permiso:** Contar con el Permiso ID `100` habilitado en el árbol de seguridad del perfil activo.
3. **Existencia de Convenios Públicos:** Obras registradas bajo subproyectos de la línea de Obras Públicas.

### 2.2 Catálogos de Dominio Utilizados
- **Catálogo de Subproyectos:** Líneas técnicas de Obras Públicas en Red Fija.
- **Catálogo de Jefaturas Zonales:** Jurisdicciones territoriales supervisoras.
- **Fases Presupuestales:** Años fiscales y períodos de planificación de infraestructura.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Consulta Analítica y Filtrado de Convenios
1. **Acceso al Tablero:** El operador ingresa a la consola desde el menú de reportes de Obras Públicas.
2. **Selección de Parámetros:** Define subproyecto, jefatura zonal y fase presupuestal.
3. **Consolidación de Métricas:** El sistema compila costos de materiales, mano de obra y órdenes de pago emitidas.
4. **Despliegue de Resultados:** Se renderiza la grilla analítica con las 13 columnas contables oficiales.

### 3.2 Exportación a Hoja de Cálculo
1. **Solicitud de Descarga:** El usuario acciona el botón de exportación.
2. **Generación del Dataset:** El motor estructura la relación completa de convenios con sus importes brutos y saldos.
3. **Entrega de Archivo:** El navegador recibe el archivo binario para control y auditoría.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Secuencia Operativa

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor de Obra TDP
    participant UI as Consola Web (v_reporte_obras_publicas)
    participant Ctrl as Controlador (C_reporte_obras_publicas)
    participant Model as Modelo de Consulta (m_consulta)
    participant Repositorio as Almacen de Datos Transaccional

    Operador->>UI: Accede a ruta /reporteestatusobraspublicas
    UI->>Ctrl: Iniciar vista y verificar credenciales RBAC
    Ctrl->>Model: Consultar catalogos de subproyecto, jefatura y fase
    Model->>Repositorio: Extraer listas de referencia activas
    Repositorio-->>Model: Retorna listas de convenios y zonas
    Model-->>Ctrl: Informacion de inicializacion
    Ctrl-->>UI: Renderizar filtros y grilla base
    
    Operador->>UI: Aplicar criterios de busqueda y filtrar
    UI->>Ctrl: Remitir filtros de consulta
    Ctrl->>Model: Ejecutar agregacion de costos y saldos de obras publicas
    Model->>Repositorio: Consultar valorizaciones y ordenes de pago
    Repositorio-->>Model: Matriz contable liquidada
    Model-->>Ctrl: Registros consolidados
    Ctrl-->>UI: Renderizar grilla de 13 columnas contables
    
    opt Exportacion a Hoja de Calculo
        Operador->>UI: Presionar boton de exportacion
        UI->>Ctrl: Solicitar generacion de archivo estructurado
        Ctrl->>Model: Extraer universo detallado de convenios
        Model-->>Ctrl: Dataset completo
        Ctrl-->>UI: Entregar enlace de descarga directa
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Controles de Formulario y Acciones
| Componente UI | Identificador DOM | Tipo de Control | Catálogo / Datos | Comportamiento y Validación |
|---|---|---|---|---|
| **Selector de Subproyecto** | `#selectSubproyecto` | Dropdown Select | Subproyectos Obras Públicas | Permite acotar la consulta a un subproyecto específico. |
| **Selector de Jefatura** | `#selectJefatura` | Dropdown Select | Jefaturas Zonales | Filtra por circunscripción territorial supervisora. |
| **Selector de Fase** | `#selectFase` | Dropdown Select | Fases Presupuestales | Selecciona el año presupuestal de la obra. |
| **Botón Filtrar** | `#btnFiltrar` | Botón Primario | Disparador de Búsqueda | Ejecuta la consolidación contable de los convenios públicos. |
| **Botón Exportar** | `#btnExportar` | Botón Secundario | Disparador de Exportación | Genera y descarga el archivo consolidado en hoja de cálculo. |
| **Grilla de Convenios** | `#tablaObrasPublicas` | Grilla Dinámica | Renderizado Dinámico | Visualiza la matriz contable de 13 columnas con subtotales y saldos. |

### 5.2 Estructura de la Grilla Contable (13 Columnas Oficiales)
| Nº | Columna de la Grilla | Tipo de Dato | Descripción Operativa de Negocio |
|:---:|:---|:---:|:---|
| 1 | `Subproyecto` | Texto | Descripción del subproyecto de Obras Públicas. |
| 2 | `Itemplan` | Alfanumérico (13) | Código identificador unívoco de la obra. |
| 3 | `Fase` | Texto / Año | Año presupuestal asignado a la obra. |
| 4 | `Jefatura` | Texto | Jefatura zonal responsable de la supervisión. |
| 5 | `Costo Total MAT` | Numérico / Moneda | Monto acumulado de órdenes de compra de materiales. |
| 6 | `Costo Total MO` | Numérico / Moneda | Monto acumulado de órdenes de compra de mano de obra. |
| 7 | `Costo de Obra` | Numérico / Moneda | Suma consolidada del costo operativo de la obra. |
| 8 | `OP Gravada Sin IGV` | Numérico / Moneda | Orden de Pago gravada exenta de IGV. |
| 9 | `OP Gravada Red Sin IGV` | Numérico / Moneda | Orden de Pago gravada de red sin IGV. |
| 10 | `Costo Adjudicado Obra` | Numérico / Moneda | Monto total adjudicado por convenio público. |
| 11 | `IGV` | Numérico / Moneda | Impuesto General a las Ventas correspondiente. |
| 12 | `Importe Total` | Numérico / Moneda | Importe bruto total del convenio público. |
| 13 | `Saldo` | Numérico / Moneda | Saldo financiero pendiente por liquidar en el convenio. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva o credenciales expiradas | `MSG-FIJ-001` | `REDIRECT_LOGIN` | Seguridad / Control de Acceso | Redirección forzosa al formulario de autenticación | "Sesión caducada. Por favor inicie sesión nuevamente." |
| Usuario sin Permiso DB 100 asignado | `MSG-FIJ-002` | `UNAUTHORIZED_ACCESS` | Seguridad / Gobernanza RBAC | Denegación de acceso y redirección a login | "Acceso denegado: No cuenta con permisos para acceder a esta opción." |
| Consulta sin registros coincidentes | `MSG-FIJ-003` | `NO_DATA_FOUND` | Gestión de Convenios | Muestra notificación informativa en la cabecera | "No se encontraron obras públicas para los filtros seleccionados." |
| Fallo al generar archivo de exportación | `MSG-FIJ-004` | `EXPORT_ERROR` | Soporte Técnico / TI | Interrumpe la descarga y emite alerta visual | "Error al generar archivo de reporte de obras públicas." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Integral de Operaciones):** Todo acceso a la consola y consumo de sus servicios analíticos debe registrar marca temporal y usuario en la bitácora del sistema.
* **RN-GLO-002 (Prerrequisito de Autenticación y Rol Activo):** El acceso al módulo exige validación activa de sesión y posesión del Permiso DB `100` en el árbol de seguridad.
* **RN-FIJ-REP-001 (Consolidación Contable de Convenios Públicos):** El saldo financiero de cada convenio se determina deduciendo del importe adjudicado total los costos acumulados de materiales, mano de obra y órdenes de pago gravadas.
* **RN-FIJ-REP-002 (Integridad Temporal de Reportes Contables):** Las consultas analíticas de Obras Públicas deben reflejar los importes actualizados a la fecha de corte para garantizar la conciliación fiscal con los organismos del Estado.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta Analítica de Convenios de Obras Públicas [HU-FIJ-REP-OPUB-01]
* **Propósito Operativo:** Proveer una matriz de seguimiento contable y liquidación de convenios públicos por subproyecto, jefatura y fase presupuestal.
* **Criterios de Entrada:** Selección voluntaria de parámetros de búsqueda en la cabecera de la consola.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar credenciales de usuario y permisos en el árbol de seguridad.
  - Consolidar costos de materiales, mano de obra y órdenes de pago emitidas.
  - Computar el saldo financiero pendiente de liquidación.
  - Renderizar la grilla `#tablaObrasPublicas` con 13 columnas contables oficiales y fila de totales generales.
* **Resultado y Efecto de Negocio:** Visibilidad integral de los compromisos y saldos en convenios de infraestructura con el sector público.
* 📌 *Traza Legacy de Verificación:* Endpoint `/reporteestatusobraspublicas` (método `index()`) en `controllers/cf_reportes_v/C_reporte_obras_publicas.php`.

#### Capacidad 2: Extracción y Descarga de Detalle Contable en Hoja de Cálculo [HU-FIJ-REP-OPUB-02]
* **Propósito Operativo:** Generar reportes estructurados en hoja de cálculo para auditoría y rendición de cuentas ante organismos públicos.
* **Criterios de Entrada:** Clic sobre el disparador de exportación tras aplicar los filtros de consulta.
* **Lógica de Decisión y Reglas de Negocio:**
  - Compilar el universo de convenios públicos coincidentes con los criterios activos.
  - Mapear las 13 columnas contables oficiales con formatos numéricos estandarizados.
  - Servir el archivo binario para guardado directo en el navegador del operador.
* **Resultado y Efecto de Negocio:** Disponibilidad de expedientes estructurados de auditoría para comités de fiscalización financiera.
* 📌 *Traza Legacy de Verificación:* Métodos de exportación en `controllers/cf_reportes_v/C_reporte_obras_publicas.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Comités de Rendición de Cuentas:** Conciliación de saldos y presentación de informes ante municipalidades y entidades públicas.
2. **Liquidación Financiera y Cierre Contable:** Regularización de órdenes de pago pendientes y balance final de convenios de infraestructura.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Consulta Exitosa de Convenios de Obras Públicas (Happy Path)
* **Dado que** un Gestor de Obra con Permiso DB `100` accede a la ruta `/reporteestatusobraspublicas`,
* **Cuando** selecciona parámetros de subproyecto y pulsa *"Filtrar"*,
* **Entonces** el sistema compila los costos de obra, órdenes de pago y saldos, desplegando la grilla contable con las 13 columnas oficiales.

#### Escenario 2: Exportación de Indicadores Contables a Hoja de Cálculo
* **Dado que** la consulta despliega convenios públicos activos,
* **Cuando** el usuario acciona el botón de exportación,
* **Entonces** el sistema genera y descarga un archivo estructurado con las 13 columnas oficiales de trazabilidad financiera.
