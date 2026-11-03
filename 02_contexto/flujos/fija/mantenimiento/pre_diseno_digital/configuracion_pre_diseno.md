---
flow_id: "FL-FIJ-RT-GETPREDISENODIGITALMANTENIMIENTO"
name: "Consola de Mantenimiento de Matriz de Pre-diseño Digital y Cotización SISEGO"
domain: "fija"
subdomain: "mantenimiento"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-059"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "getPreDisenoDigitalMantenimiento"
  permission_db_id: 376
  controller: "controllers/cf_pre_diseno_digital/C_pre_diseno_mantenimiento.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
---

# Flujo Oficial de Configuración Pre-diseño Digital (`getPreDisenoDigitalMantenimiento`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETPREDISENODIGITALMANTENIMIENTO`  
> **Flujo Padre:** `FL-FIJ-PADRE-375` (`Pre-Diseño Digital`)  
> **Dominio:** Red Fija (`fija`)  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean (Módulo Red Fija)  
> **Cobertura de Rutas:** `getPreDisenoDigitalMantenimiento` (`cf_pre_diseno_digital/c_pre_diseno_mantenimiento.php`)  
> **Permiso ID:** `376` (Configuración Pre-diseño)  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-059`  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001, RN-FIJ-002`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Proporcionar la consola de administración y mantenimiento de datos maestros para la **Matriz de Políticas de Pre-diseño Digital y Motor de Cotización Automática SISEGO (`getPreDisenoDigitalMantenimiento`)** en Red Fija. Este módulo define las reglas operativas, ponderaciones y cantidades de corte (*TIENE O USA POSTES EXISTENTES*, *CANALIZACIONES EXISTENTES*, *CRUZA CON VIAS METROPOLITANAS*, *DISTRITOS RESTRICTIVOS CABLE AÉREO*, *ÁREAS NATURALES PROTEGIDAS SERNANP*, *RESTOS ARQUEOLÓGICOS*) que utiliza el motor inteligente para calcular automáticamente presupuestos y viabilidad técnica de solicitudes de clientes B2B / SISEGO.

### 1.2 Alcance
Catalogación de políticas de licencias y obra civil por proyecto (*SISEGOS*), configuración de escenarios de factibilidad, asignación de umbrales y ponderaciones (`cantidad`), edición de reglas de cálculo automático y sincronización con el motor de cotización B2B.

### 1.3 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | Analista Pre-diseño / Administrador | Gestor de Obra / Supervisor | Jefatura de Obra Colaboradora | HubLean (Sistema Orquestador) |
|:---|:---:|:---:|:---:|:---:|
| **1. Configuración de Políticas de Pre-diseño Digital** | **A / R** | C | I | **S** |
| **2. Evaluación de Cotización Automática SISEGO** | C | **A** | I | **R** |
| **3. Actualización de Ponderaciones y Umbrales Técnicos** | **A / R** | C | I | **S** |
| **4. Registro de Nuevas Reglas de Factibilidad** | **A / R** | C | I | **S** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Acceso y Sesión
* **Autenticación Obligatoria:** El usuario debe poseer una sesión válida y el Permiso DB `376` (`Configuración Pre-diseño`, asociado al permiso padre `375 - Pre-Diseño Digital`).
* **Alcance de Perfil:** Rol Administrador o Analista de Pre-diseño con autorización para parametrizar umbrales del motor de cotización.

### 2.2 Catálogo Oficial de Políticas de Pre-diseño SISEGO

