# HU-MAS-054 -- Especificación Funcional: Selector y Despacho Operativo de Modalidades Batch de Compra CAPEX

> **Identificador:** `HU-MAS-054-funcional`  
> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Certificación y Compras CAPEX  
> **Módulo:** Gestión Masiva de Solicitudes OC CAPEX  
> **Flujo Origen:** [`FLUJO-MAS-ADM-SOL-MAS-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/gestion_masiva_oc_capex.md)  
> **Historia Relacionada:** [`HU-MAS-054.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-054/HU-MAS-054.md)  
> **Estado:** Generado  

---

## 1. Identificación y Control del Documento

| Atributo | Detalle |
|---|---|
| **Código de Requerimiento** | `HU-MAS-054` |
| **Nombre Funcional** | Selector y Despacho Operativo de Modalidades Batch de Compra CAPEX |
| **Sistema / Aplicativo** | Plan Obra 2.1 / HubLean / Más Despliegue |
| **Épica Principal** | `HL-134` (Mantenimiento de Proyectos y Presupuesto) |
| **Prerrequisito Funcional** | `HU-MAS-053` (Consola Hub y Menú Dinámico) |
| **Historias Sucesoras** | `HU-MAS-055` (Creación), `HU-MAS-056` (Edición), `HU-MAS-057` (Anulación) |
| **Responsable Funcional** | Gestor de Red Móvil Telefónica / Integratel |
| **Fecha de Especificación** | 2026-11-11 |

---

## 2. Resumen Ejecutivo y Objetivos de Negocio

### 2.1 Propósito Operativo
Garantizar una transición de usuario limpia, reactiva e inequívoca desde la consola Hub hacia las sub-consolas especializadas de importación masiva de compras de capital (**CAPEX**). Este componente evalúa la selección del operador en el menú desplegable, valida que la modalidad requerida se encuentre habilitada operativamente y despacha la navegación sin recargas completas de pantalla.

### 2.2 Beneficios de Negocio
1. **Navegación Intuitiva y Segura:** Evita que el usuario quede desorientado o acceda a pantallas equivocadas mediante una validación estricta previa al enrutamiento.
2. **Bloqueo de Modalidades Incompatibles:** Garantiza en tiempo de ejecución que ninguna solicitud de certificación directa sea despachada de manera masiva, salvaguardando la normativa corporativa de firmas digitales.
3. **Optimización de Tiempos de Carga:** El despacho reactivo mediante el enrutador de Angular preserva la memoria de la aplicación y reduce la latencia de cambio de pantalla a menos de medio segundo.

---

## 3. Actores, Roles y Permisos en la Interfaz (OAuth2 / ABAC)

| Rol de Usuario | Permisos Funcionales | Nivel de Acceso | Condición de Negocio |
|---|---|---|---|
| **Gestor Móvil Telefónica** | Accionar el selector de modalidad, disparar la validación y despachar la navegación a la sub-consola destino. | Operativo / Despacho | Asignado al segmento Más Despliegue con perfil móvil activo. |
| **Gestor Integratel** | Despachar la navegación hacia las modalidades de creación, edición o anulación para obras aliadas. | Operativo Aliado | Cuenta con permisos asignados para trámite de compras en lote. |
| **Administrador / Gestor Presupuestal** | Navegación irrestricta a todas las sub-consolas especializadas del hub. | Supervisión / Control | Perfil con atribuciones de gobierno financiero. |

---

## 4. Diagrama del Flujo de Interacción Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    start_node(["🟢 Inicio: Operador en Selector de Modalidad"]) --> select_value["🔽 Seleccionar Ítem en cboTipoSolicitudMasiva"]
    select_value --> click_dispatch["👆 Clic en Botón 'IR A OPCION' (btnIrAOpcion)"]
    
    click_dispatch --> check_empty{"❓ ¿Valor Seleccionado es Vacío?"}
    check_empty -- "Sí" --> alert_empty["⚠️ Alerta en Pantalla: MSG-MAS-GMC-003 Debe seleccionar una opción"]
    alert_empty --> keep_screen["🔒 Detener avance y mantener foco en selector"]
    keep_screen --> select_value
    
    check_empty -- "No" --> check_disabled{"❓ ¿Opción Seleccionada está Inhabilitada?"}
    check_disabled -- "Sí (Certificación)" --> alert_disabled["🚫 Alerta: MSG-MAS-GMC-004 Opción no disponible por gobernanza"]
    alert_disabled --> keep_screen
    
    check_disabled -- "No (Habilitada)" --> show_spin["⏳ Mostrar indicador de navegación y emitir MSG-MAS-INF-054"]
    show_spin --> evaluate_target{"❓ ¿Cuál es la Modalidad Seleccionada?"}
    
    evaluate_target -- "upMasiOcCre" --> go_creation["🧭 Enrutar a /solicitudes-oc-capex/creacion-masiva"]
    evaluate_target -- "upMasiCreOcEdi" --> go_edition["🧭 Enrutar a /solicitudes-oc-capex/edicion-masiva"]
    evaluate_target -- "upMasiCreOcAnul" --> go_cancellation["🧭 Enrutar a /solicitudes-oc-capex/anulacion-masiva"]
    
    go_creation --> end_creation(["🔴 Fin: Sub-Consola de Creación Cargada (HU-MAS-055)"])
    go_edition --> end_edition(["🔴 Fin: Sub-Consola de Edición Cargada (HU-MAS-056)"])
    go_cancellation --> end_cancellation(["🔴 Fin: Sub-Consola de Anulación Cargada (HU-MAS-057)"])
