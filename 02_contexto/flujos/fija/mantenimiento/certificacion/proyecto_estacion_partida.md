---
flow_id: "FL-FIJ-MANT-PROYECTO_ESTACION_PARTIDA"
name: "Asignación de Partidas por Proyecto y Estación"
domain: "fija"
subdomain: "mantenimiento"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-009"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "mantProyEstPart"
  permission_db_id: 286
  controller: "controllers/cf_mantenimiento/C_bandeja_proy_est_partida.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo Operativo de Mantenimiento de Partida Proyecto Estación

> **Identificador del Flujo:** `FL-FIJ-MANT-PROYECTO_ESTACION_PARTIDA`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador PHP Real:** `controllers/cf_mantenimiento/C_bandeja_proy_est_partida.php`  
> **Vista PHP Real:** `views/vf_mantenimiento/v_bandeja_proy_est_partida.php`  
> **Modelo SQL Real:** `models/mf_utils/m_utils.php`  
> **Ruta HTTP Acceso:** `mantProyEstPart`  
> **Reglas de Negocio Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`

---


## 1. Descripción Ejecutiva y Propósito de Negocio

El flujo de **Mantenimiento de Partida Proyecto Estación** regula las reglas de asignación y compatibilidad entre las partidas presupuestales de Planta Externa/Coaxial, los proyectos de infraestructura y sus respectivas estaciones operativas. Permite a los gestores de certificación realizar vinculaciones individuales o masivas mediante archivos Excel, consultar y descargar el catálogo activo de partidas vigentes, auditar el historial de movimientos de vinculación y desvincular relaciones obsoletas.

---

## 2. Diagrama Macro del Proceso (Mermaid)

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Acceso a Consola Proyecto Estación Partida"]) --> CargarVista["Cargar Consola de Mantenimiento de Partidas (#mantProyEstPart)"]
    CargarVista --> SeleccionarModo{"¿Qué modalidad de gestión requiere el operador?"}

    SeleccionarModo -->|"Gestión Individual"| ModoIndividual["Activar Pestaña INDIVIDUAL"]
    ModoIndividual --> FiltrarPartidas["Seleccionar Partida, Proyecto o Estación y presionar Buscar"]
    FiltrarPartidas --> DecisionIndividual{"¿Qué operación individual se requiere?"}

    DecisionIndividual -->|"Registrar Nueva Asignación"| AbrirModalRegistro["Desplegar Modal Registro (#modalRegProyEstPart)"]
    AbrirModalRegistro --> ConfirmarAsignacion["Asociar Partida a Proyecto y Estación"]
    ConfirmarAsignacion --> FinRegistro(["🟢 Asociación Registrada Satisfactoriamente"])

    DecisionIndividual -->|"Descargar Catálogo Vigente"| DescargarCat["Generar Excel de Catálogo PEXT (getCatalogoPartPext)"]
    DescargarCat --> FinCat(["🟢 Archivo de Catálogo Descargado"])

    DecisionIndividual -->|"Descargar Log Movimientos"| DescargarLog["Generar Excel de Trazabilidad (getLogConfigPartPext)"]
    DescargarLog --> FinLog(["🟢 Archivo de Log Descargado"])

    DecisionIndividual -->|"Desvincular Asignación"| EliminarRelacion["Dar de baja relación Partida-Proyecto-Estación"]
    EliminarRelacion --> FinEliminar(["🔴 Relación Eliminada de la Matriz"])

    SeleccionarModo -->|"Carga Masiva Excel"| ModoMasivo["Activar Pestaña MASIVO"]
    ModoMasivo --> SeleccionarProyectoEstacion["Seleccionar Proyecto y Estación Target"]
    SeleccionarProyectoEstacion --> CargarExcel["Adjuntar Archivo Excel (.xls / .xlsx)"]
    CargarExcel --> ProcesarMasivo["Ejecutar Procesamiento Masivo al 100% (insertPartidasMasiva)"]
    ProcesarMasivo --> FinMasivo(["🟢 Carga Masiva Completada y Validada"])
```

---

## 3. Matriz de Componentes UI y Acciones de Interfaz

