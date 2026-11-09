---
flow_id: "FL-FIJ-RT-REGINDPI"
name: "Flujo Oficial de Negocio: Registro Individual de Obra de Planta Interna"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "2.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-290"
    - "HU-FIJ-291"
    - "HU-FIJ-292"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "regindPI"
  permission_db_id: 92
  controller: "cf_plan_obra/C_planobra_pi.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
---

# Flujo Oficial de Negocio: Registro Individual de Obra de Planta Interna (`regindPI`)

> **Identificador del Flujo:** `FL-FIJ-RT-REGINDPI`  
> **Propósito Operativo:** Alta individual, cálculo de calendario operativo, validación de cupos por subproyecto y formalización de obras de infraestructura de Planta Interna (PIN), equipamiento de cabeceras, acondicionamiento de centrales y nodos de transmisión.  
> **Ruta Legacy de Acceso:** `regindPI` (Permiso DB: `92` - Registro Obra PIN, Módulo Padre 54: Planta Interna)  
> **Dominio:** Red Fija (`fija`) | **Subdominio:** Despliegue Fija (`despliegue_fija`)  
> **Sistema Orquestador:** PlanObra 2.0 / HubLean  
> **Controlador Legacy:** `cf_plan_obra/C_planobra_pi.php` | **Vista Legacy:** `vf_plan_obra/v_registro_individual_pi.php`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-290`, `HU-FIJ-291`, `HU-FIJ-292`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operativo
El **Registro Individual de Obra de Planta Interna** constituye la consola especializada para la generación de Itemplan y alta individual de expedientes técnicos de infraestructura de Planta Interna (PIN), acondicionamiento de salas de transmisión, cabeceras de fibra óptica (FTTH) / coaxial (HFC) y equipamiento activo de red.

El módulo administra dos modalidades de asignación territorial de empresas colaboradoras según el parámetro operativo de entrada:
1. **Modalidad Estándar Zonal (`regindPI`):** Restringe la Empresa Colaboradora (EECC) a la contrata asignada territorialmente en el maestro de centrales para el nodo técnico seleccionado.
2. **Modalidad Zonal Libre (`regindPI?zonal=true`):** Activa el modo de cobertura nacional no restringida por zonal, permitiendo adjudicar proyectos de Planta Interna a contratas homologadas a nivel nacional e inscribiendo la bitácora de excepción zonal.

### 1.2 Matriz RACI

| Actividad Operativa / Fase | Gestor de Planta Interna (TDP) | Supervisor de Contratista (EECC) | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Conmutación de Modo (Zonal vs Libre) y Selección de Nodo PIN** | **A / R** | C | **S** |
| **2. Selección de Subproyecto PIN y Validación de Cupos** | I | **A / R** | **R** |
| **3. Cálculo de Fecha Prevista y Tramado de Integración** | I | I | **A / R** |
| **4. Inscripción de Obra PIN y Registro de Trazabilidad Zonal** | **A / R** | I | **R** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Acceso y Operación
* **Autenticación Obligatoria:** El usuario debe contar con sesión activa y el Permiso DB `92` asignado en su rol RBAC.
* **Disponibilidad de Módulo:** El sistema no debe encontrarse bajo suspensión temporal por ventana de mantenimiento operativo.
* **Cupo Autorizado de Subproyecto:** El subproyecto seleccionado debe poseer saldo disponible de expedientes para la fase presupuestal anual activa.

### 2.2 Catálogos de Dominio
* **Catálogo de Tipologías de Planta Interna (`RN-FIJ-001`):** Clasifica los proyectos y subproyectos activos correspondientes a Infraestructura y Equipamiento de Planta Interna (`Tipo de Planta: 2`).
* **Catálogo de Centrales Técnicas y Nodos PIN:** Catálogo de nodos y cabeceras centrales paquetizadas con su zonal territorial y empresa colaboradora titular.
* **Catálogo de Empresas Colaboradoras No Zonales:** Relación de contratistas homologados autorizados para ejecución nacional sin restricción geográfica.
* **Catálogo de Estados de Plan de Obra:**
  - `Pre-Registro / Generado [1]`: Estado inicial asignado al completar la inscripción formal de la obra PIN.
  - `Pre-Diseño / Cotización [2]`: Estado transaccional para evaluación de expediente y partida presupuestal.
  - `Cancelado [6]`: Estado terminal que no consume cupo en el cómputo de expedientes por fase.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Estándar Zonal (Asignación Territorial por Central)
1. **Acceso a la Consola:** El operador ingresa a la consola a través de la ruta `regindPI`. El sistema verifica permisos y carga el catálogo de proyectos de Planta Interna y centrales paquetizadas.
2. **Selección de Proyecto y Subproyecto:** El usuario selecciona la categoría del proyecto y el subproyecto específico. El sistema evalúa el límite de cupos anuales autorizados para la fase actual.
3. **Selección de Central y Asociación Zonal:** Al escoger el nodo técnico o central telefónica, la interfaz determina la zonal territorial y recupera automáticamente la contrata titular adjudicada a dicho nodo.
4. **Cálculo de Cronograma Previsto:** Al ingresar la fecha de inicio, el motor calcula la fecha estimada de término en función del plazo estándar parametrizado para el subproyecto.
5. **Formalización del Alta:** El operador ingresa la denominación del plan, el código de obra de planta externa vinculado (si aplica) y confirma la transacción, generando el nuevo identificador de Itemplan PIN.

### 3.2 Modalidad Zonal Libre (Bypass de Restricción Territorial de Contratas)
1. **Activación de Modalidad Libre:** El operador ingresa a la consola con el parámetro `zonal=true` habilitado.
2. **Despliegue de Contratas No Zonales:** Tras seleccionar la central técnica, el selector de empresa colaboradora se desbloquea para listar la totalidad de contratistas homologados a nivel nacional.
3. **Adjunto de Sustento Mayorista:** Para requerimientos de planta interna mayorista, el formulario habilita la carga de documentación probatoria técnica (archivo digital comprimido o PDF).
4. **Trazabilidad Especial de Cobertura:** Al confirmar el registro, el sistema inscribe la asignación en la bitácora de excepciones de zona, garantizando auditoría del bypass territorial.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Operador accede a Registro Individual PIN"]) --> ValidarSesion{"¿Usuario autenticado con Permiso DB 92?"}
    
    ValidarSesion -- "No" --> BloqueoLogin["🔴 Redireccionar a Inicio de Sesión"]
    ValidarSesion -- "Sí" --> ValidarMantenimiento{"¿Sistema en Mantenimiento Operativo?"}
    
    ValidarMantenimiento -- "Sí" --> BloqueoMantenimiento["🔴 Redireccionar a Pantalla de Mantenimiento"]
    ValidarMantenimiento -- "No" --> EvaluarVariante{"¿Ruta incluye parámetro zonal=true?"}
    
    EvaluarVariante -- "Sí (Modo Zonal Libre)" --> CargarModoLibre["Cargar Consola PI Modo Libre con Contratas Nacionales (#formAddPlanobra)"]
    EvaluarVariante -- "No (Modo Estándar)" --> CargarModoEstandar["Cargar Consola PI Modo Estándar con Contrata de Central (#formAddPlanobra)"]
    
    CargarModoLibre --> SeleccionarProyecto["Seleccionar Proyecto PIN (#selectProy) y Subproyecto PIN (#selectSubproy)"]
    CargarModoEstandar --> SeleccionarProyecto
    
    SeleccionarProyecto --> ValidarCuota{"¿Subproyecto cuenta con cupo disponible de expedientes?"}
    
    ValidarCuota -- "No" --> AlertaCuota["🔴 Presentar Mensaje MSG-FIJ-9201: Superó el límite de creación de itemplan para el SUB"]
    ValidarCuota -- "Sí" --> SeleccionarCentral["Seleccionar Central / Nodo PIN (#selectCentral) y Fecha Prevista (#fechaPrevEjec)"]
    
    SeleccionarCentral --> ValidarFecha{"¿Fecha Prevista de Ejecución ingresada?"}
    ValidarFecha -- "No" --> AlertaFecha["🔴 Presentar Mensaje MSG-FIJ-9202: Debe ingresar la fecha prevista de ejecución"]
    ValidarFecha -- "Sí" --> AdjuntarMayorista{"¿El subproyecto requiere adjunto de cotización mayorista?"}
    
    AdjuntarMayorista -- "Sí" --> SubirSustento["Adjuntar Expediente de Sustento Mayorista (#file)"]
    AdjuntarMayorista -- "No" --> ConfirmarAlta["Hacer clic en Botón Registrar Obra PI (#btnSave)"]
    SubirSustento --> ConfirmarAlta
    
    ConfirmarAlta --> GenerarItemplan["Generar Clave Única de Itemplan PIN e Inscribir Expediente de Obra"]
    GenerarItemplan --> EvaluarSirope{"¿Subproyecto requiere Notificación a Sistema de Red Externa?"}
    
    EvaluarSirope -- "Sí" --> TramadoSirope["Transmitir Notificación de Proyecto a Plataforma Externa de Red"]
    EvaluarSirope -- "No" --> RegistrarLogZona["Registrar Trazabilidad Zonal en Bitácora Operativa"]
    TramadoSirope --> RegistrarLogZona
    
    RegistrarLogZona --> FinExitoso(["🔴 Fin: Itemplan PIN Generado e Inscrito Satisfactoriamente (MSG-FIJ-9200)"])
    
    AlertaCuota --> FormularioReintento["Retornar a Formulario para Ajuste de Datos"]
    AlertaFecha --> FormularioReintento
    FormularioReintento --> SeleccionarProyecto
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Planta Interna
    participant Consola as Consola Web (v_registro_individual_pi)
    participant Orquestador as Servicio de Orquestación Planta Interna
    participant Catalogo as Motor de Catálogos y Reglas
    participant Repositorio as Almacén de Obras y Trazabilidad

    Gestor ->> Consola: 1. Accede a Registro Individual PIN (/regindPI)
    Consola ->> Orquestador: 2. Solicitar inicialización de consola operativa
    Orquestador ->> Catalogo: 3. Consultar proyectos activos de Planta Interna y centrales
    Catalogo -->> Orquestador: 4. Retornar catálogos vigentes de Planta Interna
    Orquestador -->> Consola: 5. Renderizar vista de registro individual
    
    Gestor ->> Consola: 6. Selecciona Proyecto (#selectProy) y Central (#selectCentral)
    Consola ->> Orquestador: 7. Solicitar asignación de empresa colaboradora (modalidad zonal)
    alt Modo Zonal Libre (zonal = true)
        Orquestador ->> Catalogo: 8. Consultar relación de contratistas de alcance nacional
    else Modo Estándar Zonal (zonal = false)
        Orquestador ->> Catalogo: 9. Consultar contrata titular adjudicada a la central
    end
    Catalogo -->> Orquestador: 10. Listado de empresas colaboradoras habilitadas
    Orquestador -->> Consola: 11. Cargar opciones en selector de contratas (#selectEmpresaColab)
    
    Gestor ->> Consola: 12. Completa Fecha Prevista, Nombre de Obra y presiona Registrar (#btnSave)
    Consola ->> Orquestador: 13. Solicitar registro formal de obra PIN
    Orquestador ->> Catalogo: 14. Validar saldo de cupos del subproyecto para la fase actual
    Orquestador ->> Repositorio: 15. Inscribir expediente formal y generar código único de Itemplan PIN
    Repositorio -->> Orquestador: 16. Código de Itemplan PIN generado exitosamente
    opt Subproyecto con Integración Externa
        Orquestador ->> Repositorio: 17. Despachar trama de sincronización de proyecto hacia red externa
    end
    Orquestador ->> Repositorio: 18. Registrar auditoría de asignación territorial en bitácora
    Orquestador -->> Consola: 19. Confirmar éxito de registro con número de Itemplan (MSG-FIJ-9200)
    Consola -->> Gestor: 20. Desplegar notificación de alta exitosa con código de obra PIN
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `#selectProy` | Desplegable Select2 | `PROYECTO PLANTA INTERNA` | Selecciona la línea de inversión de Planta Interna con tipología técnica autorizada. |
| `#selectSubproy` | Desplegable Select2 | `SUBPROYECTO PIN` | Clasifica la variante técnica de acondicionamiento de cabecera o equipamiento activo. |
| `#selectCentral` | Desplegable Select2 | `CENTRAL / NODO PIN` | Selecciona la central técnica de distribución de Planta Interna. |
| `#selectZonal` | Desplegable (Solo Lectura) | `ZONAL TERRITORIAL` | Muestra la Zonal asociada automáticamente a la central seleccionada. |
| `#selectEmpresaColab` | Desplegable Select2 | `EMPRESA COLABORADORA (EECC)` | Permite seleccionar la contrata adjudicada (zonal o no zonal si la modalidad libre está activa). |
| `#inputFechaInicio` | Selector de Fecha | `FECHA INICIO DE OBRA` | Captura la fecha de apertura y alta del proyecto PIN. |
| `#fechaPrevEjec` | Selector de Fecha | `FECHA PREVISTA DE EJECUCIÓN` | Calcula automáticamente la fecha meta de término del subproyecto según plazo normativo. |
| `#inputNombrePlan` | Campo de Texto | `NOMBRE DE LA OBRA PIN` | Registra la denominación descriptiva del proyecto de Planta Interna. |
| `#inputItemPlanPE` | Campo de Texto | `ITEMPLAN PE ASOCIADO` | Código de Itemplan de Planta Externa vinculado para proyectos integrados. |
| `#file` | Adjunto de Archivo | `COTIZACIÓN MAYORISTA (PDF/ZIP)` | Adjunto opcional para soporte de cotizaciones mayoristas en Planta Interna. |
| `#btnSave` | Botón de Acción | `REGISTRAR OBRA PIN` | Ejecuta la validación de cupos y formaliza la inscripción del Itemplan PIN. |

