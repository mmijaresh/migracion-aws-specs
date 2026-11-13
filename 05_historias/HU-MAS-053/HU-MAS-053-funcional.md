# HU-MAS-053 -- Especificación Funcional: Consola Hub y Menú Dinámico de Gestión Masiva de Solicitudes de Orden de Compra CAPEX

> **Identificador:** `HU-MAS-053-funcional`  
> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Certificación y Compras CAPEX  
> **Módulo:** Gestión Masiva de Solicitudes OC CAPEX  
> **Flujo Origen:** [`FLUJO-MAS-ADM-SOL-MAS-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/gestion_masiva_oc_capex.md)  
> **Historia Relacionada:** [`HU-MAS-053.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-053/HU-MAS-053.md)  
> **Estado:** Generado  

---

## 1. Identificación y Control del Documento

| Atributo | Detalle |
|---|---|
| **Código de Requerimiento** | `HU-MAS-053` |
| **Nombre Funcional** | Consola Hub y Menú Dinámico de Gestión Masiva de Solicitudes de Orden de Compra CAPEX |
| **Sistema / Aplicativo** | Plan Obra 2.1 / HubLean / Más Despliegue |
| **Épica Principal** | `HL-134` (Mantenimiento de Proyectos y Presupuesto) |
| **Prerrequisito Funcional** | Ninguno (Portal inicial del módulo de solicitudes masivas) |
| **Historias Sucesoras** | `HU-MAS-054` (Despacho), `HU-MAS-055` (Creación), `HU-MAS-056` (Edición), `HU-MAS-057` (Anulación) |
| **Responsable Funcional** | Gestor de Red Móvil Telefónica / Integratel |
| **Fecha de Especificación** | 2026-11-11 |

---

## 2. Resumen Ejecutivo y Objetivos de Negocio

### 2.1 Propósito Operativo
Establecer el punto de entrada unificado, corporativo y seguro para que los equipos de Gestión y Planificación de Red Móvil canalicen la emisión masiva de solicitudes de Orden de Compra (**OC**) bajo la modalidad de inversión de capital (**CAPEX**) en Más Despliegue. Este portal centraliza las tres modalidades de trámite batch autorizadas:
1. **Creación Masiva de OC:** Para obras que cuentan con cotización técnica y económica aprobada y requieren su primera orden de compra contractual.
2. **Edición Masiva de OC (Adendas):** Para obras liquidadas que presentaron variaciones de costo en campo respecto a la orden de compra original.
3. **Anulación Masiva de Posiciones de OC:** Para desestimar o dar de baja requerimientos de compra no ejecutados.

### 2.2 Beneficios de Negocio
1. **Eliminación del Trámite Manual Unitario:** Facilita la generación simultánea de decenas o cientos de solicitudes contractuales hacia GETEC y SAP ERP sin tener que ingresar obra por obra.
2. **Gobernanza y Cumplimiento Normativo:** Mantiene bloqueada permanentemente la opción de certificación directa, asegurando que la certificación financiera solo proceda cuando existan actas digitales suscritas por la jerarquía técnica correspondiente.
3. **Homogeneidad de Procesos:** Todos los gestores de red móvil operan bajo un mismo estándar de navegación, reglas de imputación y validaciones presupuestales.

---

## 3. Actores, Roles y Permisos en la Interfaz (OAuth2 / ABAC)

| Rol de Usuario | Permisos Funcionales | Nivel de Acceso | Condición de Negocio |
|---|---|---|---|
| **Gestor Móvil Telefónica** | Acceder a la consola hub, visualizar modalidades disponibles, seleccionar opción batch y navegar a la sub-consola especializada. | Operativo / Gestión de Compras | Asignado al segmento Más Despliegue con perfil móvil. |
| **Gestor Integratel** | Consultar el menú del hub y despachar cargas masivas de órdenes de compra de contratistas aliados. | Operativo Aliado | Cuenta con permisos asignados para trámite de obras de terceros. |
| **Administrador / Gestor Presupuestal** | Acceso integral a todas las opciones de navegación del hub y supervisión de cargas batch. | Supervisión / Control | Perfil con atribuciones de gobierno financiero. |
| **Usuario sin permisos CAPEX** | Acceso bloqueado. El guard del sistema deniega la carga de la vista y redirige a la pantalla de login. | Sin Acceso | Perfiles operativos de otros dominios o segmentos. |