| N° | Denominación de la Política de Pre-diseño | Escenario de Cotización | Ponderación Típica | Impacto en Cotización Automática SISEGO |
|:---:|:---|:---|:---:|:---|
| 01 | **TIENE O USA POSTES EXISTENTES** | Infraestructura Aérea | 1 | Uso de infraestructura existente sin necesidad de nuevo poste |
| 02 | **TIENE O USA CANALIZACIONES Y CR EXISTENTES** | Infraestructura Subterránea | 2 | Uso de canalización existente sin rotura de vía |
| 03 | **NECESITA OBRA CIVIL: POSTES PROYECTADOS** | Obra Civil Aérea | 3 | Requiere instalación de nuevos postes y permisos municipales |
| 04 | **NECESITA OBRA CIVIL: CANALIZACIONES Y CÁMARAS PROYECTADAS** | Obra Civil Subterránea | 4 | Requiere zanjado, cámaras de inspección y canalizaciones |
| 05 | **CRUZA CON VIAS METROPOLITANAS** | Licencias Especiales | 7 | Aplica permisos de cruce vial de alta complejidad y mayor costo |
| 06 | **SE UBICA EN DISTRITOS RESTRICTIVOS (CABLE AÉREO NO PERMITIDO)** | Restricción Municipal | 9 | Obliga canalización subterránea por ordenanza distrital |
| 07 | **SE UBICA DENTRO DE AREAS NATURALES PROTEGIDAS SERNANP (ZA)** | Restricción Ambiental | 8 | Requiere evaluación de impacto ambiental SERNANP |
| 08 | **OBRA CIVIL SE UBICA A MENOS DE 5 METROS DE RESTOS ARQUEOLÓGICOS** | Restricción Arqueológica | 10 | Requiere monitoreo arqueológico mandatorio (CIRA) |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Consulta y Filtrado de Políticas Vigentes
1. **Acceso a la Consola:** El usuario accede a la consola de administración a través de la ruta `getPreDisenoDigitalMantenimiento` con Permiso DB `376`.
2. **Carga Inicial de la Matriz:** El sistema recupera y despliega en la grilla principal (`#data-table`) las políticas parametrizadas para proyectos de infraestructura fija (*SISEGOS*), mostrando descripción de regla, proyecto y ponderación.
3. **Filtrado por Proyecto:** El operador puede seleccionar un proyecto específico desde la lista desplegable `#cmbProyectoFiltro` para restringir las políticas desplegadas.

### 3.2 Modificación de Ponderación / Umbral de Cotización (Modal de Edición)
1. **Selección de Fila:** El usuario pulsa la opción de edición en una de las políticas de la grilla principal.
2. **Apertura de Formulario Modal:** El sistema despliega el diálogo emergente `#modalEditPolitica` precargando la política seleccionada y su valor numérico de ponderación vigente (`#cantidadEdit`).
3. **Actualización de Valor:** El operador ingresa el nuevo valor numérico de ponderación (obligatorio y mayor a cero) y confirma la transacción.
4. **Validación y Guardado:** El sistema verifica que la cantidad sea un número válido, persiste la actualización en la matriz de licencias y actualiza la grilla sin recargar la página completa.

