---
flow_id: "FL-FIJ-RT-GETREPORTEROBOT"
name: "Reporte Robot Cotización"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 323
permission_parent_id: 230
module_id: 2
route: "/getReporteRobot"
legacy_controller: "cf_cotizacion/C_reporte_robot"
legacy_view: "vf_cotizacion/v_reporte_robot"
legacy_model: "mf_cotizacion/m_cotizacion_alcance_robot"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-041"
participants:
  - "OPERADOR ROBOT RPA (ID: 105)"
  - "GESTOR DE OBRA (ID: 92)"
  - "VALIDADOR PQT (ID: 51)"
  - "GESTOR VR (ID: 78)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-015"
  - "RN-FIJ-016"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
---

# Reporte Robot Cotización (`/getReporteRobot`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETREPORTEROBOT`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_reporte_robot.php`  
> **Permiso ID:** `323` (Padre: `230`, Módulo: `2`) | **Ruta:** `/getReporteRobot`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-041`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-015`, `RN-FIJ-016`, `RN-FIJ-017`, `RN-FIJ-018`, `RN-FIJ-019`, `RN-FIJ-020`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo del Proceso y Bounded Context
El módulo **Reporte Robot Cotización** (`/getReporteRobot`) es la consola técnica, analítica y de diagnóstico encargada de la simulación masiva, supervisión de rendimiento y auditoría de cotizaciones automatizadas por bots RPA para solicitudes de Red Fija y Sisegos.

Permite a los operadores de automatización RPA, administradores y gestores de obra ingresar planillas Excel con solicitudes de estudio comercial (hasta un tope normativo de 500 registros por lote), contrastar la factibilidad técnica contra catálogos maestros y precios baremos, desplegar métricas consolidadas de efectividad y quiebres en grilla interactiva, y exportar reportes detallados para calibración continua de los algoritmos de automatización.

### 1.2 Límites y Fronteras Operativas
- **Inicio del Flujo:** Autenticación con Permiso DB 323 y carga de planilla Excel en `/getReporteRobot`.
- **Fin del Flujo:** Renderizado de la grilla con métricas de cotización estimada y quiebres tipificados, o descarga del informe analítico en Excel.

### 1.3 Gobernanza y Matriz RACI
| Rol / Actor | R (Responsible) | A (Accountable) | C (Consulted) | I (Informed) | Responsabilidad en el Proceso |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Operador Robot RPA [ID: 105] / Administrador** | **X** | **X** | | | Prepara lotes, ejecuta simulaciones y analiza causas de quiebre. |
| **Gestor de Obra TDP [ID: 92] / Validador PQT [ID: 51]** | | | **X** | **X** | Monitorea volúmenes procesados y tasa de éxito de la automatización. |
| **Sistema PlanObra / Core Fija** | | | | **X** | Valida tope de 500 filas, calcula baremos y compila dataset analítico. |

### 1.4 Mapeo de Roles y Permisos RBAC
- **Permiso Específico:** `ID: 323` (`Reporte Robot Cotización`).
- **Permiso Agrupador Padre:** `ID: 230` (Gestión de Cotizaciones).
- **Módulo Funcional:** `ID: 2` (Plan de Obra / Red Fija).

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas
1. Operador autenticado en la plataforma con Permiso DB 323 asignado.
2. Archivo en formato Excel (`.xls`, `.xlsx`) con estructura de solicitudes conforme.
3. Cantidad de registros en la planilla no mayor a 500 filas (`RN-FIJ-015`).

### 2.2 Catálogo de Tipologías de Quiebre y Parámetros de Simulación
- **Tope de Ingesta:** Límite máximo de 500 registros por transacción para prevenir sobrecarga de memoria en el servidor PHP.
- **Catálogo de Quiebres RPA (`RN-FIJ-016`):**
  - `QUIEBRE_MDF_NO_PARAMETRIZADO`: Central telefónica no localizada en `pqt_central`.
  - `QUIEBRE_SIN_COBERTURA_DISPERSION`: Ausencia de terminales ópticos en radio de cobertura.
  - `QUIEBRE_PARTIDA_INEXISTENTE`: Partida baremada no homologada para el subproyecto.

