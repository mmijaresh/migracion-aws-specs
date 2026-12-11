---
id: "HU-MAS-095"
title: "Consola Hub y Enrutador de Navegación de Orden de Compra IP Grupal (Bolsa de Compras / Itemplan Grupal)"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "certificacion_compras"
parent_flow: "FLUJO-MAS-ADM-OC-IP-GRUPAL-HUB"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/orden_de_compra_ip_grupal.md"
parent_epic: "HL-134"
prerequisites: []
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-011"
  - "RN-MAS-013"
  - "RN-MAS-020"
  - "RN-MAS-021"
  - "RN-MAS-022"
  - "RN-MAS-023"
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "Menú Principal -> Módulo Administrativo -> Orden De Compra IP Grupal"
  permission_db_id: 451
  endpoint: "/SolicitudOcBolsa/getBandeja"
target_architecture:
  frontend: "Angular 18+ (Standalone Hub Dashboard / Angular Material Cards / Dynamic RBAC Directives)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-095`  
> **Flujo Origen:** `FLUJO-MAS-ADM-OC-IP-GRUPAL-HUB`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-095` (✅ Entregado)
* **Título de la Historia:** Consola Hub y Enrutador de Navegación de Orden de Compra IP Grupal (Bolsa de Compras / Itemplan Grupal) (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Certificación y Compras (✅ Entregado)
* **Rol de Usuario (Como):** Gestor Móvil Telefónica / Analista GETEC (Finanzas) / Supervisor de Finanzas (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder a una consola centralizadora protegida por el permiso padre DB `451` que articule y enrute de forma interactiva y segura hacia los 3 submódulos operacionales de Órdenes de Compra en modalidad Grupal (Bandeja Regular de Consulta, Bandeja de Quiebres y Atención Masiva de Solicitudes Batch SAP), habilitando condicionalmente cada opción según los privilegios RBAC del usuario. (✅ Entregado)
* **Valor / Beneficio (Para):** Contar con un punto de entrada único, intuitivo y estandarizado que organice el ciclo de vida de las bolsas de compra en Más Despliegue, garantizando que cada perfil (Gestor de Obra o Analista Financiero) acceda exclusivamente a las funciones autorizadas sin dispersión de enlaces ni fallos de seguridad. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  * `ROLE_GESTOR_MOVIL_TELEFONICA`, `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR` (Permiso Legacy DB Padre `451`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:solicitud_oc_grupal:hub:read` (equivalente al permiso macro DB `451`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:dominio == "mas_despliegue"`.
* **Comportamiento en Frontend (Angular 18+):**
  * Activación de la ruta `/mas-despliegue/administrativo/oc-grupal-hub` protegida por `canActivate: [PermissionGuard]` verificando el scope `mas_despliegue:solicitud_oc_grupal:hub:read`.
  * Cada tarjeta operativa evalúa directivas estructurales `*hasPermission` con los scopes específicos hijos:
    - Tarjeta Bandeja Regular: `*hasPermission="'mas_despliegue:solicitud_oc_grupal:bandeja:read'"` (Permiso DB 452).
    - Tarjeta Bandeja Quiebres: `*hasPermission="'mas_despliegue:solicitud_oc_grupal:quiebre:read'"` (Permiso DB 453).
    - Tarjeta Atención Masiva: `*hasPermission="'mas_despliegue:solicitud_oc_grupal:atencion_masiva:write'"` (Permisos DB 451/452).
  * Si el usuario carece del permiso para un submódulo, la tarjeta se renderiza en estado atenuado con badge `"Sin Acceso"` y el botón de acción se deshabilita con tooltip explicativo.
* **Comportamiento en Backend (Spring Boot 3):**
  * Endpoint `GET /api/v1/solicitudes-oc-bolsa/hub/opciones` protegido con:
    `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:solicitud_oc_grupal:hub:read')")`.
  * Retorno del catálogo de submódulos autorizados y métricas analíticas rápidas de resumen.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La modalidad de Orden de Compra Grupal (Bolsa de Compras) agrupa múltiples obras de Planta Interna y Despliegue Móvil que comparten contrata y contrato marco bajo un único contenedor presupuestario ante SAP ERP. Debido a la multiplicidad de actividades (consulta regular, auditoría de déficits presupuestales en quiebres y liquidación batch masiva con Fast-Track), este Hub actúa como la fachada operacional que orquesta la navegación integral de los usuarios. (✅ Entregado)
* **Paso previo en la operación:** El usuario inicia sesión en HubLean y selecciona en el menú principal "Módulo Administrativo -> Orden De Compra IP Grupal". (✅ Entregado)
* **Paso posterior en la operación:** El usuario selecciona la consola especializada requerida:
  - Navega hacia la Bandeja Regular (`HU-MAS-088` a `HU-MAS-091`) para monitoreo general o envío a quiebre.
  - Navega hacia la Bandeja de Quiebres (`HU-MAS-092` a `HU-MAS-094`) para regularización presupuestal y liberación.
  - Navega hacia la Atención Masiva (`HU-MAS-085` a `HU-MAS-087`) para cargar plantillas Excel y liquidar OCs con SAP. (✅ Entregado)
* **Premisas de Estado:**
  * El usuario debe contar con sesión activa y poseer el permiso padre DB `451`. (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * La ejecución directa de consultas de grilla o transacciones de negocio (delegadas a cada submódulo específico).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención canónica de prefijos Java/.NET (`pnl`, `lbl`, `crd`, `btn`, `bdg`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `pnlHubOcGrupal` | Panel Contenedor Principal (`mat-card` layout) | **Sí** | Contenedor maestro del Dashboard Hub de OC Grupal. | Diseño responsive CSS Grid (3 columnas en desktop, 1 columna en móvil). | ✅ Entregado |
| `lblTituloHub` | Etiqueta Título (`h1`) | **Sí** | Encabezado principal de la consola de navegación. | Texto: `"Hub de Orden De Compra IP Grupal (Bolsa de Compras)"`. | ✅ Entregado |
| `lblDescripcionHub` | Etiqueta Párrafo (`p`) | **Sí** | Texto descriptivo de la funcionalidad y propósito del macroflujo. | Presenta resumen de consolidación de Itemplan Grupal y flujo operativo. | ✅ Entregado |
| `crdBandejaRegular` | Tarjeta de Módulo (`mat-card`) | **Sí** | Representa el submódulo 1: Bandeja de Consulta y Seguimiento Grupal. | Elevación `mat-elevation-z3`, animación hover y borde lateral azul corporativo. | ✅ Entregado |
| `lblTituloBandejaRegular` | Etiqueta Título Tarjeta (`h2`) | **Sí** | Título del submódulo de consulta regular. | Texto: `"Bandeja de Orden de Compra Grupal"`. | ✅ Entregado |
| `lblDescBandejaRegular` | Etiqueta Descriptiva (`p`) | **Sí** | Describe las capacidades del submódulo 1. | Texto: `"Monitoreo multicriterio de solicitudes regulares, auditoría de desglose de obras hijas en modal y desvío a quiebres."` | ✅ Entregado |
| `bdgPermisoRegular` | Badge de Privilegio (`mat-chip`) | **Sí** | Indica el estado de acceso del usuario al submódulo 1. | Muestra `"Acceso Habilitado"` (verde) o `"Sin Permiso"` (gris). | ✅ Entregado |
| `btnAccederBandejaRegular` | Botón de Navegación (`mat-flat-button`) | **Sí** | Enruta hacia `/mas-despliegue/administrativo/bandeja-oc-grupal` en `(click)`. | Deshabilitado si el usuario carece del scope `mas_despliegue:solicitud_oc_grupal:bandeja:read`. | ✅ Entregado |
| `crdBandejaQuiebres` | Tarjeta de Módulo (`mat-card`) | **Sí** | Representa el submódulo 2: Bandeja de Quiebres de OC Grupal. | Elevación `mat-elevation-z3`, animación hover y borde lateral ámbar. | ✅ Entregado |
| `lblTituloBandejaQuiebres` | Etiqueta Título Tarjeta (`h2`) | **Sí** | Título del submódulo de quiebres. | Texto: `"Bandeja de Quiebres Presupuestales"`. | ✅ Entregado |
| `lblDescBandejaQuiebres` | Etiqueta Descriptiva (`p`) | **Sí** | Describe las capacidades del submódulo 2. | Texto: `"Evaluación técnica de bolsas retenidas por déficit de fondos y dictamen de liberación transaccional por GETEC."` | ✅ Entregado |
| `bdgPermisoQuiebres` | Badge de Privilegio (`mat-chip`) | **Sí** | Indica el estado de acceso del usuario al submódulo 2. | Muestra `"Acceso Habilitado"` (verde) o `"Solo Finanzas"` (gris). | ✅ Entregado |
| `btnAccederBandejaQuiebres` | Botón de Navegación (`mat-flat-button`) | **Sí** | Enruta hacia `/mas-despliegue/administrativo/bandeja-quiebres-oc-grupal` en `(click)`. | Deshabilitado si el usuario carece del scope `mas_despliegue:solicitud_oc_grupal:quiebre:read`. | ✅ Entregado |
| `crdAtencionMasiva` | Tarjeta de Módulo (`mat-card`) | **Sí** | Representa el submódulo 3: Atención Masiva de Solicitudes Grupal. | Elevación `mat-elevation-z3`, animación hover y borde lateral púrpura. | ✅ Entregado |
| `lblTituloAtencionMasiva` | Etiqueta Título Tarjeta (`h2`) | **Sí** | Título del submódulo de atención masiva. | Texto: `"Atención Masiva de Solicitudes (Batch SAP)"`. | ✅ Entregado |
| `lblDescAtencionMasiva` | Etiqueta Descriptiva (`p`) | **Sí** | Describe las capacidades del submódulo 3. | Texto: `"Carga de archivos Excel para creación, edición o anulación de OC y orquestación Fast-Track hacia EN OBRA."` | ✅ Entregado |
| `bdgPermisoAtencionMasiva` | Badge de Privilegio (`mat-chip`) | **Sí** | Indica el estado de acceso del usuario al submódulo 3. | Muestra `"Acceso Habilitado"` (verde) o `"Sin Permiso"` (gris). | ✅ Entregado |
| `btnAccederAtencionMasiva` | Botón de Navegación (`mat-flat-button`) | **Sí** | Enruta hacia `/mas-despliegue/administrativo/atencion-masiva-oc-grupal` en `(click)`. | Deshabilitado si el usuario carece del scope `mas_despliegue:solicitud_oc_grupal:atencion_masiva:write`. | ✅ Entregado |
| `spnCargaHub` | Spinner de Progreso (`mat-progress-spinner`) | No | Señalizador visual durante la verificación asíncrona de permisos del Hub. | Se muestra brevemente al cargar la vista. | ✅ Entregado |
| `tstNotificacionHub` | Componente Toast (`MatSnackBar`) | No | Despliega avisos informativos o alertas de privilegios insuficientes. | Duración paramétrica de 4000ms. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | El Hub enruta hacia submódulos que aplican la distinción contable obligatoria entre CAPEX (PEP 2) y OPEX (CECO/Cuenta). | Gobernanza Macro |
| `RN-MAS-011` | Asociación Jerárquica Condicional a Itemplan Grupal / OC Grupal | Articula la gobernanza integral de bolsas de compra que consolidan obras hijas. | Consistencia de Arquitectura |
| `RN-MAS-013` | Agrupación y Reglas de Presupuesto en OC Bolsa Móvil | Centraliza los submódulos que gestionan techos consolidados de presupuesto. | Arquitectura Financiera |
| `RN-MAS-020` | Transición de Estado Condicional de Itemplan Bolsa | Supervisa el ciclo de vida coordinado entre bolsas y solicitudes. | Ciclo de Vida |
| `RN-MAS-021` | Fast-Track y Asignación Directa de OC Bolsa a Obras Hijas | El Hub articula el acceso al submódulo que ejecuta la liquidación y despacho masivo hacia EN OBRA. | Despacho Operativo |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal y Contrato Marco | Enrutamiento condicionado a la existencia de contratos marco activos. | Gobernanza Contractual |
| `RN-MAS-023` | Tolerancia de Costos y Exención de Moneda Extranjera | Conecta con la liquidación batch sujeta a márgenes de tolerancia paramétricos. | Gobernanza de Liquidación |
| `RN-MAS-024` | Unicidad de OC y Control de Quiebres en Circuitos Masivos | Separa rigurosamente la Bandeja Regular, la Bandeja de Quiebres y la Atención Masiva para evitar colisiones. | Segregación de Circuitos |
| `RN-GLO-001` | Secuencia Obligatoria de Estados y Auditoría Inmutable | Asegura que el flujo de navegación respete la secuencia formal de estados. | Integridad de Proceso |
| `RN-GLO-002` | Autenticación y Rol Activo RBAC/JWT (Permiso Padre 451) | Requiere sesión activa y posesión obligatoria del scope `mas_despliegue:solicitud_oc_grupal:hub:read`. | Bloqueante / Seguridad |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Bloqueo:**
  * `MSG-MAS-OCG-001`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-MAS-OCG-002`: `"Acceso denegado: no cuenta con privilegios para la Bandeja de Orden de Compra Grupal."`
  * `MSG-MAS-OCG-003`: `"Acceso denegado: no cuenta con privilegios para la Bandeja de Quiebres de OC Grupal."`
  * `MSG-MAS-OCG-017`: `"Acceso denegado: no cuenta con privilegios para acceder al Hub de Orden De Compra IP Grupal."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`). A continuación se describe exhaustivamente cada componente, su función operativa y su interacción.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`pnlHubOcGrupal` (Panel Dashboard Hub):**
  * *Función Operativa:* Presentar una vista limpia, moderna y estructurada con las tres opciones del macroflujo de OC Grupal.
  * *Comportamiento:* Cabecera con título e icono de módulo, seguida de una grilla de 3 tarjetas `mat-card` equidistantes con efectos de sombra sutiles.
* **`crdBandejaRegular` (Tarjeta de Bandeja Regular):**
  * *Función Operativa:* Acceso a la consola principal de monitoreo regular de solicitudes de bolsa.
  * *Comportamiento Reactivo:* Al hacer clic en `btnAccederBandejaRegular`, navega mediante el Angular Router hacia `/mas-despliegue/administrativo/bandeja-oc-grupal`.
* **`crdBandejaQuiebres` (Tarjeta de Bandeja de Quiebres):**
  * *Función Operativa:* Acceso a la consola financiera de tratamiento de contingencias y liberación de quiebres por GETEC.
  * *Comportamiento Reactivo:* Evalúa el scope `mas_despliegue:solicitud_oc_grupal:quiebre:read`. Si el usuario carece de él, muestra badge `"Solo Finanzas"` y desactiva el botón de acceso.
* **`crdAtencionMasiva` (Tarjeta de Atención Masiva Batch):**
  * *Función Operativa:* Acceso a la herramienta de importación masiva Excel para liquidación de OCs con SAP ERP.
  * *Comportamiento Reactivo:* Al hacer clic en `btnAccederAtencionMasiva`, navega hacia `/mas-despliegue/administrativo/atencion-masiva-oc-grupal`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Dashboard interactivo basado en Angular Material y CSS Grid responsivo. Provee breadcrumb en el encabezado (`Inicio > Administrativo > Orden De Compra IP Grupal`), zona central de selección de consola y pie con información de soporte técnico.
* **Manejo de Estado Reactivo:** Componente standalone de Angular 18+ que consulta el servicio de autenticación y carga un Signal reactivo con los permisos del usuario (`userPermissions = inject(AuthService).permissions`).
* **Flujo de Interacción:** 1) El usuario ingresa a la ruta del Hub; 2) El sistema valida el scope padre `mas_despliegue:solicitud_oc_grupal:hub:read`; 3) Se renderizan las tres tarjetas operativas mostrando con badges visuales el estado de autorización de cada submódulo; 4) El usuario hace clic en el botón de la tarjeta deseada y navega fluidamente hacia la consola especializada.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-095 @smoke @happy_path
Escenario: Acceso y visualización exitosa del Hub de Orden de Compra Grupal con privilegios completos
  Dado que el usuario autenticado cuenta con el scope padre "mas_despliegue:solicitud_oc_grupal:hub:read"
  Y posee los scopes correspondientes para Bandeja Regular, Quiebres y Atención Masiva
  Cuando navega hacia la ruta "/mas-despliegue/administrativo/oc-grupal-hub"
  Entonces el sistema renderiza el Dashboard Hub "pnlHubOcGrupal"
  Y despliega habilitadas las 3 tarjetas operativas: "Bandeja de Orden de Compra Grupal", "Bandeja de Quiebres Presupuestales" y "Atención Masiva de Solicitudes (Batch SAP)"
  Y cada tarjeta muestra el badge "Acceso Habilitado" y su respectivo botón de navegación interactivo

@HU-MAS-095 @positive @navigation
Escenario: Navegación contextual hacia la Bandeja Regular
  Dado que el usuario visualiza el Hub de OC Grupal
  Cuando hace clic en el botón "btnAccederBandejaRegular"
  Entonces el Angular Router realiza la transición inmediata hacia "/mas-despliegue/administrativo/bandeja-oc-grupal"
  Y preserva el contexto de autenticación y permisos

@HU-MAS-095 @alternative @partial_permissions
Escenario: Visualización con permisos parciales (Gestor de Obra sin privilegios de Quiebres)
  Dado que un Gestor Móvil cuenta con scope "mas_despliegue:solicitud_oc_grupal:hub:read" pero carece de "mas_despliegue:solicitud_oc_grupal:quiebre:read"
  Cuando accede al Hub de navegación
  Entonces el sistema despliega habilitadas las tarjetas de "Bandeja Regular" y "Atención Masiva"
  Y renderiza la tarjeta de "Bandeja de Quiebres" en estilo atenuado con el badge "Solo Finanzas"
  Y mantiene deshabilitado el botón "btnAccederBandejaQuiebres" impidiendo el acceso a dicha consola

@HU-MAS-095 @negative @security
Escenario: Bloqueo de acceso por carecer del permiso padre del módulo
  Dado que un usuario autenticado no posee el scope "mas_despliegue:solicitud_oc_grupal:hub:read"
  Cuando intenta acceder directamente a la URL del Hub
  Entonces el guardia de seguridad intercepta la petición
  Y deniega el acceso desplegando la notificación oficial "MSG-MAS-OCG-017"
  Y redirige al usuario a la página de inicio
```
