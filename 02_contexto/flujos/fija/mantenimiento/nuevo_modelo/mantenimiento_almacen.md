---
flow_id: "FL-FIJ-RT-MANTALMACEN"
name: "Consola de Mantenimiento de Almacenes Logísticos SAP"
domain: "fija"
subdomain: "mantenimiento"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-137"
  child_stories:
    - "HU-FIJ-137"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "mantAlmacen"
  permission_db_id: 170
  controller: "controllers/cf_mantenimiento/C_bandeja_almacen.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Flujo Oficial de Mantenimiento de Almacenes Logísticos SAP (`mantAlmacen`)

> **Identificador del Flujo:** `FL-FIJ-RT-MANTALMACEN`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio / Bounded Context:** `mantenimiento`  
> **Sistema Orquestador:** `Plan Obra 2.0 / HubLean`  
> **Controlador Backend:** `controllers/cf_mantenimiento/C_bandeja_almacen.php`  
> **Vista de Interfaz:** `views/vf_mantenimiento/v_bandeja_almacen.php`  
> **Modelo de Datos:** `models/mf_utils/m_utils.php`  
> **Permiso ID:** `170` (Mantenimiento Almacen) | **Ruta:** `mantAlmacen`  
> **Épica Madre:** `HL-137` (Registro y gestión de almacenes) | **Historias Hijas:** `HU-FIJ-137`  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`  
> **Estado:** `IN_REVIEW` (En Proceso de Homologación y Validación SSOT)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Proporcionar la consola unificada para el mantenimiento y administración del catálogo maestro de **Almacenes Logísticos SAP (`mantAlmacen`)** en el dominio de Red Fija.

Este componente gestiona la vinculación operativa entre Centros Logísticos SAP (`codCentro`), Almacenes Logísticos SAP (`codAlmacen`), Jefaturas Territoriales de Red Fija (`idJefatura`) y la Empresa Colaboradora (contrata / EECC titular `idEECC`) responsable de la custodia de materiales de obra. Sin esta homologación previa en el sistema maestro, queda inhabilitada la emisión de vales de reserva de materiales y la liquidación de consumos en obras de infraestructura de Planta Externa e Interna.

### 1.2 Alcance
El alcance comprende:
1. **Consulta y Visualización de Almacenes:** Despliegue de la grilla de almacenes homologados con su centro logístico, jefatura territorial y empresa colaboradora titular.
2. **Alta de Nuevo Almacén SAP:** Registro transaccional de un nuevo almacén vinculando centro, almacén, jefatura y contrata, con verificación bloqueante de duplicidad por par territorial y contrata.
3. **Actualización de Parámetros de Almacén:** Edición de los códigos de centro y almacén SAP asignados a una jefatura y empresa colaboradora previamente parametrizada.
4. **Trazabilidad y Auditoría Inmutable:** Registro secuencial de cada inserción o modificación en la bitácora de auditoría histórica (`log_jefatura_sap_x_empresacolab`).

### 1.3 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | Gestor Soporte / Administrador [Perfiles ADMINISTRADOR / SOPORTE] | Empresa Colaboradora [Perfiles EECC / JEFE DE OBRA EECC] | HubLean (Sistema Orquestador) |
| :--- | :---: | :---: | :---: |
| **1. Inicialización de Consola y Recuperación de Catálogos** | **A / R** | I | **S** (Recupera Catálogos y Grilla) |
| **2. Consulta de Almacenes Homologados** | **A / R** | I | **R** (Ejecuta Filtros y Renderiza) |
| **3. Registro Transaccional de Almacén SAP** | **A / R** | I | **R** (Valida Duplicidad y Persiste) |
| **4. Actualización de Códigos Centro / Almacén** | **A / R** | I | **R** (Actualiza Parámetros y Log) |
| **5. Consulta de Almacenes en Reserva de Materiales** | I | **A / R** | **C** (Aplica Homologación Vigente) |

---

## 2. Precondiciones y Catálogos de Dominio

Para operar satisfactoriamente en la consola `mantAlmacen`, deben cumplirse obligatoriamente las siguientes condiciones de negocio y precondiciones del sistema:

1. **Sesión Activa y Permisos RBAC:** El usuario debe contar con sesión corporativa activa y tener asignado en su árbol de permisos el Permiso DB `170` (`Mantenimiento Almacen`), disponible para los perfiles `ADMINISTRADOR` (Perfil ID: 4) y `SOPORTE` (Perfil ID: 101).
2. **Catálogo Maestro de Empresas Colaboradoras (EECC):** Las empresas colaboradoras deben encontrarse registradas en estado activo en el catálogo maestro (`empresacolab`). Por regla de negocio, se excluyen los registros internos o inoperativos del catálogo.
3. **Catálogo Maestro de Jefaturas Territoriales SAP:** Las jefaturas zonales deben encontrarse vigentes en la tabla maestra de jefaturas (`jefatura_sap`), clasificadas por zonales de Lima y Provincias.

| N° | Catálogo de Dominio | Fuente de Datos / Maestro | Alcance Operativo |
| :---: | :--- | :--- | :--- |
| 01 | **Empresas Colaboradoras (EECC)** | Maestro `empresacolab` | Contratas homologadas de Red Fija habilitadas para custodia de materiales |
| 02 | **Jefaturas Territoriales SAP** | Maestro `jefatura_sap` | Sedes zonales de gestión territorial (Lima y Provincias) |
| 03 | **Centros Logísticos SAP** | Catálogo SAP MM (`codCentro`) | Centros logísticos de suministro y abastecimiento (ej. PR01, PR02) |
| 04 | **Almacenes SAP** | Catálogo SAP MM (`codAlmacen`) | Ubicaciones físicas y lógicas de inventario asignadas a cada contrata |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Carga Inicial y Consulta de Catálogo General
1. **Acceso a la Consola:** El usuario accede a la ruta `mantAlmacen`. El sistema valida la sesión y el Permiso DB `170`.
2. **Despliegue del Catálogo:** El sistema ejecuta la recuperación del consolidado de almacenes SAP activos cruzando jefaturas y contratas, presentando la grilla principal con el identificador correlativo, centro logístico, código de almacén, jefatura territorial y empresa colaboradora.
3. **Consulta Focalizada:** Si el usuario requiere inspeccionar un almacén específico, utiliza los selectores de búsqueda para filtrar la grilla por jefatura o empresa colaboradora.

### 3.2 Modalidad de Alta / Registro de Almacén SAP
1. **Apertura de Formulario de Registro:** El usuario hace clic en la acción de nuevo registro, desplegándose la ventana modal `#modalRegAlmacen`.
2. **Captura de Parámetros:** El usuario selecciona la Jefatura Territorial (`#idJefatura`) y la Empresa Colaboradora (`#idEECC`) desde las listas desplegables alimentadas por el catálogo maestro.
3. **Ingreso de Nomenclatura SAP:** El usuario digita el Código de Centro SAP (`#codCentro`) y el Código de Almacén SAP (`#codAlmacen`).
4. **Validación de Unicidad y Persistencia:** Al confirmar el registro, el sistema valida de manera atómica que no exista un almacén previamente asociado a esa jefatura y contrata. Si la combinación es única, persiste la asignación en la base de datos, genera la entrada en la bitácora de auditoría inmutable y refresca la grilla.

