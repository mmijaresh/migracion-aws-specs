---
flow_id: "FL-FIJ-RT-PQTMPOYECTO"
name: "Flujo Maestro de Mantenimiento de Proyecto - Subproyecto P"
domain: "fija"
subdomain: "mantenimiento/nuevo_modelo"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-PSP-01"
    - "HU-FIJ-PSP-02"
    - "HU-FIJ-PSP-03"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "pqt_mproyecto"
  permission_db_id: 198
  controller: "controllers/cf_pqt_mantenimiento/C_proyecto.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
participants:
  - "Gestor de Obra"
  - "Jefe de Obra EECC"
  - "Administrador / Gestor Calidad"
  - "Orquestador HubLean"
---

# Flujo Maestro de Mantenimiento de Proyecto - Subproyecto P (`pqt_mproyecto`)

> **Identificador del Flujo:** `FL-FIJ-RT-PQTMPOYECTO`  
> **Flujo Padre:** `FL-FIJ-PADRE-241` (`Nuevo Modelo`)  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Controlador Backend:** `controllers/cf_pqt_mantenimiento/C_proyecto.php`  
> **Permiso ID:** `198` | **Ruta:** `pqt_mproyecto`  
> **Épica Madre:** `HL-133` (Mantenimiento de Proyectos y Subproyectos) | **Historias Hijas:** `HU-FIJ-PSP-01`, `HU-FIJ-PSP-02`, `HU-FIJ-PSP-03`  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001, RN-FIJ-002`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Proporcionar la consola unificada de administración para la **Estructura Organizacional de Proyectos, Subproyectos, Actividades Operativas y Firmas Digitales EECC (`pqt_mproyecto`)** en Red Fija. Esta consola gobierna la jerarquía madre de proyectos de infraestructura de telecomunicaciones (ej. *5G_2026*, *ACCESO FIJO*, *ACCESO MOVIL*, *APAGADO DE COBRE*, *APAGADO DE LOCALES*), la asignación de tipologías de central (*MDF*, *NODO*), las gerencias técnicas responsables, la catalogación de actividades y partidas por subproyecto y la parametrización de firmas digitales autorizadas por Empresa Colaboradora (EECC) para los circuitos de certificación y liquidación.

### 1.2 Alcance
El alcance operativo comprende 3 modalidades y pestañas funcionales integradas:
1. **Pestaña PROYECTO (`#panelPro`):** Alta y modificación de proyectos maestros, vinculación de gerencias responsables, tipo de central y subproyectos paquetizados derivados.
2. **Pestaña ACTIVIDAD POR SUBPROYECTO (`#panelSubProActividad`):** Parametrización y vinculación de actividades de obra, baremos y partidas de liquidación asociadas a cada subproyecto paquetizado.
3. **Pestaña FIRMA EECC (`#panelFirmaEmpresaColab`):** Configuración de representantes técnicos y firmantes autorizados por Empresa Colaboradora para la validación de actas de despliegue, operaciones y calidad de red.

### 1.3 Gobernanza RACI y Roles Participantes

| Actividad Operativa / Fase | Administrador / Gestor Calidad (Permiso 198) | Gestor de Obra | Jefe de Obra EECC | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Mantenimiento de Proyectos y Subproyectos (`pqt_mproyecto`)** | **A / R** | C | I | **S** |
| **2. Parametrización de Actividades por Subproyecto** | **A** | **R** | I | **S** |
| **3. Configuración y Registro de Firmas Digitales EECC** | **A** | C | **R** | **S** |
| **4. Sincronización Estructural con Obras e Itemplans** | I | I | I | **A / R** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Seguridad
* **Autenticación y Autorización RBAC:** El operador debe contar con sesión activa y poseer el Permiso DB `198` (`Proyecto - Sub Proyecto P`, Módulo `4`) o perfiles equivalentes (`ADMINISTRADOR`, `CALIDAD_JEFE`, `DESPLIEGUE_SOPORTE`).
* **Catálogos Base Habilitados:** Deben existir previamente parametrizados los tipos de central (*MDF*, *NODO*), tipos de label (*CENTRAL*), gerencias operativas y empresas colaboradoras en el maestro corporativo.

### 2.2 Catálogo Maestro de Estaciones Operativas (Catálogo SSOT de Red Fija)
El módulo interactúa directamente con la asignación de áreas y estaciones técnicas por subproyecto paquetizado (`subproyectoestacion`). A continuación se tabula el catálogo maestro de 28 estaciones técnicas de Red Fija:

