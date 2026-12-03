---
id: "HU-MAS-077"
title: "Búsqueda Reactiva y Verificación de Disponibilidad Operativa de Elementos PEP"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-PEP-DISPONIBLES"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/pep_disponibles.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-076"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-013"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "mPepOrigen"
  permission_db_id: 319
  endpoint: "/ajaxPepOrigenBusqueda"
target_architecture:
  frontend: "Angular 18+ (Autocomplete / Reactive Debounce Search Component)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Low"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-077`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-PEP-DISPONIBLES`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-077` (✅ Entregado)
* **Título de la Historia:** Búsqueda Reactiva y Verificación de Disponibilidad Operativa de Elementos PEP (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Gestor Integratel (Despliegue) / Analista GETEC (Finanzas) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Realizar búsquedas asíncronas en tiempo real mediante un cuadro de texto reactivo con autocompletado y debounce por código PEP 1 o PEP 2, verificando al instante la existencia, vigencia operativa y saldo temporal remanente del elemento consultado (✅ Entregado)
* **Valor / Beneficio (Para):** Agilizar la localización y validación inmediata de elementos PEP durante la planificación operativa o asignación de fondos a bolsas presupuestales, evitando consultas manuales masivas y previniendo errores de tipeo o selección de elementos bloqueados (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_GESTOR_INTEGRATEL`, `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_GESTOR_MOVIL`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:pep_origen:read`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "CAPEX"`
* **Comportamiento en Frontend (Angular 18+):** Control reactivo `txtBuscadorPepOrigen` con operador `debounceTime(300)` y `distinctUntilChanged()`. Panel flotante de autocompletado (`MatAutocomplete`) con tarjetas de resumen de saldo y badges semánticos.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/presupuesto/pep-origen/buscar` (GET/POST) protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:pep_origen:read')")`. Ejecuta búsqueda indexada por coincidencia sobre `pep1` en `sap_detalle`, limitando a los primeros 20 resultados más relevantes. Responde HTTP 200 con array estructurado o HTTP 404 si no existen coincidencias.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En la operativa diaria de Más Despliegue, antes de crear una bolsa de inversión o reasignar un elemento PEP en quiebres presupuestales, el analista financiero necesita una herramienta de búsqueda rápida y validación en caliente para verificar si un código WBS específico está liberado y cuenta con saldo suficiente en SAP PS.
* **Paso previo en la operación:** Acceso a la consola de PEPs disponibles (`HU-MAS-076`).
* **Paso posterior en la operación:** Selección del elemento PEP para su asignación a Bolsa PEP (`HU-MAS-050`) o reasignación en Quiebres CAPEX (`HU-MAS-038`).
* **Premisas de Estado:** Elementos PEP sincronizados en base de datos.
* 🚫 **Fuera de Alcance:**
  * Navegación por grilla general paginada (atendido en `HU-MAS-076`).
  * Creación o alteración de datos de elementos PEP en SAP.
  * Presupuestos de gasto operativo OPEX.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`txt`, `btn`, `lbl`, `spn`, `tst`, `bdg`, `pnl`, `crd`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `txtBuscadorPepOrigen` | Cuadro de Búsqueda Reactiva (MatInput / Autocomplete) | **Sí** | Captura la cadena de búsqueda del código PEP. Dispara `input`, `blur`. | Reactivo con debounce de 300 ms; insensible a mayúsculas/minúsculas; longitud mínima 3 caracteres. | ✅ Entregado |