| Elemento Visual | Tipo / Selector ID | Acción / Evento | Lógica de Negocio y Resultado Esperado |
| :--- | :--- | :--- | :--- |
| Pestaña Individual | `#nav-individual-tab` | `click` | Muestra los filtros de búsqueda individual y la grilla de partidas asociadas. |
| Pestaña Masivo | `#nav-masivo-tab` | `click` | Muestra el formulario para carga masiva de partidas por archivo Excel. |
| Selector Partida | `#selectPartida` | `change` | Filtra las asociaciones por la partida seleccionada. |
| Selector Proyecto | `#selectProyecto` | `change` | Filtra la consulta por el proyecto de infraestructura. |
| Selector Estación | `#selectEstacion` | `change` | Filtra por la estación operativa (ej. COAXIAL, FO). |
| Botón Buscar | `#btnFiltrar` | `click` | Recarga la grilla central `#tbProyEstPart` con los filtros seleccionados. |
| Botón Registrar Individual | `.btnRegistrar` | `click` | Despliega modal `#modalRegProyEstPart` para asociar individualmente una partida a proyecto/estación. |
| Botón Descargar Catálogo | `.btnDescargarCat` | `click` | Invoca `getCatalogoPartPext` y descarga el Excel con todas las partidas actuales. |
| Botón Descargar Log | `.btnDescargarLog` | `click` | Invoca `getLogConfigPartPext` y descarga el historial de auditoría de movimientos. |
| Tabla Central de Asignaciones | `#tbProyEstPart` | `render` | Presenta columnas: `#`, `PARTIDA`, `PROYECTO`, `ESTACION` y `ACCIÓN`. |
| Desplegable Proyecto (Masivo) | `#selectProyectoMasivo` | `change` | Especifica el proyecto destino para todas las partidas contenidas en el Excel. |
| Desplegable Estación (Masivo) | `#selectEstacionMasivo` | `change` | Especifica la estación destino para las partidas del archivo cargado. |
| Campo Adjuntar Archivo | `#fileExcel` | `change` | Permite seleccionar el archivo de estructura Excel (`.xls` / `.xlsx`, máx 40 MB). |
| Botón Aceptar (Masivo) | `#btnCargarMasivo` | `click` | Ejecuta `insertPartidasMasiva()` procesando la barra de carga hasta el 100%. |

---