| N° | ID | Estación Técnica | Tipo / Alcance Operativo |
|:---:|:---:|:---|:---|
| 01 | `1` | `DISEÑO` | Estación de Red Fija (Secundaria / Especializada) |
| 02 | `2` | `COAXIAL` | Estación de Red Fija (Principal) |
| 03 | `3` | `OC COAXIAL` | Estación de Red Fija (Principal) |
| 04 | `4` | `FUENTE` | Estación de Red Fija (Secundaria / Especializada) |
| 05 | `5` | `FO` | Estación de Red Fija (Principal) |
| 06 | `6` | `OC FO` | Estación de Red Fija (Principal) |
| 07 | `7` | `ENERGIA` | Estación de Red Fija (Secundaria / Especializada) |
| 08 | `8` | `MULTIPAR` | Estación de Red Fija (Secundaria / Especializada) |
| 09 | `9` | `INST. TROBA` | Estación de Red Fija (Secundaria / Especializada) |
| 10 | `10` | `INTEGRACION TROBA` | Estación de Red Fija (Secundaria / Especializada) |
| 11 | `11` | `PIN` | Estación de Red Fija (Secundaria / Especializada) |
| 12 | `12` | `PART. OPTICA` | Estación de Red Fija (Secundaria / Especializada) |
| 13 | `13` | `UM` | Estación de Red Fija (Secundaria / Especializada) |
| 14 | `14` | `AT. CLIENTE` | Estación de Red Fija (Secundaria / Especializada) |
| 15 | `15` | `FO_ALIM` | Estación de Red Fija (Principal) |
| 16 | `16` | `FO_DIST` | Estación de Red Fija (Principal) |
| 17 | `17` | `ODF` | Estación de Red Fija (Secundaria / Especializada) |
| 18 | `18` | `RETIRO_CABLE` | Estación de Red Fija (Secundaria / Especializada) |
| 19 | `19` | `RUTA FO` | Estación de Red Fija (Secundaria / Especializada) |
| 20 | `20` | `LICENCIA` | Estación de Red Fija (Secundaria / Especializada) |
| 21 | `21` | `ADICIONALES_EXTRA` | Estación de Red Fija (Secundaria / Especializada) |
| 22 | `22` | `MANTENIMIENTO` | Estación de Red Fija (Secundaria / Especializada) |
| 23 | `23` | `RUTA COAX` | Estación de Red Fija (Secundaria / Especializada) |
| 24 | `24` | `TRANSPORTE` | Estación de Red Fija (Secundaria / Especializada) |
| 25 | `25` | `POSTE` | Estación de Red Fija (Secundaria / Especializada) |
| 26 | `26` | `INFRAESTRUCTURA` | Estación de Red Fija (Secundaria / Especializada) |
| 27 | `27` | `SIN TAPA` | Estación de Red Fija (Secundaria / Especializada) |
| 28 | `28` | `TAPA DAÑADA` | Estación de Red Fija (Secundaria / Especializada) |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Pestaña PROYECTO (`#panelPro`)
1. **Paso 1 (Carga y Visualización de Grilla):** Al ingresar al módulo con Permiso DB `198`, el sistema consulta y presenta la grilla de proyectos registrados (`#contTablaProyecto` / `#data-table4`), detallando Proyecto, Tipo Central (*MDF/NODO*), Tipo Label, Gerencia Responsable y Estado (*ACTIVO / INACTIVO*).
2. **Paso 2 (Alta de Nuevo Proyecto):** El operador pulsa `#btnNuevoProyecto`, abriendo el modal `#modalAddProyecto`. Ingresa la descripción del proyecto (`#inputDescPro`), selecciona Tipo de Central (`#selectTipoCentral`), Tipo Label (`#selectTipoLabel`) y Gerencia (`#selectGerenciaProyecto`), ejecutando la validación de unicidad.
3. **Paso 3 (Edición de Proyecto):** Al seleccionar la acción de edición en grilla, se invoca `#modalEditProyecto` cargando los datos vigentes para su modificación y auditoría en bitácora (`log_proyecto`).
4. **Paso 4 (Mantenimiento de Subproyectos Paquetizados):** Mediante `#btnMantSubProyecto` o la acción de subproyectos, se despliega `#modalAddSubProyecto` o `#modalEditSubProyecto` para vincular subproyectos, definiendo factores de medición, complejidad, promotor, supervisores TDP, aprobación automática y estaciones técnicas asociadas.

