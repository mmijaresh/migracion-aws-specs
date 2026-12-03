---
id: "HU-MAS-054"
title: "Selector y Despacho Operativo de Modalidades Batch de Compra CAPEX"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "administrativo"
parent_flow: "FLUJO-MAS-ADM-SOL-MAS-CAPEX"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/gestion_masiva_oc_capex.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-053"
applicable_business_rules:
  - "RN-MAS-007"
  - "RN-MAS-008"
  - "RN-MAS-010"
  - "RN-GLO-002"
legacy_reference:
  route: "upMasiCreOcMen"
  permission_db_id: 307
  endpoint: "goToOption()"
target_architecture:
  frontend: "Angular 18+ (Reactive Router / Dynamic Dispatcher)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-054`  
> **Flujo Origen:** `FLUJO-MAS-ADM-SOL-MAS-CAPEX`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-054` (✅ Entregado)
* **Título de la Historia:** Selector y Despacho Operativo de Modalidades Batch de Compra CAPEX (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Certificación y Compras CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Gestor Móvil Telefónica / Gestor Integratel (✅ Entregado)
* **Acción / Necesidad (Quiero):** Seleccionar una modalidad de carga masiva en el selector `#selectOptionCho` y accionar el botón de despacho operativo "IR A OPCION", validando que la opción sea válida y habilitada antes de redirigir a la sub-consola especializada (✅ Entregado)
* **Valor / Beneficio (Para):** Canalizar de forma fluida, segura y reactiva la transición hacia la interfaz de importación por lote correspondiente, evitando errores de navegación o intentos de procesar modalidades restringidas (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ADMINISTRADOR`, `ROLE_GESTOR_PRESUPUESTAL`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:solicitud_oc_capex:menu:dispatch`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "CAPEX"`
* **Comportamiento en Frontend (Angular 18+):** Enrutador reactivo de Angular (`Router.navigate`) condicionado a la sanitización y validación del valor seleccionado en `cboTipoSolicitudMasiva`. Si el valor está vacío o pertenece a opciones restringidas, detiene la navegación y emite notificación toast en pantalla.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint de auditoría de despacho `/api/v1/mas-despliegue/solicitudes-oc-capex/validar-opcion` que valida la disponibilidad operativa de la ruta solicitada y emite token de navegación transitorio con permisos específicos para la sub-consola destino.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La orquestación del despacho en el hub de compras CAPEX previene la navegación arbitraria hacia URLs sin contexto o el acceso indebido a flujos que requieren prerrequisitos específicos. Al centralizar la validación del despacho, el sistema audita la intención del operador antes de abrir las sub-consolas de carga masiva.
* **Paso previo en la operación:** Acceso y autenticación en la consola Hub de Gestión Masiva de Solicitudes OC CAPEX (`HU-MAS-053`).
* **Paso posterior en la operación:** Renderizado de la sub-consola seleccionada: Creación de Solicitudes (`HU-MAS-055`), Edición de Solicitudes (`HU-MAS-056`) o Anulación de Solicitudes (`HU-MAS-057`).
* **Premisas de Estado:** Selección activa de un elemento del catálogo en `cboTipoSolicitudMasiva` distinto de vacío o deshabilitado.
* 🚫 **Fuera de Alcance:**
  * Renderizado del formulario o sub-consola destino (cubierto en `HU-MAS-055`, `HU-MAS-056`, `HU-MAS-057`).
  * Validación de la estructura de las plantillas Excel.
  * Solicitudes en modalidad OPEX.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`cbo`, `btn`, `mdl`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `cboTipoSolicitudMasiva` | Selector Desplegable | **Sí** | Captura la modalidad elegida por el operador (`upMasiOcCre`, `upMasiCreOcEdi`, `upMasiCreOcAnul`). Dispara `selectionChange`. | Sanitiza el valor (`trim`). Actualiza la señal reactiva de selección y habilita `btnIrAOpcion`. | ✅ Entregado |
| `btnIrAOpcion` | Botón de Acción Principal | **Sí** | Ejecuta la rutina de validación y despacho hacia la ruta destino. Dispara `onClick`. | Evalúa el estado del selector; muestra spinner y bloquea nuevos clics durante la redirección. | ✅ Entregado |
| `spnDespachoRuta` | Indicador de Progreso | **No** | Visualiza el estado de transición y enrutamiento hacia la sub-consola. | Activo entre el clic en el botón y la inicialización de la vista destino. | ✅ Entregado |
| `tstAlertaSeleccionRequerida` | Notificación Toast | **No** | Informa al usuario cuando intenta avanzar sin haber seleccionado una opción válida. | Notificación de advertencia emergente con mensaje `MSG-MAS-GMC-003`. | ✅ Entregado |
| `tstNotificacionDespacho` | Notificación Toast | **No** | Informa el redireccionamiento exitoso hacia la sub-consola seleccionada. | Notificación informativa breve (duración 2 segundos). | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-007` | Secuencia Jerárquica Estricta de Firmas Digitales | Prohíbe cualquier intento de despacho hacia procesos de certificación masiva abierta sin respaldo de firmas digitales jerárquicas previas. | Bloqueo de Navegación |
| `RN-MAS-008` | Sincronización Obligatoria entre Edición de OC y Firmas para Certificar | Inhabilita la selección y despacho hacia transacciones de certificación desfasadas de las adendas de edición previas. | Control de Disponibilidad |
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | Garantiza que las rutas de despacho correspondan estrictamente a sub-consolas parametrizadas para inversión CAPEX con producto `5000045046`. | Enrutamiento Presupuestario |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Valida la vigencia de la sesión y pertenencia a roles autorizados antes de autorizar el salto de ruta. | Seguridad / Transición |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Bloqueo:**
  * `MSG-MAS-GMC-003`: `"Debe seleccionar una opción para continuar."`
  * `MSG-MAS-GMC-004`: `"La opción seleccionada no está disponible para generación masiva directa."`
* **Mensaje Informativo:**
  * `MSG-MAS-INF-054`: `"Redirigiendo a la sub-consola de {modalidad}..."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`cboTipoSolicitudMasiva` (Selector Desplegable):**
  * *Función Operativa:* Permite elegir la modalidad masiva de compra CAPEX a procesar.
  * *Valores Admisibles:*
    * `upMasiOcCre`: Creación Masiva de Solicitudes OC.
    * `upMasiCreOcEdi`: Edición Masiva de Solicitudes OC.
    * `upMasiCreOcAnul`: Anulación Masiva de Solicitudes OC.
    * `CERTIFICACION`: Opción bloqueada con estado `disabled`.
  * *Evento / Acción Disparadora:* `selectionChange`.
  * *Validación y Reglas Asociadas:* Al cambiar el valor, evalúa que no sea cadena vacía (`""`).
  * *Feedback Visual:* Actualiza el texto de ayuda inferior indicando el tipo de plantilla requerida en la sub-consola.
* **`btnIrAOpcion` (Botón de Acción):**
  * *Función Operativa:* Ejecuta la función de despacho hacia la ruta hija seleccionada.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Validación y Reglas Asociadas:*
    1. Obtiene el valor seleccionado.
    2. Si es vacío, cancela el avance y despliega toast `MSG-MAS-GMC-003`.
    3. Si es una opción deshabilitada, despliega `MSG-MAS-GMC-004`.
    4. Si es válida, activa `spnDespachoRuta` y ejecuta `router.navigate(['/solicitudes-oc-capex', rutaDestino])`.
  * *Feedback Visual:* Animación de presión, spinner integrado y bloqueo temporal de interacción para evitar dobles clics.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Integrado en la tarjeta central de la consola Hub. Botón destacado en color primario con alineación derecha respecto al selector.
* **Manejo de Estado Reactivo:** Uso de Angular Signals para el binding reactivo del selector y estado del botón (`isNavigating = signal(false)`). Despacho mediante inyección de `Router` de `@angular/router`.
* **Flujo de Interacción:**
  1. El gestor selecciona una opción en `cboTipoSolicitudMasiva`.
  2. Si intenta pulsar `btnIrAOpcion` sin seleccionar, el sistema detiene la acción y muestra el toast de advertencia `MSG-MAS-GMC-003`.
  3. Al seleccionar una opción válida (ej. `upMasiOcCre`), pulsa `btnIrAOpcion`.
  4. El sistema activa el spinner en el botón, emite la notificación informativa `MSG-MAS-INF-054` y transiciona de inmediato a la ruta `/solicitudes-oc-capex/creacion-masiva`.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-054 @smoke @happy_path
Escenario: Despacho exitoso hacia la sub-consola de Creación Masiva de Solicitudes OC
  Dado que el gestor se encuentra en la consola Hub con la opción "CREACION (upMasiOcCre)" seleccionada
  Cuando hace clic en el botón "btnIrAOpcion"
  Entonces el sistema valida que la opción seleccionada es válida y permitida
  Y muestra el indicador de carga "spnDespachoRuta"
  Y redirige al usuario hacia la ruta "/solicitudes-oc-capex/creacion-masiva"

@HU-MAS-054 @happy_path @edition
Escenario: Despacho exitoso hacia la sub-consola de Edición Masiva de Solicitudes OC
  Dado que el gestor se encuentra en la consola Hub con la opción "EDICION (upMasiCreOcEdi)" seleccionada
  Cuando hace clic en el botón "btnIrAOpcion"
  Entonces el sistema valida la opción y redirige hacia la ruta "/solicitudes-oc-capex/edicion-masiva"

@HU-MAS-054 @happy_path @cancellation
Escenario: Despacho exitoso hacia la sub-consola de Anulación Masiva de Solicitudes OC
  Dado que el gestor se encuentra en la consola Hub con la opción "ANULACION (upMasiCreOcAnul)" seleccionada
  Cuando hace clic en el botón "btnIrAOpcion"
  Entonces el sistema valida la opción y redirige hacia la ruta "/solicitudes-oc-capex/anulacion-masiva"

@HU-MAS-054 @negative @validation
Escenario: Bloqueo de despacho por omisión de selección de modalidad
  Dado que el gestor mantiene el selector "cboTipoSolicitudMasiva" en blanco o sin selección
  Cuando hace clic en el botón "btnIrAOpcion"
  Entonces el sistema detiene el avance
  Y emite la alerta oficial "MSG-MAS-GMC-003": "Debe seleccionar una opción para continuar."
  Y mantiene al usuario en la consola Hub sin cambiar de ruta

@HU-MAS-054 @negative @business_rule
Escenario: Bloqueo de avance ante intento de despacho de opción inhabilitada
  Dado que el gestor intenta forzar la selección de la opción inhabilitada "CERTIFICACION"
  Cuando hace clic en el botón "btnIrAOpcion"
  Entonces el sistema rechaza la acción
  Y despliega la alerta oficial "MSG-MAS-GMC-004": "La opción seleccionada no está disponible para generación masiva directa."
```
