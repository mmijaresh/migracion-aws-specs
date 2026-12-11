---
flow_id: "FL-FIJ-RT-REG-ITEMPLAN-PQT"
name: "Sub-Flujo de Clonación, Replicación y Alta Rápida de Itemplan Paquetizado"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-022"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/regItemplanPqt"
  permission_db_id: 201
  permission_parent_id: 237
  module_id: 2
  controller: "cf_pqt_plan_obra/C_consulta.php"
  view: "vf_pqt_plan_obra/v_consulta.php"
  model: "mf_pqt_plan_obra/m_pqt_consulta.php"
  rag_collection: "code_docs_fija"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/gestion_integral/consulta_obras_itemplan.md"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-003"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
---

# Sub-Flujo de Clonación y Replicación Técnica de Itemplan (`/crearClonesByIP`)

> **Identificador del Flujo:** `FL-FIJ-RT-CREAR-CLONES-BY-IP`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_pqt_plan_obra/C_consulta.php`  
> **Permiso ID:** `201` (`Gestion de Obra`, Padre `237` - `Gestion Integral`, Módulo: `2`) | **Ruta:** `/crearClonesByIP`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-022`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-004`, `RN-FIJ-009`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar, auditar y gobernar la replicación técnica controlada de expedientes de obra de Red Fija a partir de un Itemplan matriz certificado o con diseño aprobado desde la consola de Consulta de Obras (`/pqt_consulta`), generando nuevos códigos inmutables mediante la función nativa de base de datos `fn_get_itemplan(zonal, proyecto)`, heredando especificaciones de ingeniería, asociando inmutablemente el vínculo con la obra matriz (`itemplan_clonado` / `IP CLON`), reasignando o duplicando órdenes de compra (PO), y tramando órdenes de trabajo en el sistema SIROPE.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Planificador / Gestor [92 / 129] | Empresa Colaboradora / EECC [91] | Administrador / Soporte TI [4 / 101] | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Apertura de Consola de Clonación (`openModalClones`)** | **A / R** | C | I | **S** (Recupera POs activas y renderiza `#tb_po`) |
| **2. Definición de Parámetros (N° Clones, Checks SIROPE/Civil)** | **A / R** | I | I | **S** (Valida rangos permitidos de réplicas) |
| **3. Generación Transaccional de Nuevos Itemplans** | **A / R** | I | **A** | **S** (Ejecuta `fn_get_itemplan`, inserta y migra POs) |
| **4. Integración y Tramado SIROPE** | I | I | I | **S** (Transmite OTs FO y COAX si `checkOT = 1`) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Perfil Activo:** Permiso DB `201` (`Gestion de Obra`) habilitado en la sesión del usuario.
2. **Itemplan Matriz Elegible:** Obra registrada en `planobra` en estado operativo compatible (Diseño, Diseño Ejecutado, En Licencia o Certificado) con atributos de central, subproyecto y zonal completos.
3. **Cantidad de Réplicas:** Número entero positivo de clones a generar (mínimo 1, máximo 10 por transacción).

### 2.2 Inventario de Base de Datos
| Tipo Operación | Tabla MySQL | Descripción Funcional |
|:---:|---|---|
| **SELECT** | `planobra` | Lectura de atributos de ingeniería del expediente matriz (coordenadas, subproyecto, EECC, central). |
| **SELECT** | `subproyecto` | Obtención de parámetros de inversión y código de proyecto corporativo. |
| **SELECT** | `planobra_po` | Consulta de Órdenes de PO de Mano de Obra y Materiales asignadas a la obra matriz. |
| **INSERT** | `planobra` | Creación atómica de los nuevos expedientes hijos marcando `isClon = '1'` e `itemplan_clonado = ?`. |
| **UPDATE** | `planobra_po` | Reasignación o migración de POs seleccionadas hacia el nuevo Itemplan hijo (`migrarPoToClonIP`). |
| **INSERT** | `log_planobra` | Registro inmutable de creación por clonación técnica en la bitácora de auditoría. |