### 3.3 Modalidad de Edición / Actualización de Almacén SAP
1. **Selección del Registro:** En la grilla de almacenes, el usuario presiona el icono de edición correspondiente a la fila del almacén a modificar.
2. **Carga de Datos en Formulario:** El sistema recupera el detalle del almacén seleccionado y abre la ventana modal `#modalEditAlmacen`, precargando la jefatura y empresa colaboradora asociadas en modo bloqueado/referencial.
3. **Actualización de Parámetros SAP:** El usuario actualiza los valores del Código de Centro SAP (`#codCentro2`) y Código de Almacén SAP (`#codAlmacen2`).
4. **Confirmación y Auditoría:** Al guardar los cambios, el sistema ejecuta la actualización en la base de datos, registra la transacción con marca de tiempo y usuario en la bitácora de auditoría (`log_jefatura_sap_x_empresacolab`) y actualiza la grilla de visualización.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart TD con Subgrafos)

```mermaid
flowchart TD
    subgraph sub_acceso ["1. Acceso y Validación de Gobernanza"]
        st_inicio(["Inicio: Acceso a Consola mantAlmacen"]) --> act_valida_sesion["Validar Sesión Activa de Usuario"]
        act_valida_sesion --> gw_permiso{"¿Usuario cuenta con Permiso DB 170?"}
        gw_permiso -->|No| act_bloqueo["Redirigir a Inicio de Sesión o Bloquear Acceso"]
        gw_permiso -->|Sí| act_recupera_maestro["Consultar Almacenes, Jefaturas y Contratas en Base de Datos"]
        act_recupera_maestro --> act_despliega_grilla["Renderizar Consola con Grilla Principal de Almacenes"]
    end

    subgraph sub_gestion ["2. Gestión Operativa de Almacenes SAP"]
        act_despliega_grilla --> gw_tipo_operacion{"¿Qué operación desea ejecutar el Gestor?"}
        
        gw_tipo_operacion -->|Alta de Almacén| act_abre_modal_alta["Abrir Formulario de Registro de Almacén"]
        act_abre_modal_alta --> act_captura_alta["Ingresar Jefatura, Contrata, Centro y Almacén SAP"]
        act_captura_alta --> gw_valida_duplicado{"¿Ya existe almacén para esta Jefatura y Contrata?"}
        gw_valida_duplicado -->|Sí| act_alerta_duplicado["Notificar Registro Duplicado de Almacén"]
        act_alerta_duplicado --> act_captura_alta
        gw_valida_duplicado -->|No| act_persiste_alta["Registrar Nueva Homologación de Almacén en Base de Datos"]
        
        gw_tipo_operacion -->|Modificación de Parámetros| act_abre_modal_edicion["Abrir Formulario de Edición de Almacén"]
        act_abre_modal_edicion --> act_captura_edicion["Actualizar Códigos de Centro y Almacén SAP"]
        act_captura_edicion --> act_persiste_edicion["Actualizar Parámetros de Almacén en Base de Datos"]
    end

    subgraph sub_auditoria ["3. Trazabilidad y Cierre Transaccional"]
        act_persiste_alta --> act_inserta_log["Insertar Registro en Bitácora de Auditoría"]
        act_persiste_edicion --> act_inserta_log
        act_inserta_log --> act_refresca_grilla["Refrescar Grilla de Almacenes Homologados"]
        act_refresca_grilla --> st_fin(["Fin: Operación de Almacén Finalizada con Éxito"])
        act_bloqueo --> st_fin
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Logístico / Administrador
    participant UI as Consola Web mantAlmacen
    participant Backend as Orquestador Backend
    participant BD as Base de Datos PostgreSQL

    Gestor->>UI: 1. Accede al módulo de Mantenimiento de Almacenes
    UI->>Backend: 2. Solicita carga de consola y catálogo de almacenes
    Backend->>Backend: 3. Valida credenciales de sesión y Permiso DB 170
    Backend->>BD: 4. Consulta almacenes homologados con jefatura y contrata
    BD-->>Backend: 5. Retorna listado de almacenes activos
    Backend-->>UI: 6. Presenta pantalla principal con grilla de almacenes

    alt Caso A: Registro de Nuevo Almacén SAP
        Gestor->>UI: 7a. Abre formulario de alta de almacén
        UI->>Backend: 8a. Solicita combos de jefaturas y contratas
        Backend->>BD: 9a. Consulta catálogos maestros de jefaturas y contratas
        BD-->>Backend: 10a. Retorna opciones para listas desplegables
        Backend-->>UI: 11a. Renderiza formulario con listas cargadas
        Gestor->>UI: 12a. Completa formulario con centro, almacén, jefatura y contrata
        Gestor->>UI: 13a. Presiona botón de guardar almacén
        UI->>Backend: 14a. Transmite datos de alta de almacén
        Backend->>BD: 15a. Verifica si existe registro para la jefatura y contrata
        alt Registro Duplicado
            BD-->>Backend: 16a. Notifica existencia previa de asignación
            Backend-->>UI: 17a. Muestra alerta de almacén duplicado para la jefatura y contrata
        else Asignación Válida
            Backend->>BD: 18a. Inserta nuevo almacén en tabla de homologación
            Backend->>BD: 19a. Registra evento en bitácora de auditoría histórica
            BD-->>Backend: 20a. Confirma persistencia transaccional
            Backend-->>UI: 21a. Retorna confirmación de alta y grilla actualizada
            UI-->>Gestor: 22a. Informa registro exitoso y refresca listado
        end
    else Caso B: Modificación de Almacén SAP Existente
        Gestor->>UI: 7b. Selecciona almacén a modificar en la grilla
        UI->>Backend: 8b. Solicita detalle del almacén seleccionado
        Backend->>BD: 9b. Consulta datos de homologación por jefatura y contrata
        BD-->>Backend: 10b. Retorna datos del almacén seleccionado
        Backend-->>UI: 11b. Despliega modal de edición con datos precargados
        Gestor->>UI: 12b. Modifica códigos de centro y almacén SAP
        Gestor->>UI: 13b. Presiona botón de actualizar parámetros
        UI->>Backend: 14b. Transmite parámetros actualizados
        Backend->>BD: 15b. Actualiza códigos en tabla de homologación
        Backend->>BD: 16b. Registra evento de modificación en bitácora de auditoría
        BD-->>Backend: 17b. Confirma actualización transaccional
        Backend-->>UI: 18b. Retorna confirmación y grilla actualizada
        UI-->>Gestor: 19b. Informa actualización exitosa y refresca grilla
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Grilla Principal de Almacenes Homologados (`#data-table`)