```

---

## 5. Especificación Detallada de Componentes de Interfaz de Usuario (UI)

### 5.1 Selector Desplegable de Modalidad (`cboTipoSolicitudMasiva`)
* **Comportamiento:** Control desplegable estilizado que puebla las tres modalidades operativas y exhibe la opción bloqueada de certificación.
* **Valores y Rutas Vinculadas:**
  * `upMasiOcCre`: Creación Masiva $\longrightarrow$ `/solicitudes-oc-capex/creacion-masiva`.
  * `upMasiCreOcEdi`: Edición Masiva $\longrightarrow$ `/solicitudes-oc-capex/edicion-masiva`.
  * `upMasiCreOcAnul`: Anulación Masiva $\longrightarrow$ `/solicitudes-oc-capex/anulacion-masiva`.
  * `CERTIFICACION`: Restringida $\longrightarrow$ Sin ruta asignada.

### 5.2 Botón de Acción Principal (`btnIrAOpcion`)
* **Etiqueta:** "IR A OPCION".
* **Estilo Visual:** Botón corporativo en color azul/verde con icono de flecha hacia adelante.
* **Comportamiento:** Bloqueado reactivamente si no se ha seleccionado ninguna opción. Al hacer clic con una opción válida, se desactiva temporalmente para evitar peticiones duplicadas y activa el indicador de transición `spnDespachoRuta`.

### 5.3 Indicador de Transición de Ruta (`spnDespachoRuta`)
* **Comportamiento:** Rueda de espera animada integrada dentro del botón mientras se resuelve la transición de vista y se inicializa la sub-consola destino.

### 5.4 Notificación Toast Informativa (`tstNotificacionDespacho`)
* **Mensaje:** `"Redirigiendo a la sub-consola de {modalidad}..."` (`MSG-MAS-INF-054`).
* **Duración:** Toast azul flotante breve (2 segundos) que acompaña la transición de pantalla.

---

## 6. Matriz de Comportamiento Dinámico y Validaciones de Entrada

| Control / Elemento UI | Evento | Condición / Validación | Comportamiento y Feedback en Pantalla |
|---|---|---|---|
| `cboTipoSolicitudMasiva` | Cambio de selección | Selección de valor vacío (`""`). | `btnIrAOpcion` se mantiene deshabilitado. |
| `cboTipoSolicitudMasiva` | Cambio de selección | Selección de modalidad válida (`CREACION`, `EDICION`, `ANULACION`). | `btnIrAOpcion` se activa de inmediato con feedback de cursor pointer. |
| `btnIrAOpcion` | Clic (Sin selección) | Valor sanitizado es igual a vacío. | Bloquea la navegación y despliega el toast `MSG-MAS-GMC-003`. |
| `btnIrAOpcion` | Clic (Opción bloqueada) | Intento de selección de certificación. | Bloquea el enrutamiento y despliega `MSG-MAS-GMC-004`. |
| `btnIrAOpcion` | Clic (Opción válida) | Modalidad habilitada y sesión activa. | Activa spinner, emite toast `MSG-MAS-INF-054` y transiciona de forma fluida a la sub-consola. |

---

## 7. Reglas de Negocio Funcionales y Políticas de Operación

* **`RN-MAS-007` (Gobernanza de Certificación y Firmas Digitales):** Se prohíbe el despacho hacia cualquier mecanismo de certificación directa por lote. Las certificaciones exigen de forma ineludible la suscripción jerárquica de actas digitales en cuatro niveles (Jefe EECC $\rightarrow$ Supervisor $\rightarrow$ Jefe TDP $\rightarrow$ Gerente TDP).
* **`RN-MAS-008` (Sincronización entre Edición y Certificación):** Inhabilita el despacho hacia transacciones de certificación desarticuladas de las adendas de variación de costo previas.
* **`RN-MAS-010` (Clasificación Presupuestaria CAPEX Exclusiva):** Todas las sub-consolas a las que este despachador redirige operan bajo proyectos de inversión de capital (**CAPEX**) imputados a elementos `PEP 1` y `PEP 2` con producto estándar `5000045046`.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** La transición de ruta valida en el enrutador que el usuario mantenga el token activo y posea los privilegios para la sub-consola destino.

---

## 8. Catálogo Oficial de Mensajes del Sistema

| Código de Mensaje | Tipo | Texto Literal Oficial | Contexto de Aparición |
|---|:---:|---|---|
| `MSG-MAS-GMC-003` | Advertencia | `"Debe seleccionar una opción para continuar."` | Se intenta pulsar "IR A OPCION" sin haber elegido una modalidad válida en el selector. |
| `MSG-MAS-GMC-004` | Error / Bloqueo | `"La opción seleccionada no está disponible para generación masiva directa."` | Intento de forzar la selección de certificación directa. |
| `MSG-MAS-INF-054` | Informativo | `"Redirigiendo a la sub-consola de {modalidad}..."` | Notificación toast breve durante la transición hacia la sub-consola seleccionada. |

---

## 9. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
# language: es
@HU-MAS-054 @funcional @bdd
Característica: Selector y Despacho Operativo de Modalidades Batch de Compra CAPEX

  Criterio 1: Despacho exitoso a Creación Masiva (Happy Path)
    Dado que el gestor se encuentra en la consola Hub con la opción "CREACION" seleccionada
    Cuando hace clic en el botón "btnIrAOpcion"
    Entonces el sistema valida la opción seleccionada
    Y muestra la notificación informativa "MSG-MAS-INF-054" indicando la modalidad "CREACION"
    Y redirige la navegación hacia la sub-consola "/solicitudes-oc-capex/creacion-masiva"

  Criterio 2: Despacho exitoso a Edición Masiva
    Dado que el gestor selecciona la opción "EDICION"
    Cuando hace clic en el botón "btnIrAOpcion"
    Entonces el sistema transiciona la navegación hacia "/solicitudes-oc-capex/edicion-masiva"

  Criterio 3: Despacho exitoso a Anulación Masiva
    Dado que el gestor selecciona la opción "ANULACION"
    Cuando hace clic en el botón "btnIrAOpcion"
    Entonces el sistema transiciona la navegación hacia "/solicitudes-oc-capex/anulacion-masiva"

  Criterio 4: Bloqueo de avance por omisión de selección
    Dado que el selector se encuentra en su estado inicial en blanco
    Cuando el usuario hace clic en "btnIrAOpcion"
    Entonces el sistema bloquea el cambio de pantalla
    Y despliega la alerta "MSG-MAS-GMC-003": "Debe seleccionar una opción para continuar."
    Y mantiene la pantalla en la consola Hub

  Criterio 5: Bloqueo de opción de certificación restringida
    Dado que un usuario intenta enviar la opción "CERTIFICACION"
    Cuando el despachador procesa la solicitud
    Entonces bloquea la navegación con la alerta "MSG-MAS-GMC-004"
    Y no permite el salto a ninguna ruta
```

---

## 10. Matriz de Trazabilidad Funcional

| Código de Requerimiento | Componente UI | Regla de Negocio | Mensaje del Sistema | Escenario BDD |
|---|---|---|---|---|
| `HU-MAS-054-REQ-01` | `cboTipoSolicitudMasiva` | `RN-MAS-010` | N/A | Criterio 1, 2, 3 (Selección modalidad) |
| `HU-MAS-054-REQ-02` | `btnIrAOpcion` | Validación Cliente | `MSG-MAS-GMC-003` | Criterio 4 (Bloqueo selección vacía) |
| `HU-MAS-054-REQ-03` | `btnIrAOpcion` (Certificación) | `RN-MAS-007`, `RN-MAS-008` | `MSG-MAS-GMC-004` | Criterio 5 (Bloqueo gobernanza) |
| `HU-MAS-054-REQ-04` | `spnDespachoRuta` | Experiencia UI | `MSG-MAS-INF-054` | Criterio 1 (Feedback navegación) |
| `HU-MAS-054-REQ-05` | Enrutador Angular | `RN-GLO-002` | N/A | Criterio 1, 2, 3 (Transición de ruta) |