## 4. Diagrama de Secuencia E2E (Orquestación Funcional)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Certificación
    participant Vista as Consola Proyecto Estación Partida
    participant Orquestador as Orquestador Backend Mantenimiento
    participant Modelo as Modelo Transaccional
    participant BD as Base de Datos Central (obra2.0)

    Gestor->>Vista: Ingresa a la consola /mantProyEstPart
    Vista->>Orquestador: Cargar interfaz y validar permiso RBAC ID_PERMISO_HIJO_MANT_PROY_EST_PARTIDA
    Orquestador->>Modelo: Consultar catálogos de Partidas, Proyectos y Estaciones
    Modelo->>BD: Ejecutar consultas de parámetros
    BD-->>Modelo: Retornar listas maestras
    Modelo-->>Orquestador: Entrega datos estructurados
    Orquestador-->>Vista: Despliega selectores de la pestaña INDIVIDUAL

    alt Descarga de Catálogo Vigente de Partidas
        Gestor->>Vista: Presiona 'DESCARGAR' en Catálogo
        Vista->>Orquestador: Solicitar reporte Excel (getCatalogoPartPext)
        Orquestador->>Modelo: Consultar catálogo de partidas de Planta Externa
        Modelo->>BD: Obtener matriz completa de partidas
        BD-->>Modelo: Retornar registros de partidas
        Modelo-->>Orquestador: Entrega colección de datos
        Orquestador-->>Vista: Descarga archivo Excel 'CATALOGO PEXT' (.xlsx)
    end

    alt Carga Masiva por Archivo Excel
        Gestor->>Vista: Selecciona pestaña MASIVO y completa Proyecto, Estación y Archivo Excel
        Gestor->>Vista: Presiona 'Aceptar' (#btnCargarMasivo)
        Vista->>Orquestador: Transmitir archivo Excel e IDs de Proyecto y Estación (insertPartidasMasiva)
        Orquestador->>Orquestador: Parsear Excel (PHPExcel_IOFactory) e inspeccionar Columna A (CODIGO)
        Orquestador->>Modelo: Validar existencia de código y verificar no duplicidad
        Modelo->>BD: Inserción masiva de relaciones y logs delta
        BD-->>Modelo: Confirmar inserción de registros
        Modelo-->>Orquestador: Retornar resumen de carga exitosa al 100%
        Orquestador-->>Vista: Notificar finalización de carga masiva
    end
```

---

## 5. Reglas de Negocio, Estructuras de Archivos y Excepciones

### 5.1 Reglas de Negocio Vinculadas
- **RN-FIJ-021 (Unicidad de Relación Partida-Proyecto-Estación):** Una partida no puede ser vinculada más de una vez a la misma combinación de Proyecto y Estación.
- **RN-FIJ-022 (Validación de Código en Carga Masiva):** En la carga masiva, todo código de partida ingresado en el Excel debe existir previamente en el catálogo maestro; de lo contrario, el sistema rechaza la fila y reporta la inconsistencia.

### 5.2 Estructura del Archivo de Carga Masiva (Excel)
- **Formato Aceptado:** Microsoft Excel (`.xls` o `.xlsx`), tamaño máximo 40 MB.
- **Plantilla Oficial:** Se puede descargar desde el enlace *"Aquí"* en la interfaz (`uploads/partidas/formato_carga_partida_proyecto_estacion.xlsx`).
- **Layout de Filas/Columnas:**
  - Fila 1: Encabezados de columna.
  - Filas 2 en adelante: Datos de partidas.
  - **Columna A (Posición 0):** `CODIGO` de la partida (ej. `00000-6`, `00001-1`).

### 5.3 Estructura de Reportes Exportados (Excel Descargables)

#### Catálogo PEXT (`getCatalogoPartPext`)
| Columna | Nombre en Encabezado | Significado y Regla de Negocio |
| :--- | :--- | :--- |
| `codigo` | CODIGO | Código alfanumérico identificador de la partida. |
| `descripcion` | PARTIDA | Descripción funcional de la partida. |
| `baremo` | BAREMO | Valor numérico del baremo de la partida. |
| `kit_material` | KIT MATERIAL | Kit de materiales asociado. |
| `costo_material` | COSTO MATERIAL | Costo presupuestado del material en Soles. |
| `tipo_precio` | TIPO PRECIO | Categoría tarifaria asignada. |

#### Log de Movimientos (`getLogConfigPartPext`)
| Columna | Nombre en Encabezado | Significado y Regla de Negocio |
| :--- | :--- | :--- |
| `proyectoDesc` | PROYECTO | Nombre del proyecto de infraestructura. |
| `estacionDesc` | ESTACION | Estación de trabajo asociada. |
| `codigo` | CODIGO | Código de la partida. |
| `nombre_partida` | PARTIDA | Descripción de la partida. |
| `actividad` | ACTIVIDAD | Tipo de movimiento (ej. `insert masivo`, `insert individual`, `delete`). |
| `usuario_registro` | USUARIO REGISTRO | Nombre o código del usuario que realizó la acción. |
| `fecha_registro` | FECHA REGISTRO | Marca temporal de la transacción. |


## 6. Matriz de Excepciones y Respuestas de Control

| Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|:---|:---|:---|:---|:---|:---|
| Parámetros incompletos en formulario | `MSG-FIJ-060` | `ERR_INVALID_INPUT` | Operaciones | Bloqueo de guardado | `"Debe completar todos los campos obligatorios del registro."` |
| Intento de duplicidad de código o registro | `MSG-FIJ-061` | `ERR_DUPLICATE_KEY` | Calidad y Datos | Notificación de alerta | `"El registro ya existe para la combinación seleccionada."` |
| Expiración de sesión durante la edición | `MSG-FIJ-062` | `ERR_AUTH_TIMEOUT` | Seguridad RBAC | Redirección al login | `"Sesión vencida. Ingrese nuevamente para continuar."` |

---



## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` - Secuencia Obligatoria de Estados del Itemplan:** Asegura la correspondencia entre los costos y las fases de la obra.
* **`RN-GLO-002` - Prerrequisito de Autenticación y Rol Activo:** Exige validación RBAC para modificar baremos y precios.
* **`RN-FIJ-001` - Invariante Obra ≡ Itemplan:** Trazabilidad unívoca de liquidaciones de materiales y mano de obra.

---



## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consola de Asignación de Partidas por Proyecto y Estación [HU-FIJ-009]
* **Propósito Operativo:** Administrar la parametrización, consulta, edición y control de baremos, precios o kits de obra garantizando consistencia presupuestal.
* **Criterios de Entrada (Filtros / Datos):** Sesión válida con Permiso DB `286`.
* **Lógica de Decisión y Reglas de Negocio:** Validación de campos obligatorios, prevención de registros duplicados y auditoría de modificaciones.
* **Resultado y Efecto de Negocio:** Baremos y tablas de mantenimiento actualizadas para el cálculo automático de partidas y certificaciones.
* 📌 *Traza Legacy de Verificación:* Módulo `mantProyEstPart` (`controllers/cf_mantenimiento/C_bandeja_proy_est_partida.php`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
* **Certificación y Liquidación:** Liquidación de actas Capex y Opex bajo costos normados.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario: Actualización Exitosa de Registro**
  - *Dado* que el gestor ingresa a la consola con permisos vigentes.
  - *Cuando* completa los campos requeridos y presiona guardar.
  - *Entonces* el sistema valida la transacción y refresca la grilla de consulta.
