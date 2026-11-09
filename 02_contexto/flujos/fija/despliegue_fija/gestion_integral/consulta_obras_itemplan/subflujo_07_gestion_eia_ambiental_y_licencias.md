---
flow_id: "FL-FIJ-RT-REG-LICENCIA-EIA"
name: "Sub-Flujo de Gestión de Licencias Municipales, Permisos Ambientales EIA e Información de Tránsito"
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
  route: "/regLicenciaEIA"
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
  - "RN-FIJ-005"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
---

# Sub-Flujo de Gestión de Estudios de Impacto Ambiental (EIA) y Licencias (`/registrarEntidadInstrumentoAmbiental`)

> **Identificador del Flujo:** `FL-FIJ-RT-REGISTRAR-ENTIDAD-INSTRUMENTO-AMBIENTAL`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_pqt_plan_obra/C_consulta.php`  
> **Permiso ID:** `201` (`Gestion de Obra`, Padre `237` - `Gestion Integral`, Módulo: `2`) | **Ruta:** `/registrarEntidadInstrumentoAmbiental`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-022`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-010`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Especificar con precisión técnica y funcional el registro, seguimiento y fiscalización de Instrumentos de Gestión Ambiental (IGA, DIA, EIA-sd) y comprobantes de pago de licencias municipales o derechos ante entidades reguladoras (MINCUL, MTC, Gobiernos Locales) asociados a una obra de Red Fija desde la consola de Consulta de Obras (`/pqt_consulta`), asegurando el cumplimiento legal previo o concomitante al despliegue físico.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Especialista Ambiental / Gestor Licencias | Jefe de Despliegue | Administrador Municipal / Entidad | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Apertura de Consola Ambiental (`openModalEntidadAmbiental`)** | **R** | A | I | **S** (Consulta entidades y compromisos vigentes) |
| **2. Registro de Instrumento IGA y Compromisos** | **R** | **A** | I | **S** (Valida `count(compromisos) >= 1` y persiste) |
| **3. Carga de Comprobante de Pago y Tasa** | **R** | A | I | **S** (Valida PDF, almacena archivo e inserta en BD) |
| **4. Fiscalización y Cierre de Compromisos** | **R** | **A** | C | **S** (Actualiza estado a CUMPLIDO) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Sesión Activa:** Usuario con credenciales vigentes y Permiso DB `201` (`Gestion de Obra`).
2. **Itemplan Válido:** Código inmutable de 13 dígitos registrado en `planobra`.
3. **Compromisos Mandatorios:** Cada registro de instrumento debe contener al menos un compromiso ambiental con fecha límite.
4. **Comprobante Digitalizado:** La carga de pagos exige archivo digital en formato PDF con número de comprobante y monto válido.

### 2.2 Inventario de Base de Datos
| Tipo Operación | Tabla MySQL | Descripción Funcional |
|:---:|---|---|
| **SELECT** | `entidad_instrumento_ambiental`, `entidad`, `tipo_instrumento_ambiental` | Consulta de instrumentos ambientales asignados por Itemplan. |
| **SELECT** | `compromiso_entidad_ambiental` | Listado de compromisos asumidos y estados de cumplimiento. |
| **SELECT** | `comprobante_entidad_ambiental` | Relación de comprobantes de pago y tasas de licencias adjuntas. |
| **INSERT** | `entidad_instrumento_ambiental` | Persistencia del instrumento ambiental asignado a la obra. |
| **INSERT** | `compromiso_entidad_ambiental` | Registro atómico de cada compromiso ambiental. |
| **INSERT** | `comprobante_entidad_ambiental` | Registro del comprobante de pago digitalizado y ruta del archivo PDF. |
| **DELETE** | `comprobante_entidad_ambiental` | Eliminación lógica/física de comprobantes observados o anulados. |

### 2.3 Catálogo Maestro de Estaciones Técnicas
| Código Estación | Nombre Oficial | Tipología de Despliegue | Criterio de Control Operativo |
|---|---|---|---|
| `1` | FO (Fibra Óptica) | Red Externa / Transporte | Tendido troncal, distribución y empalmes |
| `2` | COAXIAL | Red de Distribución HFC | Amplificadores, taps y cableado coaxial |
| `3` | OC (Obras Civiles) | Infraestructura Subterránea/Aérea | Canalizaciones, cámaras, postes y zanjas |
| `4` | UM (Última Milla) | Acceso de Abonado | Acometidas domiciliarias y rosetas ópticas |
| `5` | ENLACE | Core / Transmisión | Conectividad entre nodos y centrales |
| `6` | ALIMENTACION | Infraestructura Eléctrica | Tableros, rectificadores y grupos electrógenos |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad 1: Registro de Instrumento de Gestión Ambiental y Compromisos
1. El usuario pulsa el icono de gestión ambiental en la grilla (`[onclick*="openModalEntidadAmbiental"]`).
2. El sistema recupera y despliega el historial ambiental de la obra en la consola modal.
3. El usuario pulsa "Agregar Instrumento", selecciona Entidad (ej. MINCUL, MTC), Tipo de Instrumento (DIA, EIA-sd) y redacta los compromisos normativos.
4. Al confirmar el guardado, el sistema valida que exista al menos un compromiso seleccionado, registra la entidad ambiental y sus compromisos en base de datos, y actualiza la tabla.

### 3.2 Modalidad 2: Carga y Validación de Comprobantes de Pago de Licencias
1. Desde el sub-modal `#modalComprobante`, el gestor selecciona la entidad y estación asociada.
2. Ingresa el número de comprobante, el monto monetario pagado y adjunta el archivo PDF correspondiente.
3. Al confirmar el guardado, el sistema valida que el comprobante no esté vacío, lo guarda en `uploads/entidad_ambiental/` e inserta el registro en `comprobante_entidad_ambiental`.