| Columna | Etiqueta UI | Tipo de Control | Origen de Datos / Regla de Negocio |
| :--- | :--- | :--- | :--- |
| **Correlativo** | `#` | Texto Numérico | Índice secuencial de filas desplegadas en pantalla. |
| **Código Centro** | `CODIGO CENTRO` | Texto Alfanumérico | Código de centro logístico SAP (`codCentro`), en mayúsculas. |
| **Código Almacén** | `CODIGO ALMACEN` | Texto Alfanumérico | Código de almacén logístico SAP (`codAlmacen`), en mayúsculas. |
| **Jefatura** | `JEFATURA` | Texto Descriptivo | Descripción de la sede territorial asociada (`jefatura_sap.descripcion`). |
| **Empresa Colaboradora** | `EE.CC.` | Texto Descriptivo | Nombre formal de la empresa colaboradora titular (`empresacolab.empresaColabDesc`). |
| **Acción** | `ACCIÓN` | Botón Icono de Edición | Desencadena la apertura de la ventana de edición (`#modalEditAlmacen`). |

### 5.2 Formulario de Registro de Nuevo Almacén (`#modalRegAlmacen`)

| Control UI | Tipo de Componente | Regla de Validación y Comportamiento |
| :--- | :--- | :--- |
| **Selector Jefatura** | Lista Desplegable (`#idJefatura`) | Selección obligatoria de una Jefatura Territorial SAP vigente. |
| **Selector Empresa Colaboradora** | Lista Desplegable (`#idEECC`) | Selección obligatoria de una Empresa Colaboradora titular del inventario. |
| **Código Centro** | Campo de Texto (`#codCentro`) | Código alfanumérico del Centro SAP (ej. PR01, PR02), obligatorio. Se almacena en mayúsculas. |
| **Código Almacén** | Campo de Texto (`#codAlmacen`) | Código alfanumérico del Almacén SAP (ej. BW16, BU24), obligatorio. Se almacena en mayúsculas. |
| **Botón Guardar** | Botón de Acción (`#btnSaveMat`) | Valida integridad y unicidad; persiste el nuevo registro de almacén. |