### 5.2 Campos y Datos de Negocio (Grilla de Expedientes Registrados)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| 1 | `Itemplan` | Texto Alfanumérico | Identificador único de 10 o 13 caracteres asignado a la obra PIN. |
| 2 | `Nombre Plan` | Texto | Descripción asignada por el usuario para identificar la obra PIN. |
| 3 | `Subproyecto` | Texto | Nombre del subproyecto de Planta Interna derivado del catálogo. |
| 4 | `Central` | Texto | Denominación del nodo o central telefónica de Planta Interna. |
| 5 | `Zonal` | Texto | Ámbito territorial o Zonal adjudicada al nodo central. |
| 6 | `EECC` | Texto | Empresa Colaboradora contrata adjudicada para ejecutar la obra PIN. |
| 7 | `Fecha Inicio` | Fecha (AAAA-MM-DD) | Fecha de alta y apertura de la obra PIN en el sistema. |
| 8 | `Fecha PrevEjecución` | Fecha (AAAA-MM-DD) | Fecha meta estimada de término y entrega del expediente de obra PIN. |
| 9 | `Estado` | Texto | Estado operacional inicial del expediente (Pre-Registro / Generado). |

### 5.3 Contenedores y Alertas Operativas

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| Modal `#modalRegistrarPlanobra` | Ventana Modal | `REGISTRO INDIVIDUAL PLANTA INTERNA` | Formulario contenedor modal para el alta de proyectos PIN. |
| `#formAddPlanobra` | Formulario Principal | `FORMULARIO ALTA OBRA PIN` | Campos contenedores de parámetros del expediente de Planta Interna. |
| Contenedor `#textmensaje` | Div de Alerta | `NOTIFICACIÓN REGISTRO EXITOSO` | Despliega el mensaje de confirmación con el Itemplan PIN generado. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Confirmación exitosa de registro de obra PIN. | `MSG-FIJ-9200` | `EXIT_SUCCESS (error: 0)` | PLANTA INTERNA / EECC | Inscripción exitosa y emisión de clave de Itemplan PIN. | `"Se registro el plan de obra con número : [ItemplanData]."` |
| El subproyecto alcanzó la cuota máxima de Itemplans (`canCreate == 0`). | `MSG-FIJ-9201` | `Exception (verificaCantCreateIP)` | GESTIÓN PRESUPUESTAL | Bloqueo de registro por agotamiento de cuota autorizada. | `"Superó el límite de creación de itemplan para el SUB."` |
| Omisión de la Fecha Prevista de Ejecución. | `MSG-FIJ-9202` | `Exception (fechaPrevEjec null)` | PLANTA INTERNA | Bloqueo de registro por falta de parámetro temporal. | `"Debe ingresar la fecha prevista de ejecución."` |
| Omisión de selección de Subproyecto PIN. | `MSG-FIJ-9203` | `Exception (idSubproy null)` | PLANTA INTERNA | Bloqueo de registro por falta de subproyecto técnico. | `"Seleccionar subproyecto"` |
| Error durante la carga del archivo de cotización mayorista. | `MSG-FIJ-9204` | `Exception (move_uploaded_file false)` | GESTIÓN MAYORISTA | Rechazo de alta y cancelación de transacción. | `"Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador."` |
| Intento de registro durante ventana de mantenimiento. | `MSG-GLO-001` | `isBloqueadoRegistroIp == true` | OPERACIONES TI | Redireccionamiento automático y bloqueo de formulario. | `"El registro de Itemplan se encuentra temporalmente suspendido por mantenimiento programado."` |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Control de Acceso y Autenticación de Usuario):** Exige sesión de usuario activa y verificada para operar en la plataforma.
* **RN-GLO-002 (Permisos RBAC por Permiso DB):** El operador debe contar con el Permiso DB `92` (`ID_PERMISO_HIJO_REGINDPI_OBRA`) para acceder a la consola de alta de Planta Interna.
* **RN-FIJ-001 (Clasificación Estricta de Planta Interna):** Los subproyectos y proyectos gestionados en la consola pertenecen exclusivamente a la tipología de Planta Interna (`Tipo de Planta: 2`).
* **RN-FIJ-002 (Conmutación de Modo Zonal Libre):** El parámetro `zonal=true` habilita el bypass del límite de asignación de contratas territoriales, permitiendo adjudicar obras a empresas colaboradoras de cobertura nacional e inscribiendo la bitácora respectiva.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Inicialización de Consola y Conmutación de Modo Zonal PIN [HU-FIJ-290]
* **Propósito Operativo:** Cargar la interfaz de registro individual de Planta Interna detectando el parámetro de modalidad libre para gobernar la asignación de contratas territoriales o nacionales y verificar el estado de disponibilidad del servicio.
* **Criterios de Entrada (Filtros / Datos):** Sesión autenticada con Permiso DB `92` y parámetro opcional `zonal=true`.
* **Lógica de Decisión y Reglas de Negocio:**
  - Evaluar la bandera de bloqueo por mantenimiento operativo (`MSG-GLO-001`).
  - Recuperar la cartera de proyectos de Planta Interna autorizados (`RN-FIJ-001`).
  - Determinar si aplica la modalidad zonal estándar o la modalidad libre para gobernar el selector de empresas colaboradoras (`RN-FIJ-002`).