### 3.2 Pestaña ACTIVIDAD POR SUBPROYECTO (`#panelSubProActividad`)
1. **Paso 1 (Selección de Subproyecto Objetivo):** En la pestaña `#panelSubProActividad`, el operador selecciona el subproyecto paquetizado mediante el control `#selectSubProyecto`.
2. **Paso 2 (Exploración de Actividades Vinculadas):** El sistema consulta y despliega la grilla `#data-table` con las actividades, códigos de partida, baremos, kits de materiales y pliegos asignados al subproyecto.
3. **Paso 3 (Vinculación de Nuevas Actividades):** El operador pulsa `#btnAddActividad`, desplegando `#modalAddActividad` para seleccionar actividades del catálogo maestro (`#selectActividades`) y asociarlas al subproyecto verificando no duplicidad.
4. **Paso 4 (Edición de Actividad):** Mediante `#modalEditActividad`, se actualizan los parámetros o estado de la actividad asociada.

### 3.3 Pestaña FIRMA EECC (`#panelFirmaEmpresaColab`)
1. **Paso 1 (Consulta de Padrón de Firmantes):** En la pestaña `#panelFirmaEmpresaColab`, el sistema carga la grilla `#tbFirmaEmpresaColab` con el padrón de representantes autorizados por Empresa Colaboradora, Tipo de Planta y alcance de firma (*Despliegue, Operaciones, Calidad de Red*).
2. **Paso 2 (Apertura de Modal de Configuración):** El operador pulsa `#btnAddFirmaEECC`, invocando `#modalAddFirmaEmpresaColab`. El sistema recupera el catálogo de contratas, usuarios habilitados y tipologías de planta.
3. **Paso 3 (Parametrización y Registro):** El operador selecciona la Empresa Colaboradora, el usuario asignado, el Tipo de Planta y marca las casillas de verificación correspondientes (`#chkDespliegueFirma`, `#chkOperacionesFirma`, `#chkCalidadRedFirma`).
4. **Paso 4 (Persistencia y Activación):** Al confirmar, el sistema valida que no exista un registro previo para la combinación contrata-usuario-planta y persiste la autorización en `firma_empresacolab`.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola Mantenimiento Proyecto - Subproyecto"]
        st_start(["🟢 Inicio: Acceso a Consola Proyecto - Subproyecto P"]) --> act_tab["📋 Navegar por Pestañas: PROYECTO | ACTIVIDAD POR SUBPROYECTO | FIRMA EECC"]
        act_tab --> act_action["🖱️ Consultar Grilla de Proyectos y Gerencias Registradas"]
    end

    subgraph sub_engine ["2. Procesamiento de Negocio y Permiso RBAC 198"]
        act_action --> gw_rbac{"❓ ¿Usuario posee Permiso RBAC 198?"}
        gw_rbac -->|Sí| act_eval["⚡ Recuperar Jerarquía desde Tabla proyecto y subproyecto<br>Obtener Proyecto, Tipo Central MDF/NODO, Tipo Label, Gerencia y Estado"]
        gw_rbac -->|No| st_denied["🔴 Bloqueo: Notificar Acceso Restringido por Perfil (MSG-GLO-003)"]
        
        act_eval --> gw_result{"❓ ¿Selección de Pestaña Operativa?"}
        gw_result -->|Pestaña 1: PROYECTO| act_p1["📊 Desplegar Grilla de Proyectos (#contTablaProyecto)<br>Permitir Nuevo Proyecto o Mant. Subproyecto"]
        gw_result -->|Pestaña 2: ACTIVIDADES| act_p2["📝 Desplegar Grilla Actividades por Subproyecto (#contTablaSubProyectoActividad)"]
        gw_result -->|Pestaña 3: FIRMA EECC| act_p3["✍️ Desplegar Formulario de Firmas Digitales EECC (#contTablaFirmaEmpresaColab)"]
        
        act_p1 --> act_save_p1["💾 Persistir Alta o Edición de Proyecto / Subproyecto"]
        act_p2 --> act_save_p2["💾 Persistir Vinculación de Actividades de Obra"]
        act_p3 --> act_save_p3["💾 Guardar Configuración de Firmantes EECC (actualizarfirmaempresacolab)"]
    end

    subgraph sub_output ["3. Persistencia y Vinculación Estructural"]
        act_save_p1 --> act_refresh["🔄 Actualizar Consola y Confirmar Operación Exitosa"]
        act_save_p2 --> act_refresh
        act_save_p3 --> act_refresh
        act_refresh --> st_end(["🔴 Fin: Mantenimiento de Proyecto - Subproyecto Finalizado"])
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra / Administrador
    participant UI as Consola Web Proyecto-Subproyecto
    participant Backend as Controlador Backend de Proyectos
    participant Modelo as Modelo de Proyectos y Firmas
    participant DB as Base de Datos (proyecto/subproyecto/firma)

    Gestor->>UI: 1. Accede a Consola Mantenimiento Proyecto-Subproyecto (pqt_mproyecto)
    UI->>Backend: 2. Petición GET para cargar consola e interfaz principal
    Backend->>Backend: 3. Evalúa Permiso RBAC 198 y token de sesión
    
    Backend-->>UI: 4. Retorna consola con pestañas PROYECTO, ACTIVIDADES y FIRMA EECC
    Gestor->>UI: 5. Selecciona Pestaña FIRMA EECC y hace clic en Agregar Firmante
    UI->>Backend: 6. Obtener formulario de configuración de firmas EECC (getdataformfirmaempresacolab)
    Backend->>Modelo: 7. Consultar contratas, usuarios y tipos de planta
    Modelo->>DB: 8. Consultar catálogo de contratas y usuarios habilitados
    DB-->>Modelo: 9. Retorna catálogo de firmantes
    Modelo-->>Backend: 10. Retorna lista de opciones
    Backend-->>UI: 11. Despliega modal de asignación de firmas (#modalAddFirmaEmpresaColab)
    
    Gestor->>UI: 12. Selecciona EECC, Usuario y marca checks (Despliegue, Operación, Calidad)
    UI->>Backend: 13. Transmite actualización de firmas (actualizarfirmaempresacolab)
    Backend->>Modelo: 14. Validar y actualizar registro de firmante EECC
    Modelo->>DB: 15. Persistir transacción en base de datos
    DB-->>Modelo: 16. Confirmación de almacenamiento exitosa
    Modelo-->>Backend: 17. Retorna confirmación de guardado
    Backend-->>UI: 18. Actualiza grilla de firmas y muestra notificación de confirmación
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Grillas y Tablas Principales de la Consola

| Grilla / Tabla UI | Selector HTML | Tipo de Control | Columnas Renderizadas | Función Operativa de Negocio |
|---|---|---|---|---|
| **Grilla de Proyectos** | `#data-table4` / `#contTablaProyecto` | Data Table | PROYECTO, TIPO CENTRAL, TIPO LABEL, GERENCIA, ESTADO, ACCION | Consulta y mantenimiento de proyectos de infraestructura de telecomunicaciones |
| **Grilla Actividades por Subproyecto** | `#data-table` / `#contTablaSubProyectoActividad` | Data Table | SUB PROYECTO, ACTIVIDAD, BAREMO, KIT MATERIAL, COSTO MATERIAL, PLIEGO, ESTADO, ACCION | Visualización y vinculación de actividades de obra y partidas por subproyecto |
| **Grilla de Subproyectos Paquetizados** | `#data-table7` | Data Table | PROYECTO, SUB PROYECTO, TIPO PLANTA, PAQUETIZADO, TIEMPO, GERENCIA, PROMOTOR, SUPERVISOR, JEFE TDP, GERENTE, ESTADO, CAPA, ACCION | Parametrización exhaustiva de subproyectos y estaciones técnicas asociadas |
| **Grilla de Fases de Planificación** | `#tFases` | Table | Fase, Cantidad Planificada, Cantidad Registrada, Editar | Control y balanceo de cantidades físicas planificadas por fase de obra |
| **Grilla Padrón de Firmas EECC** | `#tbFirmaEmpresaColab` | Data Table | #, Responsable, Usuario, EECC, Tipo Planta, Despliegue, Operaciones, Calidad Red, Estado, Accion | Gestión del catálogo de firmantes autorizados por contrata y circuito de acta |

### 5.2 Ventanas Modales Operativas

| Identificador Modal | Tipo de Componente | Formulario Asociado | Propósito Operativo de Negocio |
|---|---|---|---|
| `#modalAddProyecto` | Ventana Modal | `#formAddProyecto` | Captura y registro de nuevo Proyecto Maestro con validación de nombre único |
| `#modalEditProyecto` | Ventana Modal | `#formEditProyecto` | Modificación de atributos de proyecto (Tipo Central, Label, Gerencia) y bitácora |
| `#modalAddSubProyecto` | Ventana Modal | `#formAddSubProyecto` | Alta de Subproyecto con parametrización de complejidad, estaciones y supervisión |
| `#modalEditSubProyecto` | Ventana Modal | `#formEditSubProyecto` | Actualización de reglas, estaciones y configuraciones de subproyecto paquetizado |
| `#modalAddActividad` | Ventana Modal | `#formAddActividad` | Vinculación de actividades de obra al subproyecto seleccionado |
| `#modalEditActividad` | Ventana Modal | `#formEditSubProyectoAct` | Modificación de actividades y baremos asignados al subproyecto |
| `#modalAddFirmaEmpresaColab` | Ventana Modal | Formulario de Firma | Registro y asignación de firmantes autorizados por Empresa Colaboradora y Tipo de Planta |
| `#modalEditFase` | Ventana Modal | `#formEditFase` | Actualización de cantidades de obra planificadas por fase de subproyecto |
| `#modalInfoSubproyectosPorProyecto` | Ventana Modal | Contenedor Informativo | Visualización de subproyectos y fases pertenecientes al proyecto seleccionado |
| `#modalDetallePlan` | Ventana Modal | Formulario de Plan | Registro y distribución de planificación física mensual por subproyecto |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión de usuario caducada durante la navegación | `MSG-FIJ-001` | `Su sesion ha expirado, ingrese nuevamente!!` | Seguridad / Control de Accesos | Bloqueo de transacción y redirección a login | `"Su sesion ha expirado, ingrese nuevamente!!"` |
| Sesión finalizada al intentar registrar planificación | `MSG-FIJ-002` | `Se finalizo la sesion, recargue la pagina.` | Seguridad / Control de Accesos | Bloqueo de inserción y solicitud de recarga | `"Se finalizo la sesion, recargue la pagina."` |
| Intento de registrar un proyecto con nombre duplicado | `MSG-FIJ-003` | `existeNombreProy > 0` | Administración de Proyectos | Bloqueo de guardado y alerta al usuario | `"Ya existe un proyecto con ese nombre, ingrese otro por favor."` |
| Intento de registrar un subproyecto con denominación existente | `MSG-FIJ-004` | `Ya existe un subproyecto con ese nombre, ingrese otro porfavor!!` | Mantenimiento de Subproyectos | Bloqueo transaccional de alta de subproyecto | `"Ya existe un subproyecto con ese nombre, ingrese otro porfavor!!"` |
| Registro de subproyecto sin especificar costo de mano de obra | `MSG-FIJ-005` | `No ingreso un costo MO.` | Gestión Económica / Obras | Bloqueo de formulario por campo requerido | `"No ingreso un costo MO."` |
| Registro de subproyecto sin asignación de fase | `MSG-FIJ-006` | `no ingreso la fase` | Mantenimiento de Subproyectos | Detención de registro por parámetro obligatorio | `"no ingreso la fase"` |
| Registro de subproyecto sin cantidad planificada de obra | `MSG-FIJ-007` | `no ingreso la cantidad planificada` | Planificación de Obras | Validación preventiva en modal de subproyecto | `"no ingreso la cantidad planificada"` |
| Intento de asociar una actividad previamente vinculada al subproyecto | `MSG-FIJ-008` | `Ya se encuentra asociada esta actividad` | Mantenimiento de Actividades | Rechazo de asignación por control de duplicidad | `"Ya se encuentra asociada esta actividad"` |
| Intento de registrar un firmante EECC previamente parametrizado | `MSG-FIJ-009` | `Ya se encuentra registrado. Verificar!!` | Gestión de Firmas Digitales | Bloqueo de duplicado para contrata y usuario | `"Ya se encuentra registrado. Verificar!!"` |
| Intento de eliminar una estación técnica con obras o registros asociados | `MSG-FIJ-010` | `No se puede eliminar la estacion` | Infraestructura / Mantenimiento | Bloqueo de desvinculación de estación | `"No se puede eliminar la estacion"` |
| Error en la recuperación de monto máximo de ferretería del proyecto | `MSG-FIJ-011` | `Hubo un error al traer el monto maximo ferreteria del proyecto` | Soporte Técnico / Plataforma | Interrupción de carga y notificación de error | `"Hubo un error al traer el monto maximo ferreteria del proyecto"` |
| Error en la recuperación de partidas MO paquetizadas del proyecto | `MSG-FIJ-012` | `Hubo un error al traer las partidas mo paquetizadas del proyecto` | Soporte Técnico / Plataforma | Interrupción de carga y notificación de error | `"Hubo un error al traer las partidas mo paquetizadas del proyecto"` |
| Fallo general de persistencia o transaccionalidad en base de datos | `MSG-FIJ-013` | `Ocurrio un error, refresque la ventana y vuelva a intentarlo.` | Soporte Técnico / Plataforma | Rollback transaccional y registro de log | `"Ocurrio un error, refresque la ventana y vuelva a intentarlo. De Persistir el error comuniquese con el Administrador."` |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Control de Acceso RBAC y Privilegios en Mantenimiento):** El acceso a la consola y la ejecución de endpoints de mutación en `pqt_mproyecto` exige estrictamente la verificación del Permiso DB `198` (`Proyecto - Sub Proyecto P`, Módulo `4`). Usuarios sin privilegios son bloqueados preventivamente.
* **RN-GLO-002 (Inmutabilidad de Proyectos y Subproyectos con Obras Activas):** No se permite la inhabilitación, baja lógica o eliminación de proyectos o subproyectos que mantengan obras (`itemplan`) en ejecución o en estados operativos distintos de cancelado o terminado.
* **RN-FIJ-001 (Validación de Firmantes Autorizados por Empresa Colaboradora):** Toda firma digital estampada en actas de certificación de despliegue, devoluciones o liquidaciones debe corresponder a un usuario activo registrado en el padrón de `firma_empresacolab` para la contrata y tipología de planta respectiva.
* **RN-FIJ-002 (Jerarquía Obligatoria Proyecto Madre ➔ Subproyecto Paquetizado):** Todo subproyecto paquetizado debe asociarse obligatoriamente a un proyecto madre registrado, definir su estación técnica de red fija y parametrizar sus factores de medición y complejidad operativa.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consola de Administración y Mantenimiento de Proyectos Maestros [HU-FIJ-PSP-01]
* **Propósito Operativo:** Proveer la interfaz central `/pqt_mproyecto` para la visualización tabular completa de los proyectos de infraestructura de Red Fija (`#panelPro`), permitiendo la búsqueda interactiva, registro de nuevos proyectos con validación de nombre único y modificación de atributos organizacionales (Tipo Central MDF/NODO, Tipo Label, Gerencia Responsable y Estado).
* **Criterios de Entrada:** Usuario autenticado con rol de Administrador o Gestor y Permiso DB `198` activo. Selección de parámetros requeridos: descripción del proyecto (`#inputDescPro`), tipo de central (`#selectTipoCentral`), tipo de label (`#selectTipoLabel`) y gerencia (`#selectGerenciaProyecto`).
* **Lógica de Decisión y Reglas de Negocio:**
  - Verificación mandatoria de Permiso DB `198` (`RN-GLO-001`).
  - Validación de unicidad de nombre de proyecto en base de datos antes de permitir la persistencia.
  - Generación de registro histórico en bitácora de auditoría (`log_proyecto`) ante cualquier inserción o actualización de proyecto.
  - Renderizado dinámico de la grilla `#contTablaProyecto` (`#data-table4`) con las acciones operativas correspondientes.