---

## 4. Diagramas del Proceso

### 4.1 Diagrama de Flujo E2E (Mermaid Nativo)

```mermaid
flowchart TD
    nodo_inicio["🟢 Inicio: Gestor pulsa icono Gestión EIA"] --> nodo_open_modal["Consultar entidades e instrumentos ambientales registrados"]
    nodo_open_modal --> nodo_render_tabs["Renderizar modal con pestañas: Instrumentos y Comprobantes"]
    
    nodo_render_tabs --> nodo_choice{"¿Qué trámite registra el usuario?"}
    
    nodo_choice -- "Nueva Entidad e Instrumento" --> nodo_form_entidad["Seleccionar entidad, instrumento, fecha y compromisos"]
    nodo_form_entidad --> nodo_trans_entidad["Transmitir registro de instrumento ambiental"]
    nodo_trans_entidad --> nodo_eval_compromisos{"¿Al menos 1 compromiso seleccionado?"}
    nodo_eval_compromisos -- "No" --> nodo_err_compr["🔴 Debe seleccionar al menos un compromiso"]
    nodo_eval_compromisos -- "Sí" --> nodo_guarda_entidad["Registrar entidad ambiental y sus compromisos en base de datos"]
    
    nodo_choice -- "Comprobante de Pago" --> nodo_form_compro["Seleccionar entidad, monto, fecha y adjuntar comprobante"]
    nodo_form_compro --> nodo_trans_compro["Transmitir registro de comprobante ambiental"]
    nodo_trans_compro --> nodo_eval_file{"¿Archivo PDF o imagen válido?"}
    nodo_eval_file -- "No" --> nodo_err_file["🔴 Error en archivo adjunto"]
    nodo_eval_file -- "Sí" --> nodo_upload_file["Almacenar documento probatorio en el repositorio"]
    nodo_upload_file --> nodo_guarda_compro["Registrar comprobante ambiental en base de datos"]
    
    nodo_guarda_entidad & nodo_guarda_compro --> nodo_notify_ok["Confirmar operación exitosa y refrescar tabla ambiental"]
    nodo_notify_ok --> nodo_end_ok["🔴 Fin de Gestión EIA"]
    nodo_err_compr --> nodo_end_err["🔴 Fin con Error"]
    nodo_err_file --> nodo_end_err
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor de Obra / Supervisor [92]
    participant UI as Consola Web de Consulta
    participant BE as Orquestador Backend de Gestión de Obra
    participant MAmb as Gestor Ambiental
    participant DB as Base de Datos

    U->>UI: 1. Clic en icono Gestión EIA en grilla de obras
    UI->>BE: 2. Solicitar instrumentos ambientales de la obra
    BE->>MAmb: 3. Consultar entidades y compromisos vinculados
    MAmb->>DB: 4. Consultar registros ambientales del Itemplan
    DB-->>MAmb: 5. Retorna listado de instrumentos y comprobantes
    MAmb-->>BE: 6. Dataset ambiental de la obra
    BE-->>UI: 7. Despliega modal de Gestión Ambiental con tablas activas

    alt Registro de Entidad e Instrumento
        U->>UI: 8. Completa entidad, instrumento y compromisos
        UI->>BE: 9. Transmitir formulario de instrumento ambiental
        BE->>MAmb: 10. Validar compromisos y registrar instrumento
        MAmb->>DB: 11. Insertar entidad ambiental y compromisos asociados
        DB-->>MAmb: 12. Confirmación de inserción
        BE-->>UI: 13. Notifica registro exitoso y actualiza tabla
    else Registro de Comprobante de Pago
        U->>UI: 14. Adjunta comprobante de pago con entidad y monto
        UI->>BE: 15. Transmitir archivo y datos de pago
        BE->>BE: 16. Almacenar comprobante en repositorio digital
        BE->>MAmb: 17. Registrar comprobante ambiental
        MAmb->>DB: 18. Insertar registro de comprobante en base de datos
        DB-->>MAmb: 19. Inserción confirmada
        BE-->>UI: 20. Confirma registro de comprobante
    end
    UI-->>U: 21. Cierra formulario modal y refresca indicadores
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes de Interfaz y Selectores
| Selector / Elemento UI | Tipo de Componente | Etiqueta en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `[onclick*="openModalEntidadAmbiental"]` | Icono Acción Grilla | `<i class="zmdi zmdi-assignment" title="Gestión EIA"></i>` | Disparador por fila que envía `data-itemplan`. |
| `#modalEntidadAmbiental` | Ventana Modal | Gestión Ambiental y Licencias | Contenedor principal con listado de entidades e instrumentos asignados. |
| `#modalAgregarCompromiso` | Sub-Modal | Registrar Compromiso IGA | Permite redactar compromisos normativos y fechas límite. |
| `#modalComprobante` | Sub-Modal | Cargar Comprobante de Pago | Formulario para ingresar monto, N° de recibo y adjuntar PDF. |
| `#btnGuardarEntidadAmbiental` | Botón Acción | Guardar Instrumento | Dispara la llamada a `/registrarEntidadInstrumentoAmbiental`. |