---

## 4. Diagrama del Flujo de Interacción Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    start_node(["🟢 Inicio: Acceso a Consola Hub"]) --> check_auth{"❓ ¿Sesión y Permisos Válidos?"}
    
    check_auth -- "No (Sin permisos o sesión expirada)" --> alert_denied["🔴 Acceso Denegado: MSG-MAS-GMC-002"]
    alert_denied --> redirect_login["🔒 Redirigir a Pantalla de Inicio de Sesión"]
    redirect_login --> end_denied(["🔴 Fin: Acceso Bloqueado"])
    
    check_auth -- "Sí (Autorizado)" --> render_hub["📋 Desplegar Panel Hub: pnlHubGestionMasivaOc"]
    render_hub --> populate_cbo["🔽 Cargar Modalidades en cboTipoSolicitudMasiva"]
    populate_cbo --> show_disabled["🔒 Opción CERTIFICACION visible como bloqueada (Gobernanza)"]
    show_disabled --> user_action{"❓ ¿Acción del Gestor?"}
    
    user_action -- "Sin seleccionar / Vacío" --> btn_locked["🔒 Botón 'IR A OPCION' deshabilitado"]
    btn_locked --> user_action
    
    user_action -- "Seleccionar Modalidad Habilitada" --> pick_mode["👆 Seleccionar Creación, Edición o Anulación"]
    pick_mode --> unlock_btn["⚡ Habilitar Botón 'IR A OPCION' (btnIrAOpcion)"]
    unlock_btn --> click_go["👆 Clic en 'IR A OPCION'"]
    click_go --> dispatch_route{"❓ ¿Modalidad Seleccionada?"}
    
    dispatch_route -- "CREACION" --> nav_cre["🧭 Despacho a Sub-Consola de Creación Masiva (HU-MAS-055)"]
    dispatch_route -- "EDICION" --> nav_edi["🧭 Despacho a Sub-Consola de Edición Masiva (HU-MAS-056)"]
    dispatch_route -- "ANULACION" --> nav_anu["🧭 Despacho a Sub-Consola de Anulación Masiva (HU-MAS-057)"]
    
    nav_cre --> end_ok(["🔴 Fin: Sub-Consola Especializada Cargada"])
    nav_edi --> end_ok
    nav_anu --> end_ok
