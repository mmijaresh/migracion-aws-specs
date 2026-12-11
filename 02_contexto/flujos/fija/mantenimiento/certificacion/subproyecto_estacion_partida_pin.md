---
flow_id: "FL-FIJ-MANT-SUBPROYECTO_ESTACION_PARTIDA_PIN"
name: "Asignación de Partidas por Subproyecto y Estación Planta Interna"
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
  route: "mantPartSubProy"
  permission_db_id: 287
  controller: "controllers/cf_mantenimiento/C_bandeja_partida_subproyecto.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo Operativo de Mantenimiento de Subproyecto Estacion Partida Pin

> **Identificador del Flujo:** `FL-FIJ-MANT-SUBPROYECTO_ESTACION_PARTIDA_PIN`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador PHP Real:** `controllers/cf_mantenimiento/C_bandeja_partida_subproyecto.php`  
> **Vista PHP Real:** `views/vf_mantenimiento/v_bandeja_partida_subproyecto.php`  
> **Modelo SQL Real:** `models/mf_utils/m_utils.php`  
> **Ruta HTTP Acceso:** `mantPartSubProy`  
> **Reglas de Negocio Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`

---


## 1. Descripción Ejecutiva y Propósito de Negocio

El flujo de **Mantenimiento de Partida Subproyecto PIN** regula la matriz de asignación y homologación entre las partidas presupuestales de Planta Interna (PIN) y los subproyectos de infraestructura (ej. Adecuaciones Empresas, Obras Centrales). Su objetivo de negocio es restringir y validar que en el registro, liquidación o valorización de obras de Planta Interna únicamente se puedan certificar partidas previamente autorizadas e integradas al subproyecto correspondiente, evitando desviaciones presupuestales y garantizando el control tarifario.

---

## 2. Diagrama Macro del Proceso (Mermaid)

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Acceso a Consola Partida Subproyecto PIN"]) --> CargarVista["Cargar Consola de Mantenimiento (#mantPartSubProy)"]
    CargarVista --> SeleccionarModo{"¿Qué modalidad de gestión requiere el operador?"}

    SeleccionarModo -->|"Gestión Individual"| ModoIndividual["Activar Pestaña INDIVIDUAL"]
    ModoIndividual --> FiltrarPartidaSubProy["Seleccionar Partida o Subproyecto y presionar Buscar"]
    FiltrarPartidaSubProy --> DecisionIndividual{"¿Qué operación individual se requiere?"}

    DecisionIndividual -->|"Asociar Nueva Partida PIN"| AbrirModalRegistro["Desplegar Modal Registro (#modalRegPartidaSubProy)"]
    AbrirModalRegistro --> ConfirmarAsignacion["Vincular Partida PIN a Subproyecto Target"]
    ConfirmarAsignacion --> FinRegistro(["🟢 Partida PIN Vinculada Satisfactoriamente"])

    DecisionIndividual -->|"Descargar Catálogo PIN"| DescargarCat["Generar Excel de Catálogo PIN (getCatalogoPartPin)"]
    DescargarCat --> FinCat(["🟢 Archivo de Catálogo PIN Descargado"])

    DecisionIndividual -->|"Descargar Historial de Movimientos"| DescargarLog["Generar Excel de Auditoría (getLogConfigPartPin)"]
    DescargarLog --> FinLog(["🟢 Archivo de Auditoría Descargado"])

    DecisionIndividual -->|"Desvincular (Admin ID 4)"| ConfirmarBaja["Verificar Perfil Administrador y solicitar confirmación"]
    ConfirmarBaja --> DesvincularPartida["Eliminar relación de la matriz (deleteSubProyPartPin)"]
    DesvincularPartida --> FinEliminar(["🔴 Vinculación Eliminada del Sistema"])

    SeleccionarModo -->|"Carga Masiva Excel"| ModoMasivo["Activar Pestaña MASIVO"]
    ModoMasivo --> SeleccionarSubproyecto["Seleccionar Subproyecto PIN Target"]
    SeleccionarSubproyecto --> AdjuntarExcel["Seleccionar Archivo Excel (.xls / .xlsx)"]
    AdjuntarExcel --> ProcesarMasivo["Ejecutar Carga Masiva al 100% (insertPartidasMasivaPin)"]
    ProcesarMasivo --> FinMasivo(["🟢 Carga Masiva PIN Completada y Validada"])
```

---

## 3. Matriz de Componentes UI y Acciones de Interfaz