* **Resultado y Efecto de Negocio:** Consolidación de la jerarquía madre de proyectos de red fija habilitados para la apertura de expedientes de obra en el sistema.
* 📌 *Traza Legacy de Verificación:* `controllers/cf_pqt_mantenimiento/C_proyecto.php` (`index`, `makeHTLMTablaProyecto`, `addProyecto`, `getInfoProyecto`, `updateProyecto`).

#### Capacidad 2: Parametrización y Vinculación de Actividades por Subproyecto [HU-FIJ-PSP-02]
* **Propósito Operativo:** Administrar la asignación de actividades de obra, baremos y partidas presupuestales a los subproyectos paquetizados en la pestaña `#panelSubProActividad`, garantizando que cada subproyecto cuente con el catálogo técnico necesario para la liquidación de mano de obra y materiales.
* **Criterios de Entrada:** Selección obligatoria de un subproyecto paquetizado activo (`#selectSubProyecto`) y selección de actividades de obra del catálogo maestro (`#selectActividades`).
* **Lógica de Decisión y Reglas de Negocio:**
  - Recuperación de actividades vinculadas al subproyecto seleccionado y renderizado en la grilla `#contTablaSubProyectoActividad` (`#data-table`).
  - Validación de no duplicidad: verificación previa de que la actividad no se encuentre ya asociada al subproyecto (`existSubProyectoActividad`), disparando `MSG-FIJ-008` en caso de colisión.
  - Registro de nuevas asociaciones en la tabla de vinculación de actividades de subproyecto.