### 2.3 Matriz de Transición de Estados
| Estado Origen | Evento / Acción | Estado Destino | Naturaleza Operativa |
| :--- | :--- | :--- | :--- |
| Solicitud en archivo | Simulación con baremo conforme | `SIMULADO / EXITOSO` | Presupuesto valorizado correctamente sin anomalías de catálogos. |
| Solicitud en archivo | Central ausente o baremo no encontrado | `QUIEBRE / FALLA` | Registro segregado como quiebre para optimización de scripts. |
| Lote en evaluación | Fin de procesamiento del archivo | `REPORTE EMITIDO` | Grilla compilada con métricas globales y descarga habilitada. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad 1: Carga de Planilla de Solicitudes y Control de Límites
1. El operador ingresa a `/getReporteRobot`.
2. Selecciona la planilla Excel con solicitudes de cotización mediante el control de carga.
3. El sistema evalúa la cantidad total de filas (`RN-FIJ-015`). Si excede los 500 registros, cancela el proceso y emite la alerta `MSG-FIJ-833`.
4. Si el conteo es conforme ($\le 500$), habilita el botón "Generar Cotizaciones Robot".

### 3.2 Modalidad 2: Simulación de Cotización y Cálculo de Baremos
1. El usuario acciona "Generar Cotizaciones Robot" (`getDataCotizacion`).
2. El backend procesa el archivo en memoria y cruza el alcance técnico contra la tabla maestra de baremos.
3. Calcula de forma individual los subtotales estimados de Mano de Obra y Materiales.
4. Renderiza la grilla interactiva `#data-table` discriminando registros exitosos frente a quiebres.

### 3.3 Modalidad 3: Diagnóstico de Quiebres y Exportación de Resultados
1. El operador analiza las causales de error desplegadas en la grilla.
2. Aplica filtros rápidos para aislar inconsistencias por central o por partida.
3. Pulsa el botón "Exportar a Excel" para descargar el informe consolidado con todas las columnas de diagnóstico y montos calculados.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Acceso a Consola Reporte Robot"]) --> Auth["Verificar Autenticación y Perfil de Operador RPA"]
    Auth --> CargarArchivo["Seleccionar Archivo Excel de Solicitudes"]
    CargarArchivo --> EnviarSimulacion["Pulsar Generar Cotizaciones Robot"]
    
    EnviarSimulacion --> ValidarTope{"¿Cantidad de Filas > 500 Registros? (RN-FIJ-015)"}
    
    ValidarTope -- "Sí: Excede Límite" --> RechazarCarga["Emitir Alerta MSG-FIJ-833: Límite Máximo 500 Filas"]
    RechazarCarga --> CargarArchivo
    
    ValidarTope -- "No: Cantidad Conforme" --> EjecutarSimulacion["Simular Asignación de Partidas y Baremos en Base de Datos"]
    EjecutarSimulacion --> CompilarResultados["Segregar Cotizaciones Exitosas vs Quiebres RPA"]
    CompilarResultados --> RenderGrilla["Desplegar Grilla Interactiva #data-table con Métricas"]
    
    RenderGrilla --> EvaluacionOperador{"¿Acción Requerida por el Operador?"}
    
    EvaluacionOperador -- "Exportar Reporte" --> GenerarExcel["Compilar Dataset Completo y Descargar Archivo Excel"]
    GenerarExcel --> FinReporte(["🔴 Fin: Reporte Tabular Descargado"])
    
    EvaluacionOperador -- "Auditar Quiebres" --> AnalizarFallas["Filtrar Registros No Cotizables para Calibración RPA"]
    AnalizarFallas --> FinAuditoria(["🔴 Fin: Diagnóstico de Quiebres Concluido"])