* **Resultado y Efecto de Negocio:** Consola operativa cargada con catálogos iniciales activos y delimitación de modalidad de contratación.
* 📌 *Traza Legacy de Verificación:* Endpoint `/regindPI` en `C_planobra_pi.php` y vista `v_registro_individual_pi.php`.
* **Story Points (SP):** 3
* **Definición de Preparado (DoR):** Catálogos de proyectos PIN y especificación de parámetros de ruta aprobados.
* **Definición de Terminado (DoD):** Pruebas unitarias de carga de catálogos y cobertura de conmutación de modo zonal al 100%.

#### Capacidad 2: Gestión de Contratas y Estimación de Cronograma de Obra [HU-FIJ-291]
* **Propósito Operativo:** Administrar la asignación reactiva de la empresa colaboradora según el nodo central seleccionado y calcular de forma automática la fecha meta de ejecución del subproyecto.
* **Criterios de Entrada (Filtros / Datos):** Identificador de Central seleccionada `#selectCentral`, fecha de inicio `#inputFechaInicio`, subproyecto `#selectSubproy` y bandera de modalidad zonal.
* **Lógica de Decisión y Reglas de Negocio:**
  - Si la modalidad zonal estándar está activa, poblar la contrata titular vinculada territorialmente a la central paquetizada.
  - Si la modalidad libre está activa, listar las contratas homologadas no zonales para libre adjudicación.
  - Calcular la fecha prevista de ejecución sumando el intervalo de días normativos del subproyecto a la fecha de inicio.
