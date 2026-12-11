---
id: "HU-MAS-053"
title: "Consola Hub y Menú Dinámico de Gestión Masiva de Solicitudes de Orden de Compra CAPEX"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "administrativo"
parent_flow: "FLUJO-MAS-ADM-SOL-MAS-CAPEX"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/gestion_masiva_oc_capex.md"
parent_epic: "HL-134"
prerequisites: []
applicable_business_rules:
  - "RN-MAS-007"
  - "RN-MAS-008"
  - "RN-MAS-010"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "upMasiCreOcMen"
  permission_db_id: 307
  endpoint: "/cf_certificacion/C_creacion_solicitud_oc_menu"
target_architecture:
  frontend: "Angular 18+ (Standalone Components / Reactive Navigation Hub)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-053`  
> **Flujo Origen:** `FLUJO-MAS-ADM-SOL-MAS-CAPEX`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-053` (✅ Entregado)
* **Título de la Historia:** Consola Hub y Menú Dinámico de Gestión Masiva de Solicitudes de Orden de Compra CAPEX (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Certificación y Compras CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Gestor Móvil Telefónica / Gestor Integratel (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder a una consola centralizada protegida por perfilamiento RBAC que despliegue la presentación institucional, descripción operativa y el menú dinámico de modalidades masivas de compra CAPEX (Creación, Edición y Anulación), manteniendo bloqueada permanentemente la opción de certificación directa por gobernanza documental (✅ Entregado)
* **Valor / Beneficio (Para):** Disponer de un punto de entrada seguro y normado para canalizar la generación masiva de solicitudes contractuales hacia GETEC y SAP, garantizando que los gestores de red móvil tramiten lotes de compra autorizados sin dispersión operativa (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ADMINISTRADOR`, `ROLE_GESTOR_PRESUPUESTAL`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:solicitud_oc_capex:menu:read`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "CAPEX"`
* **Comportamiento en Frontend (Angular 18+):** Activación de la ruta `/solicitudes-oc-capex/menu` mediante `canActivate: [AuthGuard]` validando el scope `mas_despliegue:solicitud_oc_capex:menu:read`. Si el usuario carece del permiso, se deniega el acceso y se redirige a la pantalla de login con notificación de bloqueo.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/solicitudes-oc-capex/menu-opciones` protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:solicitud_oc_capex:menu:read')")`. Retorna el catálogo estructurado de opciones disponibles y el estado de habilitación de cada modalidad. Responde HTTP 403 Forbidden ante ausencia de scope.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En proyectos de inversión de infraestructura móvil (**CAPEX**), la emisión masiva de solicitudes de Orden de Compra representa el inicio del ciclo contractual. Esta consola hub actúa como el portal de acceso unificado que segrega y distribuye las operaciones batch hacia sus sub-consolas especializadas, previniendo emisiones anárquicas o desalineadas de las normas de certificación.
* **Paso previo en la operación:** Aprobación técnica y económica de cotizaciones en `Consulta +Despliegue` o liquidación técnica de obras con variaciones de costo.
* **Paso posterior en la operación:** Selección interactiva de modalidad y despacho operativo (`HU-MAS-054`) hacia la sub-consola especializada (`HU-MAS-055`, `HU-MAS-056` o `HU-MAS-057`).
* **Premisas de Estado:** Usuario con sesión JWT válida, rol asignado con privilegios CAPEX y conectividad activa con el backend Genesis.
* 🚫 **Fuera de Alcance:**
  * Procesamiento o parsing de archivos Excel (atendido en `HU-MAS-055`, `HU-MAS-056`, `HU-MAS-057`).
  * Despacho y redirección reactiva de rutas (atendido en `HU-MAS-054`).
  * Emisión de solicitudes OPEX (gobernadas por la bandeja OPEX independiente).
  * Solicitudes de certificación directa (bloqueadas estrictamente por `RN-MAS-007` y `RN-MAS-008`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`pnl`, `lbl`, `cbo`, `btn`, `spn`, `bdg`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `pnlHubGestionMasivaOc` | Panel Contenedor Principal | **Sí** | Agrupa la cabecera institucional, información de ayuda y controles de selección del hub. | Estructura centrada tipo tarjeta ejecutiva (`mat-card`) con elevación y diseño responsivo. | ✅ Entregado |
| `lblTituloHub` | Etiqueta de Título | **Sí** | Muestra el título descriptivo "Gestión Masiva de Solicitudes de Orden de Compra CAPEX". | Tipografía corporativa destacada, visible en todo momento. | ✅ Entregado |
| `lblDescripcionModulo` | Etiqueta Informativa | **Sí** | Detalla el alcance operativo y las modalidades de carga batch disponibles en el sistema. | Texto descriptivo con viñetas explicativas de Creación, Edición y Anulación. | ✅ Entregado |
| `cboTipoSolicitudMasiva` | Selector Desplegable (Select2 / MatSelect) | **Sí** | Despliega el catálogo de modalidades batch admitidas: Creación, Edición, Anulación y Certificación (inhabilitada). Dispara `selectionChange`. | Control obligatorio para habilitar el botón de despacho. Mantiene la opción "CERTIFICACION" deshabilitada (`disabled: true`). | ✅ Entregado |
| `btnIrAOpcion` | Botón de Acción Principal | **Sí** | Despacha la navegación hacia la sub-consola correspondiente. Dispara `onClick`. | Se encuentra deshabilitado reactivamente si no se ha seleccionado ninguna opción válida. | ✅ Entregado |
| `spnCargandoMenuHub` | Indicador de Progreso (Spinner) | **No** | Informa la carga asíncrona de los privilegios y opciones de menú desde el backend. | Se visualiza durante el ciclo de vida de inicialización del componente. | ✅ Entregado |
| `tstAlertaSeleccion` | Notificación Toast | **No** | Emite alertas contextuales en pantalla ante intentos de interacción inválidos. | Toast flotante de advertencia (duración 3 segundos). | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-007` | Secuencia Jerárquica Estricta de Firmas Digitales | La suscripción del Acta de Certificación exige el cumplimiento de la secuencia jerárquica obligatoria (Jefe EECC $\rightarrow$ Supervisor $\rightarrow$ Jefe TDP $\rightarrow$ Gerente TDP). Se prohíbe la generación abierta de solicitudes de certificación por lote sin respaldo documental firmado. | Restricción de Gobernanza / Opción Bloqueada |
| `RN-MAS-008` | Sincronización Obligatoria entre Edición de OC y Firmas para Certificar | La certificación de OC (`tipo_solicitud = 3`) solo puede generarse cuando el 100% de las firmas digitales se hayan completado y las adendas de edición previas hayan sido atendidas en SAP, sustentando la inhabilitación de la opción en el selector masivo. | Integridad Documental / Bloqueante |
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | Este hub gobierna exclusivamente solicitudes de inversión de capital (**CAPEX**) vinculadas a elementos `PEP 1` y `PEP 2` y producto estándar `5000045046` (`config_id_producto_capex`). | Clasificación Presupuestaria |
| `RN-GLO-001` | Auditoría Inmutable | Todo acceso al menú y selección de modalidad registra trazabilidad inmutable de usuario, perfil y marca de tiempo. | Auditoría y Seguridad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y token JWT con scope `mas_despliegue:solicitud_oc_capex:menu:read`. | Control de Acceso Bloqueante |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Bloqueo:**
  * `MSG-MAS-GMC-001`: `"Su sesión ha expirado. Ingrese nuevamente al sistema."`
  * `MSG-MAS-GMC-002`: `"Acceso denegado: no cuenta con privilegios para Gestión Masiva de Orden Compra CAPEX."`
  * `MSG-MAS-GMC-004`: `"La opción seleccionada no está disponible para generación masiva directa."`
* **Mensaje de Confirmación:**
  * `MSG-MAS-CNF-053`: `"¿Está seguro de navegar hacia la sub-consola seleccionada?"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`pnlHubGestionMasivaOc` (Panel Contenedor):**
  * *Función Operativa:* Presenta la interfaz visual del hub, centralizando el acceso a las tres modalidades batch habilitadas.
  * *Evento / Acción Disparadora:* Carga de ruta `/solicitudes-oc-capex/menu`.
  * *Validación y Reglas Asociadas:* Renderiza la vista únicamente si el usuario cuenta con el permiso correspondiente (`*hasPermission`).
  * *Feedback Visual:* Tarjeta centrada en pantalla con sombra de elevación, icono de gestión de compras y fondo neutro accesible.
* **`cboTipoSolicitudMasiva` (Selector Desplegable):**
  * *Función Operativa:* Permite al gestor seleccionar la modalidad batch a ejecutar entre:
    * `upMasiOcCre`: CREACION (Generación masiva de solicitudes de creación de OC).
    * `upMasiCreOcEdi`: EDICION (Generación masiva de adendas de edición de OC).
    * `upMasiCreOcAnul`: ANULACION (Generación masiva de solicitudes de anulación de OC).
    * `CERTIFICACION`: Inhabilitada (`disabled = true`) con etiqueta explicativa *"CERTIFICACION (NO DISPONIBLE POR GOBERNANZA)"*.
  * *Evento / Acción Disparadora:* `selectionChange`.
  * *Validación y Reglas Asociadas:* Impide la selección de opciones en blanco o deshabilitadas.
  * *Feedback Visual:* Resaltado del ítem seleccionado y deshabilitación visual con icono de candado en la opción de certificación.
* **`btnIrAOpcion` (Botón de Acción):**
  * *Función Operativa:* Desencadena la navegación reactiva hacia la sub-consola elegida.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Validación y Reglas Asociadas:* Permanece habilitado solo si `cboTipoSolicitudMasiva` contiene un valor válido.
  * *Feedback Visual:* Botón de color corporativo con etiqueta "IR A OPCION" e icono de flecha hacia adelante.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Layout institucional con breadcrumb superior (`Inicio > Administrativo > Gestión Masiva OC CAPEX`), panel centrado tipo tarjeta con descripción ejecutiva y bloque interactivo de selección.
* **Manejo de Estado Reactivo:** Formulario reactivo `frmHubMasivoOc` implementado mediante Angular Signals (`selectedOption = signal('')`). Directiva estructural `*hasPermission="'mas_despliegue:solicitud_oc_capex:menu:read'"` en el contenedor principal.
* **Flujo de Interacción:**
  1. El usuario navega hacia `/solicitudes-oc-capex/menu`.
  2. El guard de autenticación valida el token y permisos RBAC. Si falla, redirige a login con `MSG-MAS-GMC-002`.
  3. La pantalla carga el panel institucional y puebla `cboTipoSolicitudMasiva`.
  4. La opción de certificación se visualiza bloqueada con tooltip explicativo de gobernanza de firmas digitales.
  5. El usuario selecciona una opción y el botón `btnIrAOpcion` se activa reactivamente para proceder al despacho.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-053 @smoke @happy_path
Escenario: Acceso exitoso a la consola Hub de Gestión Masiva de Solicitudes OC CAPEX
  Dado que el usuario con rol "ROLE_GESTOR_MOVIL" y scope "mas_despliegue:solicitud_oc_capex:menu:read" está autenticado
  Cuando accede a la ruta "/solicitudes-oc-capex/menu"
  Entonces el sistema valida satisfactoriamente los privilegios RBAC
  Y despliega el panel contenedor "pnlHubGestionMasivaOc"
  Y presenta el selector "cboTipoSolicitudMasiva" con las opciones habilitadas de Creación, Edición y Anulación
  Y el botón "btnIrAOpcion" se encuentra inicialmente en estado inactivo

@HU-MAS-053 @negative @security
Escenario: Bloqueo de acceso a usuario sin privilegios RBAC requeridos
  Dado que un usuario autenticado carece del scope "mas_despliegue:solicitud_oc_capex:menu:read"
  Cuando intenta ingresar a la ruta "/solicitudes-oc-capex/menu"
  Entonces el sistema deniega el acceso con código HTTP 403 Forbidden
  Y redirige al usuario a la pantalla de login
  Y despliega la notificación oficial "MSG-MAS-GMC-002"

@HU-MAS-053 @business_rule @governance
Escenario: Inhabilitación mandatoria de la opción de certificación directa en el menú
  Dado que el gestor se encuentra en la consola hub de gestión masiva
  Cuando despliega el listado de opciones de "cboTipoSolicitudMasiva"
  Entonces la opción "CERTIFICACION" se presenta en estado inactivo y bloqueado
  Y muestra un tooltip informando que la certificación exige firmas digitales jerárquicas previas según las reglas "RN-MAS-007" y "RN-MAS-008"

@HU-MAS-053 @alternative @navigation
Escenario: Habilitación dinámica del botón de despacho ante selección válida
  Dado que el gestor visualiza el selector "cboTipoSolicitudMasiva"
  Cuando selecciona la opción "CREACION (upMasiOcCre)"
  Entonces el sistema actualiza reactivamente el estado del formulario
  Y habilita el botón "btnIrAOpcion" para permitir la navegación hacia la sub-consola correspondiente
```
