---
id: "HU-MAS-029"
title: "Bandeja de Consulta y Filtrado Multicriterio de Solicitudes de OC OPEX con Imputación Contable y Gobernanza B2B"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: "mas_despliegue"
bounded_context: "atencion_orden_compra"
parent_flow: "FLUJO-MAS-ADM-OC-OPEX"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-016"
  - "HU-MAS-012"
successor_stories:
  - "HU-MAS-030"
  - "HU-MAS-031"
  - "HU-MAS-032"
  - "HU-MAS-033"
  - "HU-MAS-034"
  - "HU-MAS-035"
applicable_business_rules:
  - "RN-MAS-024"
  - "RN-MAS-003"
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-GLO-003"
legacy_reference:
  route: "mCreacionOCItemplan"
  permission_db_id: 283
  endpoint: "/filtrarTablaCOCItemPlan"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-029`  
> **Flujo Origen:** `FLUJO-MAS-ADM-OC-OPEX` (Capacidad 1)  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-029` (✅ Entregado)
* **Título de la Historia:** Bandeja de Consulta y Filtrado Multicriterio de Solicitudes de OC OPEX con Imputación Contable y Gobernanza B2B (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (+Despliegue) - Consola de Gestión de Órdenes de Compra OPEX (`C_itemplan_creacion_oc` / `mCreacionOCItemplan` / `/filtrarTablaCOCItemPlan`) (✅ Entregado)
* **Módulo Funcional:** Módulo Administrativo / Certificación / Bandeja Orden Compra OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Despliegue, Administrador de OC o Analista de Gestión Económica (`ROLE_GESTOR_DESPLIEGUE`, `ROLE_ADMIN_OC`, `ROLE_GETEC`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder a una consola unificada de supervisión con filtros relacionales (Estado de solicitud, Promotores con gobernanza B2B, Gerencia, Código de Solicitud y Código Itemplan), ejecutar búsquedas dinámicas y visualizar la grilla paginada de solicitudes de Orden de Compra OPEX con su combinatoria contable cuatridimensional (`Línea OPEX`, `CECO - Centro de Costos`, `Cuenta Contable` y `Área Funcional`), estado de tramitación e indicadores de acción transaccional contextuales. (✅ Entregado)
* **Valor / Beneficio (Para):** Monitorear y auditar de forma integral el parque de órdenes de compra financiadas bajo gasto operativo corriente en Más Despliegue, garantizando la consistencia financiera de la imputación contable (`RN-MAS-024`), la segregación estricta de cuentas corporativas B2B (`RN-GLO-003`) y la rápida identificación de solicitudes pendientes de atención individual, edición, certificación, anulación o desvío a quiebres presupuestales. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  - `ROLE_GESTOR_DESPLIEGUE` (Gestor de Proyectos de Despliegue Móvil)
  - `ROLE_ADMIN_OC` (Administrador de Órdenes de Compra y Certificación)
  - `ROLE_GETEC` (Analista de Gestión Económica y Finanzas)
* **Contrato de Seguridad OAuth2:**
  - **Scope Requerido:** `mas_despliegue:orden_compra_opex:read`
  - **Claims / Atributos Evaluados (ABAC):**
    - `custom:dominio == "mas_despliegue"`
    - `custom:tipo_presupuesto == "OPEX"`
    - `custom:b2b_access in ["ALL_EXCEPT_B2B", "ONLY_B2B", "UNRESTRICTED"]`
* **Comportamiento en Frontend (Angular 18+):**
  - La ruta `/mas-despliegue/administrativo/bandeja-oc-opex` está protegida por `canActivate: [PermissionGuard]` verificando el scope `mas_despliegue:orden_compra_opex:read`.
  - El selector `cboPromotores` adapta reactivamente sus opciones según el claim `custom:b2b_access`:
    * Si el usuario posee `ONLY_B2B`, el combo se fija automáticamente en el promotor B2B y queda inhabilitado para cambio.
    * Si posee `ALL_EXCEPT_B2B`, el promotor B2B es excluido de la lista desplegable.
* **Comportamiento en Backend (Spring Boot 3 / Genesis):**
  - Endpoint `/api/v1/mas-despliegue/orden-compra/opex/consultar` protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra_opex:read')")`.
  - La consulta JPA inyecta automáticamente predicados de filtrado basados en el token JWT para salvaguardar la segregación de promotores (`RN-GLO-003`) y une la combinatoria contable activa (`RN-MAS-024`).

---

## 2. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Autenticación y Contexto de Seguridad"]
        start_node(["🟢 Inicio: Acceso a /mCreacionOCItemplan"]) --> check_auth{"❓ ¿Sesión Activa y Permiso 283?"}
        check_auth -- "No" --> err_403["🔴 403 Forbidden / Redirigir a Login"]
        check_auth -- "Sí" --> eval_b2b{"❓ Evaluar Claim custom:b2b_access"}
        eval_b2b -- "ONLY_B2B" --> lock_b2b["🔒 Bloquear cboPromotores en Promotor B2B"]
        eval_b2b -- "ALL_EXCEPT_B2B" --> exclude_b2b["🚫 Excluir Promotor B2B de cboPromotores"]
        eval_b2b -- "UNRESTRICTED" --> open_b2b["🔓 Cargar Catálogo Completo de Promotores"]
        lock_b2b --> render_view["📋 Renderizar Consola de Consulta OPEX"]
        exclude_b2b --> render_view
        open_b2b --> render_view
    end

    subgraph S2 ["2. Configuración de Parámetros de Búsqueda"]
        render_view --> set_filters["📝 Operador configura filtros: cboEstado, cboGerencia, txtCodigoSolicitud, txtItemplan"]
        set_filters --> click_search["👆 Clic en btnConsultar"]
        click_search --> show_spn["⏳ Activar spnCargandoBandeja"]
    end

    subgraph S3 ["3. Consulta e Imputación Contable en Grilla"]
        show_spn --> fetch_data["⚙️ Invocar POST a Backend con Filtros"]
        fetch_data --> render_table["📊 Renderizar tblSolicitudesOcOpex con combinatoria contable"]
        render_table --> apply_badges["🏷️ Asignar Badges: bdgEstadoSolicitud y bdgTipoTransaccion"]
        apply_badges --> enable_actions["🔘 Habilitar botones de acción según tupla (estado, tipo_solicitud)"]
        enable_actions --> end_node(["🔴 Fin: Bandeja OPEX Lista para Interacción"])
    end
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 3.1 Controles de Cabecera y Filtros
* **`lblTituloBandejaOpex`:**
  - **Tipo / Control:** Etiqueta tipográfica (`H1` / `H2`).
  - **Función Operativa:** Muestra el título principal: *"Bandeja de Gestión de Órdenes de Compra OPEX"*, destacando el badge temático `bdgTipoPresupuesto` con el valor `OPEX`.
* **`pnlFiltrosOpex`:**
  - **Tipo / Control:** Panel contenedor colapsable (`MatExpansionPanel` o `Card`).
  - **Función Operativa:** Agrupa todos los controles de filtrado relacional.
* **`cboEstado`:**
  - **Tipo / Control:** Selector desplegable (`MatSelect` / Select2).
  - **Opciones:** `Todos` (vacío), `1: PENDIENTE`, `2: ATENDIDO`, `3: CANCELADO`, `4: EN ESPERA DE EDICION`, `5: EN ESPERA DE ACTA`.
* **`cboPromotores`:**
  - **Tipo / Control:** Selector múltiple (`MatSelect multiple`).
  - **Comportamiento Reactivo:** Gobernado por `RN-GLO-003`. Si el usuario posee perfil exclusivo B2B, aparece preseleccionado y bloqueado; si no posee acceso a B2B, dicho promotor no aparece en las opciones.
* **`cboGerencia`:**
  - **Tipo / Control:** Selector desplegable (`MatSelect`).
  - **Función:** Filtra por gerencia responsable de la obra.
* **`txtCodigoSolicitud`:**
  - **Tipo / Control:** Cuadro de texto alfanumérico (`MatInput`).
  - **Formato:** Correlativo anual `YYYY-MM-XXXXX` (longitud máxima: 15 caracteres).
* **`txtItemplan`:**
  - **Tipo / Control:** Cuadro de texto alfanumérico (`MatInput`).
  - **Formato:** Código de obra estándar de 13 a 16 caracteres (ej. `26-4220000002`).
* **`btnConsultar`:**
  - **Tipo / Control:** Botón de acción primario con icono de búsqueda (`btn btn-primary`).
  - **Disparador:** Clic de usuario o tecla Enter en campos de texto; invoca el servicio de consulta reactivo.
* **`btnLimpiarFiltros`:**
  - **Tipo / Control:** Botón de acción secundario (`btn btn-outline-secondary`).
  - **Función:** Restablece todos los filtros a sus valores predeterminados y refresca la bandeja.
* **`spnCargandoBandeja`:**
  - **Tipo / Control:** Rueda de carga / Spinner overlay (`MatProgressSpinner`).

### 3.2 Grilla Principal de Solicitudes OPEX (`tblSolicitudesOcOpex`)
* **`tblSolicitudesOcOpex`:**
  - **Tipo / Control:** Grilla de datos paginada y ordenable (`MatTable` con `MatPaginator` y `MatSort`).
  - **Columnas de la Grilla:**
    1. `lblColAcciones`: Columna de botones de acción contextuales según estado y tipología:
       - `icnVerDetalleSolicitud` (Lupa): Despliega modal de detalle de obra y POs (`HU-MAS-030`).
       - `icnDescargarActaPdf` (Icono PDF): Disponible para consultar/descargar acta firmada (`HU-MAS-031`).
       - `icnValidarEdicion` (Check verde): Disponible para solicitudes de edición en estado `PENDIENTE` (`HU-MAS-032`).
       - `icnCertificarSolicitud` (Billete/Moneda): Disponible para solicitudes de certificación en estado `PENDIENTE` con actas suscritas (`HU-MAS-033`).
       - `icnAnularPosicionOc` (Maletín): Disponible para solicitudes de anulación de posición en estado `PENDIENTE` (`HU-MAS-034`).
       - `icnSuspenderQuiebre` (Cruz roja): Disponible para derivar a quiebres presupuestales (`HU-MAS-035`).
       - `icnVerEvidenciasAws` (Icono Carpeta/Nube): Abre el modal de fotos en S3 (`HU-MAS-036`).
    2. `lblColSolicitud`: Código unívoco de solicitud (`codigo_solicitud`).
    3. `lblColFechaCreacion`: Marca temporal de registro (`fecha_creacion`).
    4. `lblColItemplan`: Código de Itemplan vinculado.
    5. `lblColTransaccion`: Badge de tipología: `CREACION OC`, `EDICION OC`, `CERTIFICACION OC`, `ANULACION POS. OC`.
    6. `lblColEstado`: Badge semántico: `PENDIENTE`, `ATENDIDO`, `CANCELADO`, `EN ESPERA DE EDICION`, `EN ESPERA DE ACTA`.
    7. `lblColGerencia`: Gerencia responsable.
    8. `lblColPromotor`: Nombre del promotor asignado.
    9. `lblColProyecto`: Proyecto macro.
    10. `lblColSubproyecto`: Subproyecto específico.
    11. `lblColEECC`: Contratista adjudicada.
    12. `lblColCesta`: Código de cesta SAP.
    13. `lblColOc`: Número de Orden de Compra oficial de SAP.
    14. `lblColImporte`: Monto acumulado de mano de obra (`S/`).
    15. `lblColLineaOpex`: Nombre de la Línea OPEX presupuestal (`RN-MAS-024`).
    16. `lblColCeco`: Código del Centro de Costos contable asignado.
    17. `lblColCuenta`: Código de Cuenta Contable para imputación financiera.
    18. `lblColAreaFuncional`: Código de Área Funcional contable (AF).
    19. `lblColIdProducto`: Código de producto de telecomunicaciones homologado.
    20. `lblColNroCert`: Código oficial de certificación contable.
    21. `lblColGestor`: Nombre del gestor responsable.
    22. `lblColUsuarioValidador`: Usuario que resolvió la última transacción.
    23. `lblColFechaValidacion`: Marca temporal de la resolución.

---

## 4. Matriz de Mensajes y Excepciones de Negocio (SSOT)

| Código de Mensaje | Evento Disparador | Componente / Ubicación | Tipo | Texto Literal del Mensaje |
|---|---|---|---|---|
| `MSG-MAS-OPE-001` | Sesión inactiva o token expirado | `tstNotificacion` | Seguridad | "Su sesión ha terminado. Refresque la pantalla y vuelva a iniciar sesión." |
| `MSG-MAS-ADM-011` | Búsqueda sin registros coincidentes | `tblSolicitudesOcOpex` | Información | "No se encontraron solicitudes de Orden de Compra para los criterios ingresados." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-024` (Consistencia Contable de la Combinatoria OPEX):** Toda solicitud de compra bajo gasto corriente debe contar obligatoriamente con una correlación válida y activa entre sus cuatro dimensiones financieras: `Línea OPEX`, `CECO (Centro de Costos)`, `Cuenta Contable` y `Área Funcional`. Solicitudes con combinatorias inactivas o no homologadas son bloqueadas antes de emitirse hacia SAP.
* **`RN-MAS-003` (Identificador Único y Trazabilidad de Solicitud de OC):** Toda solicitud cuenta con código correlativo único anual (`YYYY-MM-XXXXX`) y relaciona un único Itemplan base.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda consulta y visualización audita los accesos de usuario a la información presupuestal y contractual.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** La bandeja refleja el estado en tiempo real para impedir colisiones transaccionales.
* **`RN-GLO-003` (Gobernanza de Acceso RBAC para Promotores B2B):**
  - Usuarios con privilegio `VIEW_ONLY_B2B` únicamente visualizan solicitudes asociadas al promotor B2B.
  - Usuarios con privilegio `VIEW_ALL_DATA_EXCEPT_B2B` tienen bloqueada la visibilidad de registros B2B.

---

## 6. Escenarios de Aceptación BDD (Gherkin Formato Oficial)

### Escenario 1: Consulta General Conforme con Combinatoria Contable OPEX (Happy Path)
* **Dado que** el Gestor de Despliegue con scope `mas_despliegue:orden_compra_opex:read` accede a la bandeja `/mCreacionOCItemplan`,
* **Cuando** selecciona el estado `"PENDIENTE"` y pulsa `btnConsultar`,
* **Entonces** el sistema despliega en `tblSolicitudesOcOpex` las solicitudes coincidentes con sus atributos completos,
* **Y** exhibe en cada fila las columnas de Línea OPEX, CECO, Cuenta Contable y Área Funcional (`RN-MAS-024`),
* **Y** habilita en cada fila los botones de acción contextuales correspondientes a su estado y tipo de solicitud.

### Escenario 2: Restricción de Visibilidad por Rol B2B Exclusivo
* **Dado que** el usuario autenticado cuenta con el claim `custom:b2b_access == "ONLY_B2B"`,
* **Cuando** se carga la bandeja `/mCreacionOCItemplan`,
* **Entonces** el control `cboPromotores` se fija de forma bloqueada en el promotor B2B,
* **Y** la grilla muestra exclusivamente solicitudes pertenecientes a dicho promotor, inhibiendo cualquier acceso a obras no B2B (`RN-GLO-003`).

### Escenario 3: Exclusión de Promotor B2B para Usuarios Corporativos Estándar
* **Dado que** el usuario autenticado cuenta con el claim `custom:b2b_access == "ALL_EXCEPT_B2B"`,
* **Cuando** despliega el selector `cboPromotores`,
* **Entonces** la opción del promotor B2B no está presente en la lista,
* **Y** ninguna solicitud vinculada a dicho promotor es devuelta en las consultas a base de datos.

### Escenario 4: Búsqueda Específica por Código de Solicitud o Itemplan
* **Dado que** el operador ingresa un código de Itemplan `"26-4220000002"` en `txtItemplan`,
* **Cuando** pulsa `btnConsultar`,
* **Entonces** la grilla filtra de inmediato desplegando la solicitud asociada a dicha obra, mostrando su número de OC, Cesta y combinatoria contable asignada.

---

## 7. Checklist de Calidad Docs-as-Code

- [x] Cumple con el estándar **IEEE 29148** y principio **INVEST** (capacidad nuclear de consulta y filtrado OPEX).
- [x] Controles UI nombrados bajo nomenclatura estándar Java/.NET (`lbl...`, `pnl...`, `cbo...`, `txt...`, `btn...`, `tbl...`, `spn...`, `bdg...`).
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] Seguridad desacoplada mediante Scope OAuth2 (`mas_despliegue:orden_compra_opex:read`) y claims ABAC de gobernanza B2B (`RN-GLO-003`).
- [x] Imputación contable cuatridimensional explícita (`RN-MAS-024`: Línea OPEX, CECO, Cuenta, Área Funcional).
- [x] Catálogo de mensajes de negocio (`MSG-MAS-OPE-001`, `MSG-MAS-ADM-011`).
- [x] Trazabilidad estricta con el flujo origen (`FLUJO-MAS-ADM-OC-OPEX`).
- [x] CERO modificaciones en `05_historias/` (aislamiento garantizado).