* **Resultado y Efecto de Negocio:** Selector de empresa colaboradora poblado y calendario de ejecución calculado para revisión del operador.
* 📌 *Traza Legacy de Verificación:* Endpoints `/getEECCPI`, `/getZonalPI` y `/getFechaSubproPI` en `C_planobra_pi.php`.
* **Story Points (SP):** 5
* **Definición de Preparado (DoR):** Matriz de relación central-contrata y plazos estándar de subproyectos catalogados.
* **Definición de Terminado (DoD):** Cálculo de fechas y poblamiento dinámico de contratas validado en pruebas automatizadas.

#### Capacidad 3: Validación de Cupos, Tramación y Formalización de Obra PIN [HU-FIJ-292]
* **Propósito Operativo:** Validar la disponibilidad de cupos presupuestales del subproyecto, procesar la carga de sustentos mayoristas, registrar la obra emitiendo la clave única de Itemplan PIN y gestionar las sincronizaciones externas y bitácoras zonales.
* **Criterios de Entrada (Filtros / Datos):** Parámetros de formulario completo (`selectProy`, `selectSubproy`, `selectCentral`, `selectZonal`, `selectEmpresaColab`, `inputNombrePlan`, `fechaPrevEjec`, archivo digital opcional `#file`).
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar que el subproyecto no exceda el límite máximo de obras para la fase actual (`MSG-FIJ-9201`).
  - Verificar obligatoriedad de la fecha prevista de ejecución (`MSG-FIJ-9202`) y selección de subproyecto (`MSG-FIJ-9203`).
  - Generar la clave única de Itemplan PIN e inscribir el expediente en estado Pre-Registro / Generado (`idEstadoPlan: 1`).
  - Almacenar el archivo digital de cotización mayorista si fue remitido (`MSG-FIJ-9204`).
  - Notificar al sistema de red externa para subproyectos con integración técnica y registrar la auditoría en la bitácora de zona.