```

---

## 5. Especificación Detallada de Componentes de Interfaz de Usuario (UI)

### 5.1 Panel Contenedor Principal (`pnlHubGestionMasivaOc`)
* **Ubicación:** Vista principal en la ruta `/solicitudes-oc-capex/menu`.
* **Diseño:** Tarjeta institucional ejecutiva (`mat-card`) centrada en pantalla con bordes redondeados y sombra de elevación.
* **Componentes de Cabecera:**
  * `lblTituloHub`: Texto principal destacado: *"Gestión Masiva de Solicitudes de Orden de Compra CAPEX"*.
  * `lblDescripcionModulo`: Párrafo explicativo del alcance operativo y el propósito de cada modalidad batch.

### 5.2 Selector Desplegable de Modalidad (`cboTipoSolicitudMasiva`)
* **Tipo de Control:** Select reactivo (`MatSelect` / dropdown estilizado).
* **Opciones Desplegadas:**
  1. `Seleccionar Modalidad...` (Opción por defecto con valor vacío, desactiva el botón de avance).
  2. `CREACION (upMasiOcCre)`: Habilitada. Generación masiva de solicitudes de creación de OC para obras en estado `PDT. OC`.
  3. `EDICION (upMasiCreOcEdi)`: Habilitada. Generación masiva de adendas de edición para obras liquidadas con variaciones de costo.
  4. `ANULACION (upMasiCreOcAnul)`: Habilitada. Generación masiva de solicitudes de baja y anulación de órdenes.
  5. `CERTIFICACION (NO DISPONIBLE POR GOBERNANZA)`: Inhabilitada (`disabled = true`). Acompañada de icono de candado.
* **Tooltip en Certificación:** Al posar el cursor sobre la opción inhabilitada, se despliega la explicación: *"La certificación exige validación técnica en campo y suscripción jerárquica de actas según reglas RN-MAS-007 y RN-MAS-008. No disponible por carga masiva directa."*

### 5.3 Botón de Despacho de Navegación (`btnIrAOpcion`)
* **Etiqueta Visual:** "IR A OPCION" acompañada de un icono de flecha hacia adelante.
* **Comportamiento Reactivo:** Inicialmente deshabilitado (`disabled = true`). Se activa automáticamente en cuanto el usuario selecciona una de las tres modalidades válidas.
* **Acción al Clic:** Despacha la navegación interna de Angular hacia la sub-consola elegida sin recargar la página.

### 5.4 Indicador de Carga Inicial (`spnCargandoMenuHub`)
* **Comportamiento:** Rueda de espera que se visualiza mientras el componente obtiene los privilegios y metadatos del catálogo desde el backend.

---

## 6. Matriz de Comportamiento Dinámico y Validaciones de Entrada

| Control / Elemento UI | Evento | Condición / Validación | Comportamiento y Feedback en Pantalla |
|---|---|---|---|
| Carga de la ruta `/menu` | Inicialización | Token JWT con scope `mas_despliegue:solicitud_oc_capex:menu:read`. | Si es válido, carga el hub; si carece de scope, bloquea con `MSG-MAS-GMC-002` y redirige a login. |
| `cboTipoSolicitudMasiva` | Apertura de lista | Directiva de gobernanza (`RN-MAS-007`, `RN-MAS-008`). | La opción de certificación se renderiza atenuada con candado e impedida de selección. |
| `cboTipoSolicitudMasiva` | Cambio de selección | Valor seleccionado igual a vacío (`""`). | `btnIrAOpcion` se mantiene deshabilitado. |
| `cboTipoSolicitudMasiva` | Cambio de selección | Valor seleccionado válido (`CREACION`, `EDICION`, `ANULACION`). | `btnIrAOpcion` cambia a estado activo con estilo destacado corporativo. |
| `btnIrAOpcion` | Clic | Opción válida activa. | Enruta de forma fluida a la sub-consola seleccionada (`HU-MAS-054`). |

---

## 7. Reglas de Negocio Funcionales y Políticas de Operación

* **`RN-MAS-007` (Gobernanza de Certificación y Firmas Digitales):** La suscripción del Acta de Certificación exige una cadena jerárquica obligatoria (Jefe EECC $\rightarrow$ Supervisor $\rightarrow$ Jefe TDP $\rightarrow$ Gerente TDP). Queda expresamente prohibida la emisión abierta de certificaciones contables en lote sin el respaldo de firmas digitales completas.
* **`RN-MAS-008` (Sincronización entre Edición y Certificación):** Las solicitudes de certificación solo proceden cuando las adendas de variación de costo hayan sido formalizadas y atendidas en SAP ERP. Esta regla sustenta la inhabilitación del ítem de certificación en la consola masiva.
* **`RN-MAS-010` (Clasificación Presupuestaria CAPEX Exclusiva):** Todas las órdenes de compra gestionadas desde este hub corresponden a inversiones de capital (**CAPEX**) imputadas a elementos `PEP 1` y `PEP 2` con el código de producto estándar `5000045046` (`config_id_producto_capex`).
* **`RN-GLO-001` (Auditoría Inmutable):** Todo acceso a la consola, selección de modalidad y despacho de navegación queda registrado en el rastro de auditoría de la sesión de usuario.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** Exige sesión iniciada y verificación del permiso de Gestión Masiva de Orden Compra CAPEX.

---

## 8. Catálogo Oficial de Mensajes del Sistema

| Código de Mensaje | Tipo | Texto Literal Oficial | Contexto de Aparición |
|---|:---:|---|---|
| `MSG-MAS-GMC-001` | Error / Sesión | `"Su sesión ha expirado. Ingrese nuevamente al sistema."` | Intento de interacción con token JWT caducado. |
| `MSG-MAS-GMC-002` | Error / Seguridad | `"Acceso denegado: no cuenta con privilegios para Gestión Masiva de Orden Compra CAPEX."` | Bloqueo por carencia de perfil o scope requerido. |
| `MSG-MAS-GMC-004` | Validación | `"La opción seleccionada no está disponible para generación masiva directa."` | Alerta si se intenta forzar la selección de certificación. |
| `MSG-MAS-CNF-053` | Confirmación | `"¿Está seguro de navegar hacia la sub-consola seleccionada?"` | Diálogo opcional de confirmación antes del despacho. |

---

## 9. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
# language: es
@HU-MAS-053 @funcional @bdd
Característica: Consola Hub y Menú Dinámico de Solicitudes OC CAPEX

  Criterio 1: Carga exitosa de la consola Hub con opciones habilitadas (Happy Path)
    Dado que el gestor de red móvil con perfil autorizado accede a la ruta "/solicitudes-oc-capex/menu"
    Cuando la pantalla completa su inicialización
    Entonces el panel "pnlHubGestionMasivaOc" se despliega en pantalla
    Y el selector "cboTipoSolicitudMasiva" muestra las modalidades de Creación, Edición y Anulación disponibles
    Y el botón "btnIrAOpcion" se encuentra deshabilitado inicialmente

  Criterio 2: Opción de certificación bloqueada por gobernanza
    Dado que el usuario abre el selector desplegable de modalidades
    Cuando inspecciona las opciones del listado
    Entonces la opción "CERTIFICACION" se presenta en estado inactivo ("disabled = true")
    Y exhibe el texto "(NO DISPONIBLE POR GOBERNANZA)" con un tooltip explicativo de firmas jerárquicas

  Criterio 3: Activación del botón de avance ante selección válida
    Dado que el usuario visualiza el selector en su estado inicial
    Cuando selecciona la modalidad "CREACION"
    Entonces el botón "btnIrAOpcion" se habilita de forma reactiva e inmediata

  Criterio 4: Bloqueo de usuario no autorizado
    Dado que un usuario sin privilegios CAPEX intenta cargar la ruta "/solicitudes-oc-capex/menu"
    Cuando el sistema evalúa sus permisos
    Entonces deniega el acceso con la alerta "MSG-MAS-GMC-002"
    Y redirige la navegación a la pantalla de inicio de sesión
```

---

## 10. Matriz de Trazabilidad Funcional

| Código de Requerimiento | Componente UI | Regla de Negocio | Mensaje del Sistema | Escenario BDD |
|---|---|---|---|---|
| `HU-MAS-053-REQ-01` | `pnlHubGestionMasivaOc` | `RN-GLO-002` | `MSG-MAS-GMC-002` | Criterio 1 (Acceso Hub) |
| `HU-MAS-053-REQ-02` | `cboTipoSolicitudMasiva` | Catálogo Canónico | N/A | Criterio 1 (Opciones válidas) |
| `HU-MAS-053-REQ-03` | `cboTipoSolicitudMasiva` (Certificación) | `RN-MAS-007`, `RN-MAS-008` | `MSG-MAS-GMC-004` | Criterio 2 (Bloqueo gobernanza) |
| `HU-MAS-053-REQ-04` | `btnIrAOpcion` | Reactividad de Formulario | N/A | Criterio 3 (Habilitación reactiva) |
| `HU-MAS-053-REQ-05` | `AuthGuard` | `RN-GLO-002`, `RN-MAS-010` | `MSG-MAS-GMC-001` | Criterio 4 (Seguridad y bloqueo) |

