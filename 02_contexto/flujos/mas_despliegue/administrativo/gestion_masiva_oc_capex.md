---
flow_id: "FLUJO-MAS-ADM-SOL-MAS-CAPEX"
name: "Flujo Administrativo: Hub de Generación Masiva de Solicitudes de Orden de Compra CAPEX"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-053"
    - "HU-MAS-054"
    - "HU-MAS-055"
    - "HU-MAS-056"
    - "HU-MAS-057"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "upMasiCreOcMen"
  permission_db_id: 307
  controller: "controllers/cf_certificacion/C_creacion_solicitud_oc_menu.php"
  view: "views/vf_certificacion/v_creacion_solicitud_oc_menu.php"
  module_js: []
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-006"
  - "RN-MAS-007"
  - "RN-MAS-008"
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo Administrativo: Hub de Generación Masiva de Solicitudes de Orden de Compra CAPEX (`/upMasiCreOcMen`)

> **Identificador:** `FLUJO-MAS-ADM-SOL-MAS-CAPEX`  
> **Propósito Operativo:** Consola centralizadora y hub de navegación para la selección y despacho de las modalidades de generación masiva de solicitudes de Orden de Compra (OC) bajo la modalidad de inversión de capital (**CAPEX**) en Más Despliegue. Permite a los gestores de red móvil canalizar en lote la emisión de solicitudes de creación, adendas de edición y anulaciones de compra a partir de plantillas estructuradas hacia la entidad `solicitud_orden_compra`, alimentando la cola de atención financiera de GETEC.  
> **Ruta Legacy de Acceso:** `/upMasiCreOcMen` (Permiso DB: `307` - *Gestion Masiva de Orden Compra CAPEX*, Módulo Padre DB: `308` - *Orden De Compra* / Nodo Menú UI: `250`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Certificación  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Gobernar el punto de entrada unificado y la distribución operativa para la emisión masiva por lotes de solicitudes de Orden de Compra (OC) para proyectos de inversión (**CAPEX**) en Más Despliegue.

A diferencia del hub de atención masiva de GETEC (`/upMasiOcMen`), esta consola opera como el punto de inicio de trámite para el equipo de **Gestión de Red Móvil de Integratel / Telefónica (Planificación y Despliegue)**, permitiéndole canalizar de forma estructurada las solicitudes contractuales hacia la cola de atención financiera, evitando el registro manual unitario obra por obra:

1. **GENERACIÓN MASIVA DE CREACIÓN OC (`upMasiOcCre`):** Carga en lote de Itemplans en estado `PDT. OC` (`idEstadoPlan = 24`) con cotizaciones de mano de obra formalmente aprobadas (`RN-MAS-001`, `RN-MAS-018`), generando solicitudes correlativas de Creación de OC en estado `PENDIENTE` (`estado = 1`) en `solicitud_orden_compra`, imputadas a sus respectivos elementos `PEP 1` y `PEP 2` con el producto estándar CAPEX `5000045046` (`config_id_producto_capex`).
2. **GENERACIÓN MASIVA DE EDICIÓN OC (`upMasiCreOcEdi`):** Carga en lote de obras liquidadas que registraron incrementos de costo o variación de partidas ejecutadas (`flg_solicitud_edic = 1`, `RN-MAS-006`), generando adendas de Edición de OC en estado `PENDIENTE` para su regularización ante SAP ERP.
3. **GENERACIÓN MASIVA DE ANULACIÓN OC (`upMasiCreOcAnul`):** Procesamiento en lote de solicitudes de baja y anulación de posiciones de compra no ejecutadas o desestimadas administrativamente en el plan de obra.
4. **CERTIFICACIÓN MASIVA (OPCIÓN INHABILITADA POR GOBERNANZA):** La opción de certificación permanece restringida (`disabled`) en esta interfaz, ya que el ciclo de vida de Más Despliegue exige que la certificación se dispare exclusivamente a través de la validación técnica de obra y la suscripción jerárquica de actas digitales (`RN-MAS-007`, `RN-MAS-008`), prohibiendo la generación abierta sin sustento de actas visadas.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | Gestor Móvil Telefónica / Integratel (`idPerfil IN [57, 4, 53]`) | Analista GETEC (Finanzas) | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Acceso y Selección de Modalidad en Hub** | **A / R** | I | **S** (Valida Permiso DB ID 307) |
| **2. Enrutamiento a Sub-Consola de Generación Batch** | **A / R** | I | **R** (Redirige a Sub-Consola Destino) |
| **3. Carga y Procesamiento de Plantilla Excel en Lote** | **A / R** | I | **R** (Valida Itemplans y Registra Solicitudes) |
| **4. Recepción en Cola de Atención Financiera** | I | **A / R** | **R** (Pone a Disposición en Bandeja GETEC) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Validación de Seguridad RBAC"]
        start_node(["🟢 Inicio: Acceso a /upMasiCreOcMen"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> check_permiso{"❓ ¿Cuenta con Permiso DB ID 307?"}
        check_permiso -- "No" --> redirect_denied["🔴 Bloquear Acceso / Redirigir a Login"]
        check_permiso -- "Sí" --> load_menu["📋 Desplegar Consola con Selector #selectOptionCho"]
    end

    subgraph S2 ["2. Selección y Decisión de Modalidad Masiva"]
        load_menu --> select_option["📝 Seleccionar Tipo de Solicitud Masiva"]
        select_option --> click_continue["👆 Clic en Botón 'IR A OPCION' (goToOption)"]
        click_continue --> validate_selection{"❓ ¿Opción Válida Seleccionada?"}
        validate_selection -- "No (Vacío o Deshabilitada)" --> alert_missing["⚠️ Alerta: Debe seleccionar una opción para continuar"]
        alert_missing --> select_option
        validate_selection -- "Sí" --> branch_route{"❓ ¿Ruta Destino Seleccionada?"}
    end

    subgraph S3 ["3. Despacho hacia Sub-Consolas de Generación Batch"]
        branch_route -- "upMasiOcCre" --> nav_creacion["🧭 Redirigir a /upMasiOcCre (Creación Masiva Solicitudes OC)"]
        branch_route -- "upMasiCreOcEdi" --> nav_edicion["🧭 Redirigir a /upMasiCreOcEdi (Edición Masiva Solicitudes OC)"]
        branch_route -- "upMasiCreOcAnul" --> nav_anulacion["🧭 Redirigir a /upMasiCreOcAnul (Anulación Masiva Solicitudes OC)"]
    end

    nav_creacion --> end_node(["🔴 Fin: Redirección Concluida a Sub-Consola de Generación"])
    nav_edicion --> end_node
    nav_anulacion --> end_node
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Móvil Telefónica / Integratel
    participant UI as Consola Hub Generación (/upMasiCreOcMen)
    participant Core as Backend HubLean (C_creacion_solicitud_oc_menu)
    participant LibUtils as Componente lib_utils (RBAC)
    participant SubConsola as Sub-Consola de Generación Batch Destino

    Note over Gestor,UI: Fase 1: Autenticación y Autorización RBAC
    Gestor->>UI: 1. Accede a la URL /upMasiCreOcMen
    UI->>Core: 2. Petición GET /upMasiCreOcMen
    Core->>Core: 3. Validar sesión activa (usernameSession, descPerfilSession)
    Core->>LibUtils: 4. getHTMLPermisos(permisos, 250, 307, ID_MODULO_ADMINISTRATIVO)
    LibUtils-->>Core: 5. Retorna hasPermiso = true y opciones HTML del árbol
    Core-->>UI: 6. Renderiza vista v_creacion_solicitud_oc_menu con selector #selectOptionCho

    Note over Gestor,UI: Fase 2: Selección y Despacho Operativo
    Gestor->>UI: 7. Selecciona modalidad en dropdown (#selectOptionCho)
    Gestor->>UI: 8. Hace clic en botón "IR A OPCION"
    UI->>UI: 9. Ejecuta función goToOption()
    alt Opción Válida Habilitada (upMasiOcCre / upMasiCreOcEdi / upMasiCreOcAnul)
        UI->>SubConsola: 10a. Redirección HTTP hacia la sub-consola seleccionada
        SubConsola-->>Gestor: 11a. Despliega interfaz de carga de plantilla Excel y descarga de formato
    else Opción Vacía o Inhabilitada
        UI-->>Gestor: 10b. Bloquea avance y emite alerta de selección requerida (MSG-MAS-GMC-003)
    end
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de Navegación del Hub
| Control UI | Identificador DOM / Name | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Selector de Tipo de Solicitud** | `#selectOptionCho` | Select Dropdown (Select2) | • Vacío / Seleccionar (`value=""`)<br>• `upMasiOcCre`: CREACION<br>• `upMasiCreOcEdi`: EDICION<br>• `upMasiCreOcAnul`: ANULACION<br>• `CERTIFICACION (NO DISPONIBLE)` (`value=""`, `disabled`) | Obligatorio para avanzar. Contiene las claves de ruta relativa de las sub-consolas de carga masiva de solicitudes CAPEX. La opción de certificación se encuentra bloqueada permanentemente por gobernanza de firmas digitales (`RN-MAS-007`, `RN-MAS-008`). |
| **Botón de Enrutamiento** | `button.btn-success` (`goToOption`) | Botón Acción | Texto: "IR A OPCION" | Ejecuta la función JavaScript `goToOption()`. Obtiene el valor sanitizado con `$.trim($('#selectOptionCho').val())`. Si el valor es vacío, detiene la navegación y emite alerta. Si es válido, redirige a `window.location.href = option`. |

### 3.2 Matriz de Opciones y Destinos de Sub-Consolas de Generación
| Clave de Opción | Texto Desplegado en UI | Módulo / Transacción Asignada | Ruta Destino | Entidad Impactada y Estructura en Destino |
|---|---|---|---|---|
| `upMasiOcCre` | `CREACION` | Generación Masiva de Solicitudes de Creación OC | `/upMasiOcCre` | 1 columna: `Itemplan`. Obras deben encontrarse en estado `PDT. OC` (`idEstadoPlan = 24`) con cotización aprobada y disponibilidad presupuestal en sus grafos `PEP 1` y `PEP 2`. Persiste en `solicitud_orden_compra` con `tipo_solicitud = 1` y producto `5000045046`. |
| `upMasiCreOcEdi` | `EDICION` | Generación Masiva de Solicitudes de Edición OC | `/upMasiCreOcEdi` | 2 columnas: `Itemplan`, `Costo Solicitud`. Obras en `PRE-LIQUIDADO` / `TERMINADO` con cotización liquidada diferente a la OC inicial (`flg_solicitud_edic = 1`). Persiste adenda en `solicitud_orden_compra` con `tipo_solicitud = 2`. |
| `upMasiCreOcAnul` | `ANULACION` | Generación Masiva de Solicitudes de Anulación OC | `/upMasiCreOcAnul` | 2 columnas: `Itemplan`, `Motivo de Anulación`. Tramita la baja formal de posiciones presupuestales registradas en `solicitud_orden_compra` (`tipo_solicitud = 4`). |
| `-` | `CERTIFICACION (NO DISPONIBLE)` | Control Restringido de Certificación | - | Opción bloqueada (`disabled`). La certificación contable se dispara estrictamente mediante el cierre de liquidación técnica y suscripción secuencial del acta de certificación (`RN-MAS-007`, `RN-MAS-008`). |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Expiración de sesión de usuario autenticado | `MSG-MAS-GMC-001` | `$logedUser == null` / `redirect('login')` | SEGURIDAD / RBAC | Redirección inmediata a login | "Su sesión ha expirado. Ingrese nuevamente al sistema." |
| Usuario sin permiso DB ID 307 asignado | `MSG-MAS-GMC-002` | `$result['hasPermiso'] == false` | SEGURIDAD / RBAC | Bloqueo de acceso y redirección a página de inicio | "Acceso denegado: no cuenta con privilegios para Gestión Masiva de Orden Compra CAPEX." |
| Clic en "IR A OPCION" sin seleccionar modalidad | `MSG-MAS-GMC-003` | `goToOption(): option == ""` | GESTOR MOVIL TELEFONICA | Bloqueo de avance en cliente | "Debe seleccionar una opción para continuar." |
| Intento de selección de opción inhabilitada | `MSG-MAS-GMC-004` | `option.prop('disabled') == true` | GESTOR MOVIL TELEFONICA | Imposibilidad de seleccionar en dropdown | "La opción seleccionada no está disponible para generación masiva directa." |
| Estructura de plantilla inválida en sub-consola | `MSG-MAS-GMC-005` | Excepción de parser en sub-consola destino | GESTOR MOVIL TELEFONICA | Rechazo del lote por la sub-consola | "El archivo cargado no cumple con el formato estructurado requerido." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-001` (Condición de Itemplans para Emisión Masiva de OC):** Solo pueden procesarse en la sub-consola de creación masiva aquellos Itemplans que cuenten con su cotización técnica y económica de mano de obra formalmente aprobada y se encuentren en estado `PDT. OC` (`idEstadoPlan = 24`).
* **`RN-MAS-006` (Disparo Condicional de Solicitud de Edición de OC):** La generación masiva de edición (`upMasiCreOcEdi`) solo admite obras cuyo costo liquidado difiera del monto original de la orden de compra previa (`flg_solicitud_edic = 1`), auditando que la variación cuente con cobertura presupuestal.
* **`RN-MAS-007` (Secuencia Jerárquica Estricta de Firmas Digitales):** La suscripción del Acta de Certificación exige el cumplimiento ordenado de aprobaciones (Jefe EECC $\rightarrow$ Supervisor $\rightarrow$ Jefe TDP $\rightarrow$ Gerente TDP). Esta gobernanza prohíbe la emisión de solicitudes de certificación masivas abiertas por archivo plano, sustentando el estado deshabilitado de la opción en el selector.
* **`RN-MAS-008` (Sincronización Obligatoria entre Edición de OC y Firmas para Certificar):** La certificación de OC (`tipo_solicitud = 3`) solo puede transicionar a estado `PENDIENTE` cuando el 100% de las firmas digitales se hayan completado y las adendas de edición previas hayan sido atendidas en SAP, impidiendo su generación desarticulada desde este hub.
* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):** Este hub gobierna exclusivamente solicitudes bajo financiamiento de inversiones de capital (**CAPEX**), vinculadas a proyectos de inversión imputados a elementos `PEP 1` y `PEP 2`. En estas órdenes, el producto de telecomunicaciones predeterminado corresponde canónicamente a `5000045046` (`config_id_producto_capex`).
* **`RN-MAS-022` (Validación de Disponibilidad Presupuestal PEP 1 / PEP 2):** Al generarse las solicitudes en lote, el sistema audita concurrentemente que la suma acumulada de las órdenes no sobrepase el saldo disponible del elemento PEP asociado en SAP ERP (`sap_detalle`).
* **`RN-MAS-024` (Unicidad de Orden de Compra y Estado de Solicitud):** Cada solicitud generada en lote se persiste en la entidad CAPEX `solicitud_orden_compra` en estado inicial **`PENDIENTE`** (`estado = 1`) y vinculada de forma unívoca a su Itemplan en `itemplan_x_solicitud_oc`, quedando lista para ser consumida en la consola de atención de GETEC (`/upMasiOcMen`).
* **`RN-GLO-001` (Secuencia Obligatoria de Estados del Itemplan):** Las solicitudes generadas mantienen la cronología estricta del ciclo de vida de la obra, prohibiendo saltos de etapa o emisiones de compra para obras no cotizadas.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo RBAC/JWT):** Toda selección, acceso y despacho batch requiere autenticación activa y posesión del permiso DB `307` asignado a perfiles autorizados de Más Despliegue (`GESTOR MOVIL TELEFONICA`, `ADMINISTRADOR`, `GESTOR PRESUPUESTAL`).

---

## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Autenticación RBAC y Carga de Menú Dinámico de Solicitudes CAPEX
* **Propósito Operativo:** Validar la identidad del usuario y verificar que cuente con el permiso de Gestión Masiva de Orden Compra CAPEX (ID `307`, Módulo Padre `308`), desplegando la consola de navegación con el selector de opciones.
* **Criterios de Entrada:** Credenciales de sesión activa, árbol de permisos (`permisosArbol`).
* **Lógica de Decisión y Reglas de Negocio:** Evaluar que `usernameSession` no sea nulo. Invocar `lib_utils::getHTMLPermisos(permisos, 250, 307, ID_MODULO_ADMINISTRATIVO)`. Si `hasPermiso == true`, cargar la vista; caso contrario, redirigir a login (`MSG-MAS-GMC-002`).
* **Resultado y Efecto de Negocio:** Despliegue de la consola web con el selector `#selectOptionCho`.
* 📌 *Traza Legacy de Verificación:* Endpoint `/upMasiCreOcMen` -> `C_creacion_solicitud_oc_menu::index()`.

#### Capacidad 2: Selección y Despacho Operativo de Modalidades Batch
* **Propósito Operativo:** Permitir al gestor de red móvil elegir la modalidad de generación masiva requerida y despacharlo de forma segura hacia la sub-consola especializada.
* **Criterios de Entrada:** Valor seleccionado en `#selectOptionCho`.
* **Lógica de Decisión y Reglas de Negocio:** Validar que el valor no sea vacío (`MSG-MAS-GMC-003`). Validar que pertenezca al catálogo cerrado de opciones habilitadas (`upMasiOcCre`, `upMasiCreOcEdi`, `upMasiCreOcAnul`). Redirigir a la URL correspondiente vía cliente web.
* **Resultado y Efecto de Negocio:** Apertura de la interfaz especializada para la carga del archivo Excel respectivo.
* 📌 *Traza Legacy de Verificación:* Función JavaScript `goToOption()` en `v_creacion_solicitud_oc_menu.php`.

#### Capacidad 3: Enrutamiento hacia Carga Masiva de Solicitudes de Creación OC
* **Propósito Operativo:** Despachar al usuario hacia `/upMasiOcCre` para la importación en lote de listas de Itemplans y generación masiva de solicitudes de compra iniciales (`RN-MAS-001`, `RN-MAS-010`).
* **Criterios de Entrada:** Selección de `upMasiOcCre`.
* **Lógica de Decisión:** Enrutamiento a la sub-consola de creación masiva de solicitudes.
* **Resultado y Efecto de Negocio:** Acceso habilitado a la sub-consola de importación de Itemplans, donde se crearán las órdenes en `solicitud_orden_compra` con producto predeterminado `5000045046`.
* 📌 *Traza Legacy:* Ruta `/upMasiOcCre` (`cf_certificacion/C_creacion_solicitud_creacion_masivo`).

#### Capacidad 4: Enrutamiento hacia Carga Masiva de Solicitudes de Edición OC
* **Propósito Operativo:** Despachar al usuario hacia `/upMasiCreOcEdi` para la emisión masiva de adendas de variación presupuestal para obras liquidadas (`RN-MAS-006`).
* **Criterios de Entrada:** Selección de `upMasiCreOcEdi`.
* **Lógica de Decisión:** Enrutamiento a la sub-consola de edición masiva de solicitudes.
* **Resultado y Efecto de Negocio:** Acceso habilitado a la sub-consola de adendas de edición para registrar solicitudes de tipo 2 en `solicitud_orden_compra`.
* 📌 *Traza Legacy:* Ruta `/upMasiCreOcEdi` (`cf_certificacion/C_creacion_solicitud_edicion_masivo`).

#### Capacidad 5: Enrutamiento hacia Carga Masiva de Solicitudes de Anulación OC
* **Propósito Operativo:** Despachar al usuario hacia `/upMasiCreOcAnul` para tramitar en lote la baja de órdenes de compra o desestimación de posiciones presupuestales.
* **Criterios de Entrada:** Selección de `upMasiCreOcAnul`.
* **Lógica de Decisión:** Enrutamiento a la sub-consola de anulación masiva.
* **Resultado y Efecto de Negocio:** Acceso habilitado para tramitar solicitudes de anulación (tipo 4) en `solicitud_orden_compra`.
* 📌 *Traza Legacy:* Ruta `/upMasiCreOcAnul` (`cf_certificacion/C_creacion_solicitud_anulacion_masivo`).

### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Este hub actúa como compuerta de origen que alimenta la tubería transaccional de compras en Más Despliegue:
1. **Generación de Solicitudes en Base de Datos:** Las sub-consolas hijas leen las plantillas Excel y persisten registros en `solicitud_orden_compra` (entidad exclusiva CAPEX) e `itemplan_x_solicitud_oc` en estado `PENDIENTE` (`estado = 1`), imputando el identificador de producto estándar `5000045046` (`config_id_producto_capex`) y enlazando los proyectos de inversión con sus elementos `PEP 1` y `PEP 2`.
2. **Cola de Atención Financiera de GETEC (`/upMasiOcMen`):** Una vez generadas las solicitudes en lote por Integratel/Telefónica, estas quedan inmediatamente disponibles en la bandeja de atención masiva de GETEC para ser conciliadas con los números de Cesta y OC emitidos por SAP ERP.
3. **Segregación del Circuito de Certificación:** Por mandato de gobernanza documental (`RN-MAS-007`, `RN-MAS-008`), las solicitudes de certificación no se originan desde este menú masivo, requiriendo el visado jerárquico digital de las actas de certificación antes de su presentación ante SAP.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST / BDD)

* **Escenario 1: Acceso Conforme al Hub de Generación Masiva (Happy Path):**
  * **Dado que** un Gestor Móvil Telefónica cuenta con sesión activa y permiso RBAC `307`,
  * **Cuando** accede a la ruta `/upMasiCreOcMen`,
  * **Entonces** el sistema valida satisfactoriamente los privilegios y despliega la consola con el selector `#selectOptionCho` conteniendo las opciones de Creación, Edición y Anulación masiva.

* **Escenario 2: Despacho Exitoso hacia Sub-Consola de Creación Masiva:**
  * **Dado que** el gestor se encuentra en la consola `/upMasiCreOcMen`,
  * **Cuando** selecciona la opción `upMasiOcCre: CREACION` y pulsa "IR A OPCION",
  * **Entonces** el sistema ejecuta `goToOption()` y redirige de inmediato a la sub-consola `/upMasiOcCre`.

* **Escenario 3: Despacho Exitoso hacia Sub-Consola de Edición Masiva:**
  * **Dado que** el gestor se encuentra en la consola `/upMasiCreOcMen`,
  * **Cuando** selecciona la opción `upMasiCreOcEdi: EDICION` y pulsa "IR A OPCION",
  * **Entonces** el sistema ejecuta `goToOption()` y redirige de inmediato a la sub-consola `/upMasiCreOcEdi`.

* **Escenario 4: Despacho Exitoso hacia Sub-Consola de Anulación Masiva:**
  * **Dado que** el gestor se encuentra en la consola `/upMasiCreOcMen`,
  * **Cuando** selecciona la opción `upMasiCreOcAnul: ANULACION` y pulsa "IR A OPCION",
  * **Entonces** el sistema ejecuta `goToOption()` y redirige de inmediato a la sub-consola `/upMasiCreOcAnul`.

* **Escenario 5: Bloqueo de Avance por Omisión de Selección:**
  * **Dado que** el selector `#selectOptionCho` se encuentra en blanco (opción vacía),
  * **Cuando** el usuario hace clic en el botón "IR A OPCION",
  * **Entonces** el sistema detiene el avance y muestra la advertencia `"Debe seleccionar una opción para continuar."` (`MSG-MAS-GMC-003`).

* **Escenario 6: Bloqueo de Acceso por Falta de Permiso DB 307:**
  * **Dado que** un usuario autenticado carece del permiso DB ID `307`,
  * **Cuando** intenta acceder directamente a `/upMasiCreOcMen`,
  * **Entonces** el sistema deniega el acceso y lo redirige a la pantalla de login (`MSG-MAS-GMC-002`).

* **Escenario 7: Restricción Bloqueante de Certificación Masiva Directa:**
  * **Dado que** el gestor interactúa con el selector `#selectOptionCho`,
  * **Cuando** visualiza la opción "CERTIFICACION (NO DISPONIBLE)",
  * **Entonces** el sistema la mantiene permanentemente en estado deshabilitado (`disabled`), impidiendo su selección por regla de gobernanza documental (`RN-MAS-007`, `RN-MAS-008`).

### 6.4 Matriz de Trazabilidad a Historias de Usuario (INVEST)

| Subflujo / Capacidad Origen | Código de Historia | Título Oficial de la Historia | Bounded Context | Tipo de Historia | Entregable / Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Capacidad 1: Autenticación RBAC y Menú Dinámico** | `HU-MAS-053` | Consola Hub y Menú Dinámico de Gestión Masiva de Solicitudes de Orden de Compra CAPEX | `administrativo` | Navegación / Hub Central | `04_borradores/HU-MAS-053/` (`Draft`) |
| **Capacidad 2: Selección y Despacho Operativo** | `HU-MAS-054` | Selector y Despacho Operativo de Modalidades Batch de Compra CAPEX | `administrativo` | Selector / Despacho Router | `04_borradores/HU-MAS-054/` (`Draft`) |
| **Capacidad 3: Carga Masiva de Creación OC** | `HU-MAS-055` | Carga y Procesamiento Masivo de Solicitudes de Creación de OC CAPEX vía Archivo Excel | `administrativo` | Carga Masiva / Procesamiento Batch | `04_borradores/HU-MAS-055/` (`Draft`) |
| **Capacidad 4: Carga Masiva de Edición OC** | `HU-MAS-056` | Carga y Procesamiento Masivo de Solicitudes de Edición de OC CAPEX (Adendas) vía Archivo Excel | `administrativo` | Carga Masiva / Adendas Presupuestales | `04_borradores/HU-MAS-056/` (`Draft`) |
| **Capacidad 5: Carga Masiva de Anulación OC** | `HU-MAS-057` | Carga y Procesamiento Masivo de Solicitudes de Anulación de Posición OC CAPEX vía Archivo Excel | `administrativo` | Carga Masiva / Anulación Batch | `04_borradores/HU-MAS-057/` (`Draft`) |