* **Resultado y Efecto de Negocio:** Expediente formal de obra de Planta Interna creado, código de Itemplan PIN notificado al operador (`MSG-FIJ-9200`) y trazabilidad de asignación consolidada.
* 📌 *Traza Legacy de Verificación:* Endpoint `/addPlanobraPI` (`createPlanobraPI`) en `C_planobra_pi.php`.
* **Story Points (SP):** 8
* **Definición de Preparado (DoR):** Reglas de cómputo de cupos por subproyecto y especificación de tramas de sincronización definidas.
* **Definición de Terminado (DoD):** Creación transaccional con reversión automática ante fallos y emisión de código único probada exitosamente.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
El código de Itemplan de Planta Interna generado constituye la entidad primaria para:
1. **Bandeja de Cotización y Pre-Diseño PIN (`/bandejaCotizacion`):** Recepción del expediente para asignación de partidas de central y presupuestación.
2. **Bandeja de Aprobación Interna PIN (`/aprobInterna`):** Emisión del dictamen formal de aprobación económica y técnica.
3. **Módulo de Detalle de Obra PIN (`/detallePI`):** Consulta integral, gestión de OTRs y monitoreo de avance de obra.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario Exitoso (Happy Path - Alta PIN en Modo Zonal Libre):**
  * **Dado que** un Gestor de Planta Interna con Permiso DB `92` accede a la ruta de registro en modalidad zonal libre,
  * **Cuando** selecciona un proyecto de Planta Interna, un subproyecto con cupo disponible, la central técnica, escoge una contrata no zonal habilitada, ingresa la fecha prevista de ejecución y confirma el registro de la obra,
  * **Entonces** el sistema valida satisfactoriamente las reglas de cupo, genera la clave unívoca de Itemplan PIN, inscribe el expediente en estado Pre-Registro, registra la bitácora de excepción zonal y presenta el mensaje confirmatorio `MSG-FIJ-9200`.

* **Escenario de Excepción (Agotamiento de Cupo Autorizado de Subproyecto):**
  * **Dado que** el operador intenta formalizar una obra PIN para un subproyecto cuyo límite máximo de creación anual ha sido alcanzado,
  * **Cuando** solicita la confirmación de registro de la obra,
  * **Entonces** el sistema cancela la transacción, previene la generación de clave de Itemplan y despliega la notificación de control `MSG-FIJ-9201`: `"Superó el límite de creación de itemplan para el SUB."`.

* **Escenario de Excepción (Omisión de Fecha Prevista de Ejecución):**
  * **Dado que** el operador completa los datos de ubicación y contrata pero no ingresa la fecha prevista de ejecución,
  * **When** presiona el botón de confirmación de registro,
  * **Then** el sistema interrumpe el procesamiento y presenta la alerta descriptiva `MSG-FIJ-9202`: `"Debe ingresar la fecha prevista de ejecución."`.