| Elemento Visual | Tipo / Selector ID | Acción / Evento | Lógica de Negocio y Resultado Esperado |
| :--- | :--- | :--- | :--- |
| Pestaña Individual | `#nav-individual-tab` | `click` | Habilita los filtros de búsqueda individual y la grilla de partidas asociadas. |
| Pestaña Masivo | `#nav-masivo-tab` | `click` | Despliega la consola de carga masiva de partidas PIN por Excel. |
| Dropdown Partida PIN | `#selectPartida` | `change` | Filtra el catálogo por el código o descripción de la partida PIN seleccionada. |
| Dropdown Subproyecto PIN | `#selectSubProyecto` | `change` | Filtra las asignaciones por el subproyecto de Planta Interna seleccionado. |
| Botón Buscar | `#btnFiltrar` | `click` | Ejecuta la consulta refinada y actualiza el contenedor central `#contTabla`. |
| Botón Nueva Partida-SubProy | `.btnRegistrar` | `click` | Abre `#modalRegPartidaSubProy` para vincular individualmente una partida a un subproyecto. |
| Botón Descargar Catálogo | `.btnDescargarCat` | `click` | Genera y descarga el Excel `CATALOGO PIN.xlsx` con la matriz maestra de partidas. |
| Botón Descargar Log Movimiento | `.btnDescargarLog` | `click` | Genera y descarga el Excel `LOG CONFIG PEXT.xlsx` con la traza inmutable de cambios. |
| Grilla Central de Asignaciones | `#data-table` | `render` | Muestra columnas: `#`, `PARTIDA` (Código \| Descripción), `SUBPROYECTO` y `ACCIÓN`. |
| Icono Eliminar Vinculación | `.openModalConfiDelete` | `click` | (Exclusivo Perfil Admin 4) Abre confirmación modal para remover la partida del subproyecto. |
| Dropdown Subproyecto (Masivo) | `#selectSubProyectoMasivo` | `change` | Define el subproyecto PIN al cual se asignarán masivamente las partidas del archivo. |
| Campo Elegir Archivo | `#fileExcel` | `change` | Permite adjuntar el archivo Excel de carga masiva (`.xls` / `.xlsx`, máx 40 MB). |
| Botón Aceptar (Masivo) | `#btnCargarMasivo` | `click` | Dispara el orquestador backend `insertPartidasMasivaPin()` procesando la carga hasta el 100%. |

---

## 4. Diagrama de Secuencia E2E (Orquestación Funcional)

```mermaid
sequenceDiagram
    autonumber
    actor Analista as Analista de Certificación PIN
    participant Vista as Consola Partida Subproyecto PIN
    participant Orquestador as Orquestador Backend Partidas PIN
    participant Modelo as Modelo Transaccional PIN
    participant BD as Base de Datos Central (obra2.0)

    Analista->>Vista: Accede a la consola /mantPartSubProy
    Vista->>Orquestador: Cargar interfaz inicial y validar permiso RBAC 297
    Orquestador->>Modelo: Consultar catálogos de Partidas PIN y Subproyectos
    Modelo->>BD: Ejecutar consultas de listas maestras
    BD-->>Modelo: Retornar conjuntos de datos
    Modelo-->>Orquestador: Entrega estructuras de datos
    Orquestador-->>Vista: Despliega la vista inicial con selectores en la pestaña INDIVIDUAL

    alt Registro Individual de Vinculación
        Analista->>Vista: Presiona 'Nueva Partida-SubProy' (#modalRegPartidaSubProy)
        Vista-->>Analista: Muestra modal con selecciones de Partida PIN y Subproyecto
        Analista->>Vista: Selecciona partida y subproyecto y presiona 'Guardar'
        Vista->>Orquestador: Transmitir petición de vinculación (registrarPartidaSubProy)
        Orquestador->>Modelo: Insertar registro de vinculación y log de auditoría
        Modelo->>BD: Persistir relación y registro delta
        BD-->>Modelo: Confirmar transacción exitosa
        Modelo-->>Orquestador: Retornar estado conforme
        Orquestador-->>Vista: Notificar vinculación exitosa y recargar grilla #data-table
    end

    alt Carga Masiva por Hoja de Cálculo Excel
        Analista->>Vista: Activa pestaña MASIVO, selecciona Subproyecto y adjunta Excel
        Analista->>Vista: Presiona 'Aceptar' (#btnCargarMasivo)
        Vista->>Orquestador: Transmitir archivo Excel e ID de Subproyecto (insertPartidasMasivaPin)
        Orquestador->>Orquestador: Leer Excel (PHPExcel_IOFactory) e inspeccionar Columna A (CODIGO)
        Orquestador->>Modelo: Validar existencia de código (getIdPartidaByCod) y no duplicidad (countPartSubProyPin)
        Modelo->>BD: Insertar matriz masiva de relaciones PIN y registros de auditoría
        BD-->>Modelo: Confirmación de inserción masiva
        Modelo-->>Orquestador: Retornar informe de carga exitosa
        Orquestador-->>Vista: Notificar progreso al 100% y resultado de la carga
    end
```