### 3.3 Registro y Configuración de Nuevas Políticas por Escenario (Modal de Alta)
1. **Apertura de Formulario de Registro:** El usuario selecciona la acción para agregar políticas desde el encabezado, abriendo el diálogo emergente `#modalRegistrarPolitica`.
2. **Carga del Padrón de Políticas:** El sistema genera la lista de políticas disponibles (`#data-tableReg`) con campos de entrada numérica por cada política identificada.
3. **Definición de Ponderaciones por Proyecto:** El operador selecciona el proyecto de destino (`#cmbProyecto`) y define los valores de ponderación requeridos para los escenarios correspondientes.
4. **Confirmación y Enlace:** Al pulsar registrar, el sistema asocia transaccionalmente cada política con sus escenarios vinculados en el proyecto seleccionado, refrescando la grilla operativa.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola Mantenimiento Pre-diseño Digital"]
        st_start(["🟢 Inicio: Acceso a Mantenimiento Pre-diseño Digital"]) --> act_filters["📋 Filtrar Políticas por Proyecto (SISEGOS)"]
        act_filters --> act_action["🖱️ Consultar Grilla de Políticas y Ponderaciones"]
    end

    subgraph sub_engine ["2. Procesamiento de Negocio y Control de Permisos"]
        act_action --> gw_rbac{"❓ ¿Usuario posee Permiso DB 376?"}
        gw_rbac -->|"Sí"| act_eval["⚡ Recuperar Matriz de Factibilidad Pre-diseño<br>Obtener Política, Proyecto SISEGOS, Escenario y Ponderación"]
        gw_rbac -->|"No"| st_denied["🔴 Bloqueo: Redirección Inmediata a Pantalla de Acceso"]
        
        act_eval --> gw_result{"❓ ¿Existen Políticas Configuradas?"}
        gw_result -->|"Sí"| act_render["📊 Desplegar Grilla de Políticas y Cantidades (#data-table)"]
        gw_result -->|"No"| act_empty["🔔 Notificar Sin Políticas Encontradas"]
        
        act_render --> act_manage{"❓ Seleccionar Acción Operativa"}
        act_manage -->|"Agregar Política"| act_modal_reg["📝 Formular Alta de Nueva Política (#modalRegistrarPolitica)"]
        act_manage -->|"Editar Ponderación"| act_modal_edit["✏️ Modificar Ponderación de Cotización (#modalEditPolitica)"]
    end

    subgraph sub_output ["3. Persistencia y Alimentación del Motor de Cotización"]
        act_modal_reg --> act_save["💾 Confirmar Guardado en Matriz de Licencias"]
        act_modal_edit --> act_save
        act_save --> act_motor["🔗 Sincronizar Reglas con Motor de Cotización Automática SISEGO"]
        act_motor --> act_refresh["🔄 Actualizar Grilla y Confirmar Operación Exitosa"]
        act_refresh --> st_end(["🔴 Fin: Mantenimiento de Pre-diseño Digital Finalizado"])
        act_empty --> st_end
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Analista as Analista de Pre-diseño / Administrador
    participant UI as Consola Web Mantenimiento Pre-diseño
    participant Backend as Controlador Backend de Pre-diseño
    participant Modelo as Servicio Matriz Licencias
    participant DB as Repositorio Base de Datos

    Analista->>UI: 1. Accede a Mantenimiento Pre-diseño Digital (getPreDisenoDigitalMantenimiento)
    UI->>Backend: 2. Petición para cargar consola principal
    Backend->>Backend: 3. Evalúa Permiso DB 376 y sesión de usuario
    
    Backend-->>UI: 4. Retorna consola cargada con la grilla de políticas SISEGO
    Analista->>UI: 5. Selecciona filtro de Proyecto (SISEGOS) o solicita edición de regla
    UI->>Backend: 6. Obtener datos de la regla y ponderación seleccionada
    Backend->>Modelo: 7. Consultar política por identificador y escenario
    Modelo->>DB: 8. Obtener registro de política, escenario y cantidad
    DB-->>Modelo: 9. Retorna entidad de matriz de licencia
    Modelo-->>Backend: 10. Retorna conjunto de datos
    Backend-->>UI: 11. Despliega modal de edición de ponderación (#modalEditPolitica)
    
    Analista->>UI: 12. Modifica el valor de Ponderación / Cantidad y confirma
    UI->>Backend: 13. Transmite actualización de parámetro de cotización
    Backend->>Modelo: 14. Actualizar umbral en la matriz de licencias
    Modelo->>DB: 15. Persistir transacción en base de datos
    DB-->>Modelo: 16. Confirmación de almacenamiento exitosa
    Modelo-->>Backend: 17. Retorna confirmación de guardado
    Backend-->>UI: 18. Actualiza grilla de políticas y confirma sincronización con motor SISEGO
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|:---|:---|:---|:---|
| `#cmbProyectoFiltro` | Dropdown Select | Catálogo de Proyectos (`proyecto`) | Filtra la grilla principal de políticas por proyecto de infraestructura (*SISEGOS*). |
| `#btnAgregarPolitica` | Botón de Acción | Disparador de Modal de Registro | Abre el modal `#modalRegistrarPolitica` para configurar nuevas políticas por escenario. |
| `#inputPolitica` | Campo de Texto | Entrada Libre de Descripción | Permite ingresar la denominación descriptiva de una política o restricción técnica. |
| `#cmbProyecto` | Dropdown Select | Catálogo de Proyectos (`proyecto`) | Selector de proyecto de destino al registrar un paquete de políticas. |
| `#cmbEscenario` | Dropdown Select | Catálogo de Escenarios (`prediseno_escenario`) | Define el escenario técnico aplicable para la política en evaluación. |
| `#cantidadEdit` | Campo Numérico | Entrada de Umbral de Ponderación | Obligatorio. Define la ponderación o umbral utilizado por el motor de cotización automática. |
| `#data-table` | Grilla Datatable | Matriz de Licencias (`pre_diseno_matriz_licencia`) | Visualiza Nro, Política, Proyecto, Cantidad y botón de acción para edición. |
| `#data-tableReg` | Grilla Datatable | Padrón de Políticas para Registro | Despliega filas de políticas disponibles con campo editable por fila para asignación masiva. |
| `#modalEditPolitica` | Ventana Modal | Diálogo Emergente de Edición | Contenedor interactivo para actualizar la cantidad o ponderación de una política existente. |
| `#modalRegistrarPolitica` | Ventana Modal | Diálogo Emergente de Registro | Contenedor interactivo para la asignación y parametrización de nuevas reglas por proyecto. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|:---|:---|:---|:---|:---|:---|
| Intento de acceso sin Permiso DB 376 | `MSG-FIJ-001` | `Sin Permiso DB 376 / Redirección` | Seguridad y Accesos | Redirección forzada a Login | Redirección automática a Login (`redirect('login')`) |
| Cantidad de ponderación no ingresada o vacía | `MSG-FIJ-002` | `Ingresar la cantidad` | Operaciones de Pre-diseño | Bloqueo de confirmación en modal | "Ingresar la cantidad" |
| Inconsistencia en transacción de registro masivo | `MSG-FIJ-003` | `Error al insertar matriz politica` | Soporte e Infraestructura | Cancelación atómica y notificación | "Error al registrar la configuración de políticas" |
| Sesión de usuario expirada o token ausente | `MSG-FIJ-004` | `Session Expired` | Seguridad y Accesos | Redirección a inicio de sesión seguro | "Se cerró la sesión, vuelva a cargar la página" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio |
|:---|:---|:---|
| **`RN-GLO-001`** | Control de Acceso y Perfiles RBAC | Verificación mandatoria de Permiso DB `376` (`Configuración Pre-diseño`) para acceder a la consola y operar los formularios de edición y registro. |
| **`RN-GLO-002`** | Inmutabilidad de Ponderaciones en Cotizaciones Activas | Toda modificación de ponderación o umbral aplica exclusivamente para nuevas cotizaciones SISEGO, preservando los presupuestos históricos ya emitidos. |
| **`RN-FIJ-001`** | Evaluación Mandatoria de Distritos Restrictivos | Si una solicitud de pre-diseño se ubica en distrito con ordenanza prohibitiva de cable aéreo, el motor aplica mandatoriamente la política de canalización subterránea. |
| **`RN-FIJ-002`** | Trazabilidad Arqueológica y Ambiental | Todo proyecto situado a menos de 5 metros de restos arqueológicos o en zona de amortiguamiento SERNANP debe activar partidas de supervisión y monitoreo especializado. |

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consola de Mantenimiento de Matriz de Pre-diseño Digital y Cotización SISEGO [HU-FIJ-059]
* **Propósito Operativo:** Administrar la parametrización, consulta, modificación de ponderaciones y registro de reglas de pre-diseño digital que alimentan el motor de cotización automática SISEGO en Red Fija.
* **Criterios de Entrada (Filtros / Datos):** Sesión autenticada con Permiso DB `376`. Selección opcional de filtro por proyecto (`#cmbProyectoFiltro`), identificación de política (`id_politica`) y valor numérico de ponderación (`cantidadEdit`).
* **Lógica de Decisión y Reglas de Negocio:**
  - Validación mandatoria de Permiso DB `376` (`RN-GLO-001`).
  - Validación de valor numérico no nulo en campo de cantidad (`MSG-FIJ-002`).
  - Preservación histórica de cotizaciones aprobadas previas a la modificación (`RN-GLO-002`).
  - Aplicación de restricciones de infraestructura aérea/subterránea según escenarios de factibilidad (`RN-FIJ-001`, `RN-FIJ-002`).
* **Resultado y Efecto de Negocio:** Matriz de licencias y pre-diseño actualizada en base de datos, sincronizada en tiempo real con las evaluaciones de factibilidad y presupuesto del motor SISEGO.
* 📌 *Traza Legacy de Verificación:* `controllers/cf_pre_diseno_digital/C_pre_diseno_mantenimiento.php` (`index`, `tablaMantenimiento`, `getTablaPoliticaPreDiseno`, `tablaMantenimientoRegistro`, `registrarPoliticaPrediseno`, `filtrarTablaMan`, `editarPolitica`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los umbrales y ponderaciones mantenidos en esta consola determinan de manera automatizada si las solicitudes B2B ingresadas vía SISEGO requieren permisos municipales de calzada, cruces metropolitanos, monitoreo arqueológico CIRA o estudios ambientales SERNANP, calculando el costo unitario de licencias y obra civil preliminar.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario 1 (Happy Path - Edición de Ponderación):**
  - *Dado que* el analista de pre-diseño cuenta con Permiso DB `376` y accede a la consola `getPreDisenoDigitalMantenimiento`.
  - *Cuando* selecciona una política en la grilla, ingresa una nueva ponderación numérica válida y pulsa guardar.
  - *Entonces* el sistema persiste la nueva cantidad en la matriz de licencias, actualiza la grilla y confirma la operación exitosa.
* **Escenario 2 (Validación de Campo Vacío):**
  - *Dado que* el usuario se encuentra en el modal de edición `#modalEditPolitica`.
  - *Cuando* borra la cantidad dejándola vacía o nula e intenta confirmar.
  - *Entonces* el sistema bloquea la persistencia y emite la alerta "Ingresar la cantidad" (`MSG-FIJ-002`) manteniendo el estado previo en base de datos.
* **Escenario 3 (Control de Seguridad RBAC):**
  - *Dado que* un usuario sin Permiso DB `376` intenta ingresar a la ruta `getPreDisenoDigitalMantenimiento`.
  - *Cuando* el sistema procesa la solicitud de acceso.
  - *Entonces* redirige automáticamente a la pantalla de acceso seguro (`MSG-FIJ-001`) sin exponer datos de la matriz.