* **Resultado y Efecto de Negocio:** Homologación y control del catálogo de partidas de obra aplicables a cada subproyecto paquetizado para su consumo en la certificación operativa.
* 📌 *Traza Legacy de Verificación:* `controllers/cf_pqt_mantenimiento/C_proyecto.php` (`getSubproActividades`, `makeHTLMTablaActividadSubPro`, `addActiviadSubproyecto`, `getInfoSubProyectoActividad`, `updateProyectoActividad`).

#### Capacidad 3: Gestión y Parametrización del Padrón de Firmas Digitales EECC [HU-FIJ-PSP-03]
* **Propósito Operativo:** Configurar y actualizar la nómina de usuarios y representantes autorizados por Empresa Colaboradora (EECC) en la pestaña `#panelFirmaEmpresaColab`, habilitando los alcances de validación digital para actas de despliegue, operaciones y calidad de red.
* **Criterios de Entrada:** Selección de Empresa Colaboradora (`idEecc`), usuario asignado (`usuarioFirmaEmpresaColab`), tipo de planta (`tipoPlantaFirmaEmpresaColab`) y marcación de roles de certificación (`#chkDespliegueFirma`, `#chkOperacionesFirma`, `#chkCalidadRedFirma`).
* **Lógica de Decisión y Reglas de Negocio:**
  - Consulta y despliegue del padrón completo en la grilla `#tbFirmaEmpresaColab`.
  - Validación de unicidad de registro: verificación de que no exista previamente una configuración activa para el mismo usuario, contrata y tipo de planta (`MSG-FIJ-009`).
  - Actualización atómica de permisos de firma digital (Despliegue, Operaciones, Calidad de Red) en la tabla de firmas de contratas.