```

### 4.2 Diagrama de Secuencia E2E de Simulación Robot
```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador RPA / Administrador
    participant UI as Consola Web (/getReporteRobot)
    participant Backend as Servidor Backend HubLean
    participant Parser as Motor de Lectura Excel
    participant DB as Repositorio Base de Datos Transaccional

    Operador->>UI: Accede a la consola /getReporteRobot
    UI->>Backend: Verificar sesión activa y privilegios de simulación robot
    Backend->>DB: Consultar credenciales en módulo paquetizado
    DB-->>Backend: Permiso 323 confirmado
    Backend-->>UI: Renderizar interfaz de carga de solicitudes
    
    Operador->>UI: Carga archivo Excel y pulsa "Generar Cotizaciones Robot"
    UI->>Backend: Enviar archivo multipart (getDataCotizacion)
    Backend->>Parser: Parsear hoja de cálculo y contar filas
    Parser-->>Backend: Retornar conteo de registros
    
    alt Filas > 500 Registros
        Backend-->>UI: Retornar excepción MSG-FIJ-833 (Límite superado)
        UI-->>Operador: Mostrar alerta de rechazo por exceso de filas
    else Filas <= 500 Registros
        Backend->>DB: Consultar baremos, precios unitarios y centrales
        DB-->>Backend: Retornar datos maestros de costeo
        Backend->>Backend: Calcular importes estimados MO/MAT y clasificar quiebres
        Backend-->>UI: Retornar grilla compilada con indicadores
        UI-->>Operador: Desplegar grilla interactiva #data-table y habilitar exportación
    end

    opt Exportación de Resultados
        Operador->>UI: Pulsa "Exportar a Excel"
        UI->>Backend: Solicitar sábana analítica de resultados
        Backend->>Backend: Compilar libro Excel con diagnósticos
        Backend-->>UI: Descargar archivo Excel consolidado
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes de Formulario y Controles UI
- `fileExcel`: Control input de tipo archivo para adjuntar la planilla de solicitudes (`.xls`, `.xlsx`).
- `btnGenerar`: Botón disparador de la simulación asíncrona hacia el backend.
- `#data-table`: Grilla interactiva de visualización de resultados, costos valorizados y motivos de quiebre.
- `btnExportar`: Disparador de compilación y descarga del reporte tabular en formato Excel.

### 5.2 Controladores, Vistas y Modelos Backend
- **Controlador Legacy:** `cf_cotizacion/C_reporte_robot.php`
- **Vista Legacy:** `vf_cotizacion/v_reporte_robot.php`
- **Modelo SQL Legacy:** `mf_cotizacion/m_cotizacion_alcance_robot.php`
- **Operaciones:**
  - `index()`: Valida sesión, permisos y renderiza la pantalla principal.
  - `getDataCotizacion()`: Procesa la planilla, aplica la restricción de 500 filas, ejecuta el costeo y genera la grilla `#data-table`.

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Caducidad de la sesión activa del usuario | `MSG-FIJ-831` | `Sesión de usuario caducada` | Seguridad y Accesos | Redirige al login bloqueando operaciones transaccionales | "Su sesión ha caducado. Recargue la página y vuelva a iniciar sesión." |
| Perfil sin permiso asignado para reporte robot | `MSG-FIJ-832` | `Perfil sin privilegios para reporte robot` | Seguridad y Accesos | Deniega el acceso a la consola analítica | "Acceso denegado: Se requiere Permiso DB 323 para consultar el reporte robot de cotización." |
| Cantidad de filas superior a 500 en archivo | `MSG-FIJ-833` | `Límite de 500 registros superado` | Validación Funcional | Interrumpe la simulación y emite alerta obligatoria | "La cantidad de registros en el archivo excede el límite máximo permitido de 500 filas." |
| Archivo corrupto o sin estructura tabular válida | `MSG-FIJ-834` | `Estructura o extensión de archivo inválida` | Validación Funcional | Cancela la lectura y exige verificar formato | "El archivo cargado no contiene un formato Excel válido o la hoja se encuentra vacía." |
| Fallo en la comunicación con la base de datos | `MSG-FIJ-835` | `Falla de comunicación con base de datos` | Soporte Técnico / Base de Datos | Emite alerta de error y preserva la pantalla | "Hubo problemas al consultar la base de datos para la simulación de cotizaciones." |
| Simulación masiva completada satisfactoriamente | `MSG-FIJ-836` | `Simulación concluida con éxito` | Gestión de Operaciones | Renderiza la grilla y habilita descarga Excel | "Simulación de cotizaciones robot completada con éxito. Se desplegó el reporte de resultados." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