### 5.2 Controladores, Vistas y Modelos Backend
- **Controlador Legacy:** `cf_pqt_plan_obra/C_consulta.php`
- **Vista Legacy:** `vf_pqt_plan_obra/v_consulta.php`
- **Modelo SQL Legacy:** `mf_pqt_plan_obra/m_pqt_consulta.php`

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Falta de Compromisos** | `MSG-FIJ-007A` | `count(compromisos) == 0` | Regulación Ambiental | Bloqueo de registro | Debe ingresar por lo menos un compromiso. |
| **Comprobante sin Archivo** | `MSG-FIJ-007B` | `Sin archivo adjunto` | Gestión Documental | Bloqueo de carga | Debe adjuntar el comprobante en formato PDF. |
| **Sesión Expirada** | `MSG-GLO-002` | `Sin sesión activa` | Seguridad / Core RBAC | Bloqueo transaccional | Su sesión ha caducado, actualizar la página |
| **Itemplan No Válido** | `MSG-FIJ-007C` | `itemplan == null` | Validación de Parámetros | Bloqueo en servidor | Error interno, verificar itemplan |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Secuencia Obligatoria de Estados del Itemplan):** El registro de instrumentos ambientales condiciona la transición a ejecución en obra en subproyectos que legalmente lo requieran.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** La gestión ambiental exige usuario autenticado y perfil con Permiso DB `201`.
* **`RN-FIJ-001` (Identificación Única de Obra e Inmutabilidad):** Todo instrumento y comprobante se referencia unívocamente al Itemplan.
* **`RN-FIJ-010` (Obligatoriedad de Compromisos en Instrumentos Ambientales):** Ningún instrumento de gestión ambiental puede registrarse sin al menos un compromiso formalizado con fecha límite de cumplimiento.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente subflujo se consolida en 1 historia atómica de alcance integral:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Gestión de Instrumentos Ambientales y Licencias [HU-FIJ-022]
* **Propósito Operativo:** Administrar de manera centralizada la asignación de Instrumentos de Gestión Ambiental (IGA/DIA/EIA), el registro atómico de compromisos regulatorios y el archivo digitalizado de comprobantes de pago de licencias municipales por obra.
* **Criterios de Entrada:** Usuario con perfil Especialista Ambiental y Permiso DB `201`. Clic en el icono de gestión ambiental en la grilla de obras.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Validación de Compromisos Mandatorios:** Verifica que la lista de compromisos contenga al menos 1 elemento antes de permitir el registro del instrumento.
  - **Eje 2: Carga y Almacenamiento Seguro de Comprobantes:** Valida que el archivo subido sea un PDF legible, genera el path físico seguro y vincula el importe económico a la estación/entidad correspondiente.
  - **Eje 3: Persistencia y Trazabilidad Transaccional:** Inserta en `entidad_instrumento_ambiental`, `compromiso_entidad_ambiental` y `comprobante_entidad_ambiental` con auditoría de usuario y timestamp.