| `btnBuscarPepOrigen` | Botón de Acción | **No** | Dispara manualmente la búsqueda forzada sin esperar debounce. Dispara `onClick`. | Activa spinner de búsqueda y despliega resultados. | ✅ Entregado |
| `btnLimpiarBusquedaPep` | Botón de Descarte | **No** | Limpia el cuadro de texto y cierra el panel de resultados. Dispara `onClick`. | Restablece el buscador y oculta tarjetas de feedback. | ✅ Entregado |
| `pnlResultadosBusquedaPep` | Panel Desplegable (MatAutocomplete) | **Sí** | Despliega la lista de coincidencias encontradas. Dispara `optionSelected`. | Lista flotante con tarjetas individuales por cada PEP coincidente. | ✅ Entregado |
| `crdItemPepResultado` | Tarjeta de Resumen en Lista | **No** | Muestra el detalle del PEP: Código, Origen, Saldo Temporal y Situación. | Resaltado al pasar el cursor; seleccionable mediante clic o teclado. | ✅ Entregado |
| `lblResultadoPep1` | Etiqueta en Tarjeta | **Sí** | Código PEP 1 del resultado. | Formato destacado monospace. | ✅ Entregado |
| `lblResultadoMontoTemporal`| Etiqueta Monetaria en Tarjeta | **Sí** | Saldo temporal disponible en SAP. | Formato moneda `S/ #,##0.00`. | ✅ Entregado |
| `bdgDisponibilidadSaldo` | Badge Semántico en Tarjeta | **Sí** | Informa aptitud presupuestal (`DISPONIBLE` verde, `AGOTADO` rojo). | Verde si saldo $> 0$; rojo si saldo $\le 0$. | ✅ Entregado |
| `bdgSituacionResultado` | Badge Semántico en Tarjeta | **Sí** | Situación operativa reportada por SAP. | Verde (`LIBERADO`), rojo (`BLOQUEADO`), gris (`CERRADO`). | ✅ Entregado |
| `spnBuscandoPep` | Indicador de Progreso | **No** | Muestra animación de búsqueda asíncrona dentro del input. | Icono giratorio a la derecha del campo mientras la petición HTTP está activa. | ✅ Entregado |
| `lblMensajeSinResultados` | Etiqueta Informativa en Panel | **No** | Informa cuando no se encontraron coincidencias para la cadena digitada. | Texto en gris con mensaje `MSG-MAS-ERR-077`. | ✅ Entregado |
| `tstNotificacionBusquedaPep`| Notificación Toast | **No** | Provee feedback temporal en pantalla tras la selección. | Despliegue temporal de éxito con texto `MSG-MAS-SUC-077`. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La búsqueda de elementos PEP aplica con exclusividad a estructuras de inversión CAPEX. | Clasificación Presupuestaria |
| `RN-MAS-013` | Gobernanza de Bolsas Presupuestales y Aptitud de PEP | Para que un elemento PEP sea apto para su vinculación presupuestal, debe cumplir concurrentemente: $\text{Situación} == \text{'LIBERADO'}$ y $\text{Monto Temporal} > 0$. Los elementos bloqueados o cerrados se exhiben como no seleccionables para nuevas obras. | Control Financiero Bloqueante |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal en Tiempo Real | La búsqueda asíncrona audita en tiempo real los saldos temporales de SAP PS para garantizar que las bolsas se constituyan con fondos reales. | Consistencia Transaccional |
| `RN-GLO-001` | Auditoría Inmutable | Las consultas específicas registran timestamp y usuario ejecutor en la trazabilidad de auditoría. | Auditoría y Trazabilidad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y posesión del scope `mas_despliegue:presupuesto:pep_origen:read`. | Seguridad y Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-077`  
  *Texto oficial:* `"Búsqueda de PEP completada. Elemento {pep1} disponible con saldo temporal de S/ {monto_temporal}."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-POR-001`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-MAS-ERR-077`: `"El código de elemento PEP ingresado no existe en los registros de SAP WBS o se encuentra inactivo."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`txtBuscadorPepOrigen` (Campo de Búsqueda Reactiva):**
  * *Función Operativa:* Entrada de texto inteligente que escucha eventos de teclado en tiempo real.
  * *Comportamiento Reactivo:* Al ingresar 3 o más caracteres, espera 300 ms sin nuevas pulsaciones antes de disparar la consulta HTTP al backend Genesis.
  * *Feedback Visual:* Muestra `spnBuscandoPep` integrado a la derecha del input durante la búsqueda.
* **`pnlResultadosBusquedaPep` (Panel de Autocompletado):**
  * *Función Operativa:* Despliega un menú emergente anclado bajo el input con hasta 20 tarjetas de resultado.
  * *Feedback Visual:* Tarjetas enriquecidas con código PEP, saldo disponible en color destacado y badges de situación operativa.
* **`crdItemPepResultado` (Tarjeta de Resultado):**
  * *Función Operativa:* Permite al operador visualizar la aptitud técnica del PEP sin necesidad de navegar por toda la grilla.
  * *Evento / Acción Disparadora:* Clic o tecla `Enter` sobre la opción seleccionada.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Barra superior de búsqueda destacada dentro de la consola de PEPs disponibles (`HU-MAS-076`), con soporte para selección rápida y propagación de filtros hacia la grilla principal.
* **Manejo de Estado Reactivo:** Implementado mediante RxJS (`Subject`, `debounceTime`, `distinctUntilChanged`, `switchMap`) y Signals en Angular 18+.
* **Flujo de Interacción:**
  1. El operador se posiciona en el cuadro `txtBuscadorPepOrigen`.
  2. Digita una secuencia de caracteres (ej. `P-2026`).
  3. Tras 300 ms de inactividad, se activa `spnBuscandoPep` y se envía la petición al backend.
  4. El panel `pnlResultadosBusquedaPep` se despliega mostrando las coincidencias.
  5. El usuario selecciona un PEP de la lista.
  6. El sistema emite la notificación `MSG-MAS-SUC-077`, fija el valor seleccionado y filtra automáticamente la grilla principal de la consola (`HU-MAS-076`) para exhibir el detalle completo del elemento WBS.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-077 @smoke @happy_path
Escenario: Búsqueda reactiva exitosa de elemento PEP por código WBS
  Dado que el operador con rol "ROLE_GESTOR_INTEGRATEL" y scope "mas_despliegue:presupuesto:pep_origen:read" está autenticado
  Cuando digita "P-2026-001" en el campo "txtBuscadorPepOrigen"
  Entonces el sistema espera 300 ms de inactividad
  Y activa el spinner "spnBuscandoPep" mientras consulta al backend Genesis
  Y despliega el panel "pnlResultadosBusquedaPep" con las coincidencias encontradas
  Y muestra la tarjeta "crdItemPepResultado" con el código "P-2026-001", saldo temporal y situación "LIBERADO"

@HU-MAS-077 @happy_path @selection
Escenario: Selección de PEP coincidente y actualización contextual
  Dado que el panel de autocompletado muestra el PEP "P-2026-001-01" en estado LIBERADO con saldo disponible
  Cuando el operador hace clic en dicha opción
  Entonces el sistema cierra el panel de autocompletado
  Y propaga el filtro a la grilla principal de la consola
  Y emite la notificación toast "MSG-MAS-SUC-077" informando la disponibilidad del PEP

@HU-MAS-077 @negative @not_found
Escenario: Búsqueda sin coincidencias en SAP WBS
  Dado que el operador ingresa un código inexistente "P-9999-INEXISTENTE"
  Cuando transcurre el tiempo de debounce
  Entonces el sistema responde HTTP 404 Not Found
  Y el panel de autocompletado muestra la etiqueta informativa "lblMensajeSinResultados" con el texto oficial "MSG-MAS-ERR-077"

@HU-MAS-077 @alternative @clear
Escenario: Limpieza del campo de búsqueda reactiva
  Dado que el usuario tiene ingresada una cadena de texto en el buscador y el panel de resultados visible
  Cuando hace clic en el botón "btnLimpiarBusquedaPep" o borra el texto
  Entonces el cuadro de texto se vacía
  Y el panel de resultados se cierra inmediatamente
  Y la grilla principal restaura la vista sin filtros
```