- **RN-GLO-001 (Control de Acceso RBAC por Módulo):** El acceso a la consola exige autenticación activa y asignación del Permiso DB 323 bajo el permiso agrupador 230.
- **RN-GLO-002 (Trazabilidad y Auditoría de Simulaciones):** Cada corrida masiva debe registrar usuario, fecha/hora y nombre de archivo en bitácoras pasivas.
- **RN-FIJ-001 (Invariante de Estados de Itemplan):** Las simulaciones operan analíticamente sin mutar directamente estados de obras en producción.
- **RN-FIJ-002 (Control de Presupuesto y Baremos):** Los importes simulados se calculan estrictamente contra los precios unitarios y baremos normativos vigentes.
- **RN-FIJ-015 (Restricción de Tamaño Máximo de Lote):** Ningún archivo puede contener más de 500 filas de solicitudes para prevenir bloqueos por sobrecarga.
- **RN-FIJ-016 (Auditoría y Clasificación de Quiebres RPA):** Cada registro no cotizable debe tipificarse con un código de quiebre específico para calibrar los bots.
- **RN-FIJ-017 (Carácter Informativo y de Simulación):** La consola opera como simulador analítico y generador de métricas; no persiste obras vivas sin pasar por ingesta formal.
- **RN-FIJ-018 (Consistencia de Centrales MDF):** La simulación valida la existencia de la central telefónica asignada en el catálogo maestro `pqt_central`.
- **RN-FIJ-019 (Integridad de Totales Simulados):** El costo total simulado equivale exactamente a la suma de costo de materiales más costo de mano de obra.
- **RN-FIJ-020 (Exportabilidad Completa de Diagnósticos):** El reporte descargable en Excel debe preservar el diagnóstico y motivo de cada quiebre detectado.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente flujo se descompone en 1 historia atómica:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consola de Logs, Análisis de Quiebres y Métricas Robot RPA [HU-FIJ-041]
* **Propósito Operativo:** Proveer una consola interactiva para simular cotizaciones automatizadas en lote a partir de archivos Excel (máximo 500 filas), evaluar quiebres por incompatibilidad de catálogos, desplegar métricas en grilla reactiva y exportar reportes para optimización del robot RPA.
* **Criterios de Entrada:** Usuario autenticado con rol de Operador RPA / Administrador y Permiso DB 323. Archivo Excel con hasta 500 solicitudes cargado en formulario.
* **Lógica de Decisión:** Valida tope de 500 filas, parsea campos, cruza datos con baremos de base de datos, clasifica solicitudes cotizadas y quiebres, renderiza grilla `#data-table` con indicadores de efectividad y permite la descarga tabular del informe.
* **Resultado y Efecto:** Despliegue de métricas de simulación robot, reporte de quiebres y exportación de archivo Excel.
* 📌 *Traza Legacy:* Reemplaza `cf_cotizacion/C_reporte_robot/index`, `getDataCotizacion` y la vista `v_reporte_robot.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Módulo de Mantenimiento de Motivos de Quiebre:** Consume los quiebres detectados para retroalimentar las reglas de negocio del bot.
2. **Consola de Carga Masiva Robot (`/getCargaArchivoRobot`):** Recibe las planillas depuradas para la inserción definitiva de cotizaciones.
3. **Tableros de Productividad RPA:** Consolida las tasas de éxito y tiempos de respuesta de la automatización de cotizaciones.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Simulación Exitosa de Lote de Cotizaciones (Happy Path)**
  * **Dado que** el Operador RPA accede con Permiso DB 323 a `/getReporteRobot`,
  * **Cuando** carga un archivo Excel con 200 solicitudes y pulsa "Generar Cotizaciones Robot",
  * **Entonces** el sistema ejecuta la simulación contra baremos, emite `MSG-FIJ-836` y despliega en `#data-table` el resumen de cotizaciones calculadas y quiebres.

* **Escenario 2: Bloqueo por Superar el Límite de 500 Registros (Excepción)**
  * **Dado que** el usuario intenta subir un archivo con 650 filas de solicitudes,
  * **Cuando** se valida la cantidad de registros en backend,
  * **Entonces** el sistema cancela la ejecución, emite el mensaje de validación `MSG-FIJ-833` y no ejecuta consultas a base de datos.

* **Escenario 3: Exportación de Resultados y Detalle de Quiebres a Excel**
  * **Dado que** la simulación ha finalizado y se muestran resultados en la grilla,
  * **Cuando** el operador pulsa el botón de exportación,
  * **Entonces** el sistema compila la hoja de cálculo conteniendo la totalidad de solicitudes evaluadas con sus montos calculados o causas de quiebre y descarga el archivo.

---

## 9. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :--- | :--- | :--- | :--- |
| `1.0.0` | 2026-10-19 | Antigravity AI / Validador CoE | Reestructuración canónica integral a 8 secciones según SKILL.md: matriz RACI, precondiciones con tope de 500 filas (`RN-FIJ-015`), catálogo de quiebres RPA (`RN-FIJ-016`), modalidades 3.1 a 3.3, diagramas Mermaid con lenguaje 100% de negocio y estadios estandarizados, matriz SSOT de excepciones (`MSG-FIJ-831` a `836`), y alineación INVEST 1:1 con 5 ejes operativos para microhistoria (`HU-FIJ-041`). |