---

## 5. Reglas de Negocio, Estructuras de Archivos y Excepciones

### 5.1 Reglas de Negocio Vinculadas
- **RN-FIJ-023 (Compatibilidad Exclusiva Partida-Subproyecto PIN):** Una obra de Planta Interna únicamente puede consumir partidas de mano de obra habilitadas formalmente en la matriz del subproyecto adjudicado.
- **RN-FIJ-024 (Restricción de Borrado por Perfil RBAC):** La eliminación o desvinculación de una partida asignada a un subproyecto PIN está restringida exclusivamente a usuarios con el Perfil de Administrador de Sistema (ID `4`).

### 5.2 Estructura del Archivo de Carga Masiva (Excel)
- **Formato Permitido:** Microsoft Excel (`.xls` o `.xlsx`), tamaño máximo **40 MB**.
- **Plantilla Oficial:** Disponible para descarga desde el enlace *"Aquí"* en la consola (`uploads/partidas/formato_carga_partida_subproyecto_pin.xlsx`).
- **Layout de Filas y Columnas:**
  - Fila 1: Encabezados de columna.
  - Filas 2 en adelante: Datos operacionales.
  - **Columna A (Posición 0):** `CODIGO` identificador de la partida PIN (ej. `2016-1066`, `2016-1067`).

### 5.3 Estructura de Reportes Exportados (Excel Descargables)

#### Catálogo PIN (`getCatalogoPartPin`)
| Columna | Nombre en Encabezado | Significado y Regla de Negocio |
| :--- | :--- | :--- |
| `codigo` | CODIGO | Código alfanumérico identificador de la partida PIN. |
| `descripcion` | PARTIDA | Nombre o descripción funcional de la partida. |
| `baremo` | BAREMO | Coeficiente numérico del baremo asignado. |
| `kit_material` | KIT MATERIAL | Kit de materiales de Planta Interna vinculado. |
| `costo_material` | COSTO MATERIAL | Costo unitario del material en Soles (S/). |

#### Log de Movimientos PIN (`getLogConfigPartPin`)
| Columna | Nombre en Encabezado | Significado y Regla de Negocio |
| :--- | :--- | :--- |
| `subProyectoDesc` | SUBPROYECTO | Descripción del subproyecto de Planta Interna. |
| `codigo` | CODIGO | Código de la partida vinculada o modificada. |
| `nombre_partida` | PARTIDA | Descripción completa de la partida PIN. |
| `desc_actividad` | ACTIVIDAD | Descripción de la acción (ej. `insert masive`, `insert individual`, `delete`). |
| `usuario_registro` | USUARIO REGISTRO | Identificador del usuario que ejecutó el cambio. |
| `fecha_registro` | FECHA REGISTRO | Marca de tiempo inmutable del registro transaccional. |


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

#### Capacidad 1: Consola de Asignación de Partidas por Subproyecto y Estación Planta Interna [HU-FIJ-009]
* **Propósito Operativo:** Administrar la parametrización, consulta, edición y control de baremos, precios o kits de obra garantizando consistencia presupuestal.
* **Criterios de Entrada (Filtros / Datos):** Sesión válida con Permiso DB `287`.
* **Lógica de Decisión y Reglas de Negocio:** Validación de campos obligatorios, prevención de registros duplicados y auditoría de modificaciones.
* **Resultado y Efecto de Negocio:** Baremos y tablas de mantenimiento actualizadas para el cálculo automático de partidas y certificaciones.
* 📌 *Traza Legacy de Verificación:* Módulo `mantPartSubProy` (`controllers/cf_mantenimiento/C_bandeja_partida_subproyecto.php`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
* **Certificación y Liquidación:** Liquidación de actas Capex y Opex bajo costos normados.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario: Actualización Exitosa de Registro**
  - *Dado* que el gestor ingresa a la consola con permisos vigentes.
  - *Cuando* completa los campos requeridos y presiona guardar.
  - *Entonces* el sistema valida la transacción y refresca la grilla de consulta.