* **Resultado y Efecto de Negocio:** Habilitación oficial de los firmantes autorizados para suscribir actas digitales de obra con validez contractual y técnica.
* 📌 *Traza Legacy de Verificación:* `controllers/cf_pqt_mantenimiento/C_proyecto.php` (`getTablaFirmaEmpresaColab`, `getDataFormFirmaEmpresaColab`, `registrarFirmaEmpresaColab`, `actualizarFirmaEmpresaColab`, `getComboUsuariosByFirma`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las definiciones estructurales de proyectos, subproyectos, actividades y firmas parametrizadas en este módulo alimentan directamente la apertura y validación de expedientes de obra (`itemplan`), el cálculo automatizado de partidas de liquidación de mano de obra y el circuito de certificación digital de actas Capex/Opex en HubLean y PlanObra.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path - HU-FIJ-PSP-01):** *Dado que* un Administrador con Permiso DB `198` accede a `/pqt_mproyecto`, *cuando* consulta la pestaña PROYECTO y completa el registro de un nuevo proyecto maestro no existente, *entonces* el sistema persiste el registro en base de datos, genera la entrada en la bitácora de auditoría y actualiza la grilla de proyectos.
* **Escenario de Bloqueo por Duplicidad (HU-FIJ-PSP-02):** *Dado que* el Gestor intenta asociar una actividad de obra que ya se encuentra vinculada al subproyecto seleccionado, *cuando* confirma la orden de guardado en el modal, *entonces* el sistema bloquea la transacción y despliega el mensaje de negocio `"Ya se encuentra asociada esta actividad"`.
* **Escenario Operativo de Firmas Digitales (HU-FIJ-PSP-03):** *Dado que* el Administrador configura un nuevo firmante para una contrata y tipo de planta, *cuando* selecciona las casillas de Despliegue y Calidad de Red y envía el formulario, *entonces* el sistema valida la no existencia de duplicados, persiste la autorización en el padrón de firmas y refresca la tabla visible.