### 5.3 Formulario de Edición de Almacén (`#modalEditAlmacen`)

| Control UI | Tipo de Componente | Regla de Validación y Comportamiento |
| :--- | :--- | :--- |
| **Selector Jefatura** | Lista Desplegable (`#idJefatura`) | Visualización bloqueada de la Jefatura Territorial asignada al registro. |
| **Selector Empresa Colaboradora** | Lista Desplegable (`#idEECC`) | Visualización bloqueada de la Empresa Colaboradora asignada al registro. |
| **Código Centro** | Campo de Texto (`#codCentro2`) | Modificación del código alfanumérico de Centro SAP. |
| **Código Almacén** | Campo de Texto (`#codAlmacen2`) | Modificación del código alfanumérico de Almacén SAP. |
| **Botón Actualizar** | Botón de Acción (`#btnSaveEdit`) | Confirma los cambios y actualiza la homologación en base de datos. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Sesión inactiva o expirada | `MSG-FIJ-066` | `ERR_SESSION_EXPIRED` | Seguridad y Accesos | Cierre de transacción y redirección | "Su sesion ha experiado, ingrese nuevamente!!" |
| Campos obligatorios incompletos | `MSG-FIJ-067` | `ERR_INCOMPLETE_DATA` | Soporte y Operaciones | Bloqueo de persistencia | "Hubo un error al traer los datos a registrar, intentelo de nuevo!!" |
| Registro de almacén duplicado | `MSG-FIJ-068` | `ERR_DUPLICATE_ALMACEN` | Logística y Abastecimiento | Rechazo de inserción en base de datos | "Ya existe este almacen relacionado con esta jefatura y empresa colaboradora, ingrese otro porfavor!!" |
| Error en consulta de detalle de almacén | `MSG-FIJ-069` | `ERR_FETCH_DETAIL` | Soporte y Operaciones | Bloqueo de modal de edición | "Hubo un error al traer el almacen!!" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Control de Acceso Basado en Roles y Permisos):** Todo acceso a la consola de administración de almacenes exige verificación mandatoria del Permiso DB `170` en el árbol de permisos del usuario (`fija:maintenance:manage`). Intentos de acceso sin las credenciales requeridas son bloqueados y redirigidos al inicio de sesión.
* **RN-GLO-002 (Auditoría e Inmutabilidad de Trazabilidad):** Toda operación de alta o modificación de un almacén logístico SAP genera un registro inmutable en la tabla de bitácora (`log_jefatura_sap_x_empresacolab`), almacenando el usuario responsable, la fecha/hora del servidor y el tipo de actividad realizada (`insert` o `update`).
* **RN-FIJ-001 (Homologación Territorial y Unicidad de Almacén SAP por Contrata):** En el dominio de Red Fija, cada combinación de Jefatura Territorial (`idJefatura`) y Empresa Colaboradora (`idEmpresaColab`) admite un único Almacén Logístico SAP homologado en el sistema maestro. Toda solicitud de registro para un par territorial y contrata preexistente es rechazada por regla de unicidad.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consola de Mantenimiento de Almacenes Logísticos SAP [HU-FIJ-137]
* **Propósito Operativo:** Administrar la homologación, consulta, alta y edición de Centros Logísticos y Almacenes SAP asociados a Jefaturas Territoriales y Empresas Colaboradoras en Red Fija.
* **Criterios de Entrada:** Usuario autenticado con Permiso DB `170` (`Mantenimiento Almacen`), parámetros de Centro SAP, Almacén SAP, Jefatura Territorial y Empresa Colaboradora.
* **Lógica de Decisión y Reglas de Negocio:** Validación de unicidad de almacén por jefatura y contrata (`countAlmacenByJefaEECC`), obligatoriedad de campos alfanuméricos, verificación de sesión y registro de auditoría transaccional.
* **Resultado y Efecto de Negocio:** Homologación oficial persistida en la base de datos de Red Fija y disponibilidad inmediata de los almacenes para las operaciones de reserva y liquidación de materiales de obra.
* 📌 *Traza Legacy de Verificación:* `controllers/cf_mantenimiento/C_bandeja_almacen.php` (`mantAlmacen`, `registrarAlmacen`, `updateAlmacen`, `getDetalleAlmacen`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
* **Gestión de Materiales y Vales de Reserva:** Garantiza que los insumos y materiales despachados a las contratas en órdenes de compra se imputen a un almacén logístico SAP válido y homologado para la jefatura correspondiente.
* **Liquidación y Auditoría Logística:** Facilita la conciliación entre los consumos reportados en Plan Obra 2.0 y los inventarios reales en los almacenes de SAP MM.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario 1 (Happy Path - Alta Exitosa de Almacén):**
  - *Dado que* un Administrador con Permiso DB `170` accede a la consola `#modalRegAlmacen`.
  - *Cuando* selecciona una Jefatura y Contrata válidas, ingresa un Centro SAP y Almacén SAP no registrados previamente y presiona guardar.
  - *Entonces* el sistema persiste la asignación, genera el registro de auditoría en la base de datos y despliega el nuevo registro en la grilla `#data-table`.
* **Escenario 2 (Validación Bloqueante - Registro Duplicado):**
  - *Dado que* un Administrador intenta registrar un almacén para una Jefatura y Contrata que ya cuentan con un almacén asociado.
  - *Cuando* presiona el botón de guardar.
  - *Entonces* el sistema bloquea la transacción, revierte cualquier cambio y despliega el mensaje literal de excepción `MSG-FIJ-068`.