### 2.3 Catálogo Maestro de Estaciones Técnicas
| ID Estación | Denominación Estación | Área Operativa | Tipo de Documentación Asociada |
|:---:|---|:---:|---|
| `1` | TOTAL PLANTA | Global / PEP | Bolsa presupuestal general |
| `2` | COAXIAL | Red HFC / Acceso | Planos de derivación, taps y montantes |
| `3` | FO ALIMENTACIÓN | Transporte Óptico | Fibras troncales y anillos |
| `4` | FO DISTRIBUCIÓN / DISEÑO | Distribución Óptica | Partida estándar `10001-3` / diseño |
| `5` | FIBRA ÓPTICA (FO) | Planta Externa / Riser | Cajas NAP, empalmes y fusión de hilos |
| `6` | LICENCIAS | Gestión Municipal | Autorizaciones de zanja y vías |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Configuración de Parámetros de Replicación y Persistencia

```mermaid
flowchart TD
    subgraph Fase1["Fase 1: Configuración de Replicación"]
        A1["Clic en icono de Replicación en grilla"] --> A2["Consultar planillas de obra asociadas a la obra matriz"]
        A2 --> A3["Renderizar modal de clonación con listado de planillas"]
    end

    subgraph Fase2["Fase 2: Parámetros y Validación"]
        A3 --> B1["Usuario define cantidad de clones a generar"]
        B1 --> B2["Opcional: Marca integración de órdenes de trabajo SIROPE"]
        B2 --> B3["Opcional: Selecciona planillas a migrar a las obras réplica"]
        B3 --> B4["Confirmar generación de clones"]
    end

    subgraph Fase3["Fase 3: Persistencia e Integración"]
        B4 --> C1["Iniciar persistencia transaccional"]
        C1 --> C2["Generar nuevo correlativo de Itemplan oficial"]
        C2 --> C3["Registrar obra réplica vinculada a la obra matriz"]
        C3 --> C4["Migrar o duplicar planillas seleccionadas"]
        C4 --> C5["Opcional: Enviar tramas de creación de OTs a SIROPE"]
        C5 --> C6["Consolidar cambios definitivamente en base de datos"]
        C6 --> C7["Retornar confirmación de éxito y refrescar grilla"]
    end
```

---

## 4. Diagramas del Proceso

### 4.1 Diagrama de Flujo E2E (Mermaid Nativo)