* **Resultado y Efecto de Negocio:** Blindaje legal frente a fiscalizaciones del MINCUL, OEFA o municipios, mitigación de paralizaciones por licencias no tramitadas y control transparente de gastos por derechos y tasas.
* 📌 **Traza Legacy de Verificación:** Métodos `openModalEntidadAmbiental()`, `registrarEntidadInstrumentoAmbiental()` y `registrarComproEntidadAmbiental()` en `controllers/cf_pqt_plan_obra/C_consulta.php`, modelo `models/mf_pqt_plan_obra/m_pqt_instrumento_ambiental.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Módulo de Paralizaciones de Obra:** Las paralizaciones por causa "Falta de Permiso Municipal" se resuelven validando los comprobantes registrados en este subflujo.
2. **Auditoría Legal y Cumplimiento Regulatorio:** Inspección y descarga de expedientes IGA ante auditorías de entidades estatales.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Registro Exitoso de Instrumento Ambiental con Compromiso
* **Dado que** un Especialista Ambiental abre la ventana de gestión ambiental de una obra,
* **Cuando** selecciona la entidad "MINCUL", tipo "DIA", redacta un compromiso con fecha de cumplimiento y pulsa "Guardar Instrumento",
* **Entonces** el sistema persiste los datos en la base de datos, confirma `"Se registró exitosamente"` y muestra el nuevo registro en la grilla del modal.

#### Escenario 2: Rechazo por Falta de Compromisos
* **Dado que** el operador intenta registrar un instrumento ambiental sin agregar ningún compromiso en la tabla,
* **Cuando** pulsa el botón "Guardar Instrumento",
* **Entonces** el sistema interrumpe la petición y emite el mensaje: `"Debe ingresar por lo menos un compromiso."`.