```mermaid
flowchart TD
    nodo_inicio["🟢 Inicio: Gestor pulsa icono Replicación en grilla"] --> nodo_load_pos["Consultar planillas de la obra matriz"]
    nodo_load_pos --> nodo_show_modal["Desplegar modal de clonación"]
    
    nodo_show_modal --> nodo_user_inputs["Ingresar cantidad de clones, opciones SIROPE y planillas"]
    nodo_user_inputs --> nodo_submit["Confirmar generación de obras clonadas"]
    
    nodo_submit --> nodo_eval_inputs{"¿Parámetros válidos?<br>(Cantidad > 0 y sesión activa)"}
    nodo_eval_inputs -- "Inválidos" --> nodo_err_params["🔴 Error en parámetros de entrada"]
    nodo_eval_inputs -- "Válidos" --> nodo_start_trans["Iniciar persistencia transaccional en base de datos"]
    
    nodo_start_trans --> nodo_loop_clon["Iterar por cada copia solicitada"]
    nodo_loop_clon --> nodo_gen_cod["Generar correlativo de Itemplan oficial"]
    nodo_gen_cod --> nodo_guarda_master["Registrar obra clonada en plan de obra vinculada a la matriz"]
    
    nodo_guarda_master --> nodo_eval_migra_po{"¿Se seleccionaron planillas para migrar?"}
    nodo_eval_migra_po -- "Sí" --> nodo_migra_po["Asociar planillas seleccionadas al nuevo Itemplan"]
    nodo_eval_migra_po -- "No" --> nodo_eval_sirope
    
    nodo_migra_po --> nodo_eval_sirope{"¿Requiere integración SIROPE?"}
    nodo_eval_sirope -- "Sí" --> nodo_send_sirope["Transmitir solicitud de creación de órdenes en SIROPE"]
    nodo_eval_sirope -- "No" --> nodo_eval_loop
    nodo_send_sirope --> nodo_eval_loop
    
    nodo_eval_loop{"¿Quedan copias pendientes?"}
    nodo_eval_loop -- "Sí" --> nodo_loop_clon
    nodo_eval_loop -- "No" --> nodo_commit_trans["Consolidar cambios definitivamente en base de datos"]
    
    nodo_commit_trans --> nodo_resp_ok["Retornar confirmación de creación exitosa"]
    nodo_resp_ok --> nodo_end_ok["🔴 Fin de Clonación"]
    nodo_err_params --> nodo_end_err["🔴 Fin con Error"]
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Planificador / Gestor [92]
    participant UI as Consola Web de Consulta
    participant BE as Orquestador Backend de Gestión de Obra
    participant MCons as Gestor de Obras
    participant MPo as Gestor de Planillas
    participant MSir as Integración SIROPE
    participant DB as Base de Datos

    U->>UI: 1. Selecciona acción de Replicación de Obra
    UI->>BE: 2. Solicitar planillas activas de la obra matriz
    BE->>DB: 3. Consultar planillas de obra vinculadas
    DB-->>BE: 4. Retorna listado de planillas
    BE-->>UI: 5. Despliega modal de clonación con planillas disponibles
    
    U->>UI: 6. Define cantidad de clones, opciones SIROPE y confirma
    UI->>BE: 7. Transmitir solicitud de replicación de obra
    BE->>DB: 8. Iniciar persistencia atómica en base de datos
    
    loop Para cada copia solicitada (1..N)
        BE->>DB: 9. Solicitar generación de nuevo correlativo de Itemplan
        DB-->>BE: 10. Retorna nuevo código de obra
        BE->>MCons: 11. Registrar nueva obra réplica vinculada a la matriz
        BE->>DB: 12. Insertar obra clonada en plan de obra
        opt Migración de Planillas
            BE->>MPo: 13. Reasignar planillas seleccionadas al nuevo Itemplan
            BE->>DB: 14. Actualizar planillas con el nuevo código de obra
        end
        opt Integración SIROPE
            BE->>MSir: 15. Solicitar creación de órdenes de trabajo en SIROPE
            MSir-->>BE: 16. Confirma acuse de creación
        end
    end
    
    BE->>DB: 17. Consolidar cambios definitivamente en base de datos
    BE-->>UI: 18. Notificar creación exitosa de las obras clonadas
    UI-->>U: 19. Despliega confirmación y refresca grilla de obras
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes de Interfaz y Selectores
| Selector / Elemento UI | Tipo de Componente | Etiqueta en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `[onclick*="openModalCrearClones"]` | Icono Acción Grilla | `<i class="zmdi zmdi-copy" title="Crear Clones"></i>` | Abre modal flotante `#modalCrearClones`. |
| `#modalCrearClones` | Ventana Modal | Clonación de Itemplan | Contenedor principal para configurar parámetros de replicación. |
| `#nroClones` | Input Numérico | Cantidad de Copias | Número entero de réplicas a emitir (1 a 10). |
| `#checkOT` | Checkbox | ¿Requiere OT Sirope? | Si está activo, desencadena tramas de creación de OTs en SIROPE. |
| `#checkObraCivil` | Checkbox | Solo Obra Civil | Bandera que restringe la clonación a partidas civiles. |
| `#tb_po` | Grilla DataTables | Órdenes de PO Disponibles | Muestra POs del expediente matriz con checkbox para asociarlas a la nueva obra. |
| `#btnGuardarClon` | Botón Primario | Generar Clones | Transmite la solicitud para registrar las obras clonadas en base de datos. |

### 5.2 Controladores, Vistas y Modelos Backend
- **Controlador Legacy:** `cf_pqt_plan_obra/C_consulta.php`
- **Vista Legacy:** `vf_pqt_plan_obra/v_consulta.php`
- **Modelos SQL Legacy:** `mf_pqt_plan_obra/m_pqt_consulta.php`, `mf_pqt_plan_obra/m_pqt_planobra.php` y `mf_log/M_integracion_sirope.php`

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Cantidad de clones nula o cero** | `MSG-FIJ-006A` | `nroClones == 0` | Validación de Parámetros | Bloqueo transaccional | Debe ingresar una cantidad de copias para guardar!! |
| **Error al traer obra matriz** | `MSG-FIJ-006B` | `infoIP == null` | Validación de Integridad | Excepción en servidor | Hubo un error al traer la información del itemplan a clonar!! |
| **Fallo en inserción de planobra** | `MSG-FIJ-006C` | `affected_rows != 1` | Persistencia en BD | Rollback transaccional | Error al insertar en la tabla planobra |
| **Falta código de Itemplan** | `MSG-FIJ-006D` | `itemplan == null` | Parámetros de Entrada | Bloqueo en servidor | Hubo un error al recibir el itemplan |
| **Sesión de usuario expirada** | `MSG-GLO-002` | `Sin sesión activa` | Seguridad / Core RBAC | Bloqueo transaccional | Su sesión a caducado, actualizar la página |
| **Permiso RBAC insuficiente** | `MSG-GLO-001` | `hasPermiso == false` | Seguridad / Autorización | Bloqueo de acceso | Redirige automáticamente a la pantalla de login |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Secuencia Obligatoria de Estados del Itemplan):** Las obras réplica asumen el estado de alta inicial `PRE-REGISTRO` (8).
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** La clonación requiere usuario logueado con Permiso DB `201` y auditoría en `log_planobra`.
* **`RN-FIJ-001` (Identificación Única de Obra e Inmutabilidad):** Todo nuevo Itemplan se genera mediante la función nativa `fn_get_itemplan(zonal, proyecto)` garantizando correlatividad e irrepetibilidad.
* **`RN-FIJ-004` (Estado Inicial en Clonación de Obra):** Define las reglas presupuestales de herencia de montos para expedientes clonados.
* **`RN-FIJ-009` (Herencia y Trazabilidad de Clonación):** Todo expediente réplica exhibe la bandera `isClon = 1` y almacena inmutablemente su referencia a la matriz en `itemplan_clonado` (`IP CLON`).

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente subflujo se consolida en 1 historia atómica de alcance integral:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Replicación Técnica y Clonación de Itemplans [HU-FIJ-022]
* **Propósito Operativo:** Proveer la interfaz modal interactiva y los servicios backend transaccionales para generar réplicas controladas de obras de Red Fija, emitiendo correlativos únicos vía `fn_get_itemplan`, heredando especificaciones técnicas, reasignando POs y gestionando tramas automáticas con SIROPE.
* **Criterios de Entrada:** Usuario autenticado con Permiso DB `201`. Selección de la acción de clonación en la grilla de consulta. Definición de cantidad de copias e identificación de POs a migrar.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Extracción de Atributos y Generación de Código:** Invoca `fn_get_itemplan(po.idZonal, sp.idProyecto)` para cada réplica solicitada.
  - **Eje 2: Inserción Atómica y Vínculo de Clon:** Inserta en `planobra` asignando `isClon = 1` y vinculando el expediente matriz en `itemplan_clonado`.
  - **Eje 3: Reasignación de POs y SIROPE:** Si se seleccionaron POs, actualiza `planobra_po` al nuevo Itemplan. Si `checkOT = 1`, dispara comunicación con SIROPE vía `el servicio de integración SIROPE`.
* **Resultado y Efecto de Negocio:** Aceleración en el despliegue de complejos inmobiliarios y clústeres de fibra óptica, reducción de errores de digitación y trazabilidad total entre la obra matriz y sus derivaciones.
* 📌 **Traza Legacy de Verificación:** Métodos `openModalClones()`, `getPoMatAndMoByItemplan()` y `crearClonesByItemplan()` en `controllers/cf_pqt_plan_obra/C_consulta.php`, vista `views/vf_pqt_plan_obra/v_consulta.php` y modelo `models/mf_pqt_plan_obra/m_pqt_consulta.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Consola Detalle de Obra (`/pqt_gestionarObra`):** Despliega el badge `CLON = SI` e hipervincula el Itemplan matriz.
2. **Plataforma Externa SIROPE:** Procesa las solicitudes de alta de órdenes de trabajo vinculadas a las obras réplica.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Clonación Exitosa de Obra Matriz con Reasignación de PO
* **Dado que** un Planificador Técnico con Permiso DB `201` selecciona replicar una obra matriz que cuenta con 2 órdenes PO activas,
* **Cuando** ingresa `nroClones = 1`, marca `checkOT = 1`, selecciona una de las POs y confirma la operación,
* **Entonces** el sistema genera un nuevo código correlativo de Itemplan, crea el registro en `planobra` con `isClon = 1`, reasigna la PO seleccionada al nuevo expediente y confirma: `"Se crearon los clones correctamente!!"`.

#### Escenario 2: Rechazo por Cantidad de Clones Inválida
* **Dado que** el operador ingresa `nroClones = 0` en el formulario modal,
* **Cuando** pulsa en `"Generar Clones"`,
* **Entonces** el sistema bloquea la transacción y notifica: `"Debe ingresar una cantidad de copias para guardar!!"`.
