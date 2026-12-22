---
id: "HU-FIJ-309"
title: "Inspección de Ficha Técnica Ampliada en Modal DETALLE COTIZACIÓN (4 Secciones / 33 Campos con Datos Extra) en CONSULTA SISEGO"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETCONSULTACOTIZACIONIND"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/cotizacion/sisegos-consultar_cotizacion.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-044"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-FIJ-017"
legacy_reference:
  route: "/getConsultaCotizacionInd"
  permission_db_id: 185
  endpoint: "controllers/cf_cotizacion/C_consulta_cotizacion_individual.php::getDetalleCotizacion"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-309`  
> **Flujo Origen:** `FL-FIJ-RT-GETCONSULTACOTIZACIONIND`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-309` (✅ Entregado)
* **Título de la Historia:** Inspección de Ficha Técnica Ampliada en Modal DETALLE COTIZACIÓN (4 Secciones / 33 Campos con Datos Extra) en CONSULTA SISEGO (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Despliegue Fija — Cotización — Consultar Cotización Sisegos (`CONSULTA SISEGO`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (8 perfiles SSOT del módulo) y Empresa Colaboradora (EECC) (`TERRITORIO_INGENIERIA_CONTRATAS`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Abrir desde el botón de tablero/documento de la columna `ACCIÓN` en `CONSULTA SISEGO` el modal de solo lectura titulado **`DETALLE COTIZACIÓN`** organizado en **4 secciones exactas (33 campos)**: `CENTRAL OTRO OPERADOR` (2), `DATOS SISEGO` (10), `DATOS FORMULARIO COTIZACIÓN` (17) y la sección adicional **`Datos Extra`** (`Distancia Marcada`, `Usa vías metropolitanas`, `Enviado a la bandeja de la contrata`, `Detalles Tipo red de diseño`), con botón **`"Cerrar"`** (✅ Entregado)
* **Valor / Beneficio (Para):** Auditar de manera consolidada todos los atributos técnicos, de diseño y de trazabilidad adicional de cualquier cotización histórica de Sisego sin salir de la bandeja de consulta (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):** Los 8 perfiles TDP y el perfil EECC `TERRITORIO_INGENIERIA_CONTRATAS` del módulo.
* **Contrato de Seguridad OAuth2:**
  * **Scopes Requeridos:** `fija:consulta_sisego:read` (o `fija:admin:soporte`) para TDP y `fija:eecc_consulta_sisego:read` para EECC.
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:tipo_actor` y `custom:eecc_id` (obligatorio cuando `custom:tipo_actor == "EECC"` para impedir inspección de registros de otra contrata).
* **Comportamiento en Frontend (Angular 18+):** `mdlDetalleCotizacionAmpliado` despliega los 33 campos agrupados en 4 paneles de estricta solo lectura y botón `btnCerrarDetalle` (`"Cerrar"`).
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/fija/cotizaciones-sisego/consulta/{codigoCl}/detalle` protegido con `@PreAuthorize` y validación ABAC `custom:eecc_id`. Retorna HTTP `401` (`MSG-FIJ-851`) y HTTP `403` (`MSG-FIJ-852`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** A diferencia del modal `DETALLE COTIZACIÓN` de la bandeja de validación (`HU-FIJ-297`, 3 secciones / 29 campos), en `CONSULTA SISEGO` el modal incorpora una **4ª sección denominada `Datos Extra`** con 4 atributos clave del pre-diseño y enrutamiento (`Distancia Marcada`, `Usa vías metropolitanas`, `Enviado a la bandeja de la contrata`, `Detalles Tipo red de diseño`), totalizando 33 campos de solo lectura. (✅ Entregado)
* **Paso previo en la operación:** El usuario consultó y localizó el Sisego en la grilla de 25 columnas de `CONSULTA SISEGO` (`HU-FIJ-044`). (✅ Entregado)
* **Paso posterior en la operación:** Al pulsar `"Cerrar"`, el modal se cierra conservando intactos los 10 filtros y la paginación de `HU-FIJ-044`. (✅ Entregado)
* **Premisas de Estado:** Disponible para cualquier registro histórico consultado dentro del alcance autorizado del usuario. (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * La consulta general de la grilla (`HU-FIJ-044`), el modal `LOG COTIZACIÓN` (`HU-FIJ-310`) y la descarga `.zip` / simulador `OPTIMAL ROUTE` (`HU-FIJ-311`). (✅ Entregado)

### 2.1 Evidencias Visuales Vinculadas (Corroboradas)

| Evidencia | Archivo Relativo | Alcance Corroborado en Pantalla Real |
|---|---|---|
| Modal `DETALLE COTIZACIÓN` | [Detalle cotización.png](assets/Detalle%20cotizaci%C3%B3n.png) | Corrobora título `DETALLE COTIZACIÓN` y las 3 primeras secciones con sus literales exactos (`CENTRAL OTRO OPERADOR` [2], `DATOS SISEGO` [10, confirmando `TIPO DISEÑO`, `DURACIÓN`, `CLASIFICACIÓN`] y `DATOS FORMULARIO COTIZACIÓN` [17, confirmando `NODO RESPALDO`, `NOMBRE ESTACIÓN / CÓDIGO UNICO`, `TIPO ESTACIÓN`, `METRO TENDIDO AÉREO`, `METRO CANALIZACIÓN`, `CANT. CÁMARAS NUEVAS`, `CANT. APERTURA CÁMARA`, `REQUIERE SEIA`, `REQUIERE APROB. MML MTC`, `REQUIERE APROB. INC.`, `COMENTARIO.:`]), tolerancia a atributos vacíos en estado `PDT COTIZACIÓN` y necesidad de desplazamiento vertical interno para acceder a la 4ª sección `Datos Extra` y al botón `"Cerrar"`. |

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención de prefijos Java/.NET (`lbl`, `btn`, `mdl`, `pnl`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnVerDetalleCotizacion` | Botón de Fila (Col. `ACCIÓN`) | Sí | Acción de consulta de detalle en fila de la grilla (`onClick`). | Consulta los 33 campos por `CÓDIGO` y abre `mdlDetalleCotizacionAmpliado`. | ✅ Entregado |
| `mdlDetalleCotizacionAmpliado` | Ventana Modal Solo Lectura | Sí | Título literal **`DETALLE COTIZACIÓN`** con 4 secciones estructuradas y desplazamiento vertical interno. | Solo lectura; al cerrar preserva filtros y página de `HU-FIJ-044`. | ✅ Entregado |
| `pnlCentralOtroOperador` | Panel Seccional (1 de 4) | Sí | **`CENTRAL OTRO OPERADOR`** (2 campos en 2 columnas). | `lblNodoOtroOperadorFlag` (`NODO OTRO OPERADOR?`, ej. `NO`), `lblNodoOtroOperador` (`NODO OTRO OPERADOR`). | ✅ Entregado |
| `pnlDatosSisego` | Panel Seccional (2 de 4) | Sí | **`DATOS SISEGO`** (10 campos en 3 columnas). | `OPERADOR`, `TIPO DISEÑO`, `TIPO ENLACE` (`TDP - CLIENTE`), `ACCESO CLIENTE` (`AEREO`), `TENDIDO EXTERNO` (`MIXTO`), `DURACIÓN`, `NOMBRE ESTUDIO` (`ESTUDIO FO PRINCIPAL`), `TIPO CLIENTE` (`EDIFICIO MONOCLIENTE`), `CLASIFICACIÓN` (`ESTUDIO ESPECIAL GRIS`), `NOMBRE EBC`. | ✅ Entregado |
| `pnlDatosFormularioCotizacion` | Panel Seccional (3 de 4) | Sí | **`DATOS FORMULARIO COTIZACIÓN`** (17 campos en 2 columnas). | `NODO PRINCIPAL` (`CANT-CANTA`), `NODO RESPALDO`, `FACILIDADES DE RED` (`CANT`), `CANT. CTO`, `NOMBRE ESTACIÓN / CÓDIGO UNICO` (`NO ENCONTRADO`; To-Be: `CÓDIGO ÚNICO`), `TIPO ESTACIÓN` (`MDF`), `METRO TENDIDO AÉREO`, `METRO TENDIDO SUBTERRANEO`, `METRO CANALIZACIÓN`, `CANT. CÁMARAS NUEVAS`, `CANT. POSTES NUEVOS`, `CANT. POSTES APOYO`, `CANT. APERTURA CÁMARA`, `REQUIERE SEIA`, `REQUIERE APROB. MML MTC`, `REQUIERE APROB. INC.`, `COMENTARIO` (As-Is `COMENTARIO.:`). | ✅ Entregado |
| `pnlDatosExtra` | Panel Seccional (4 de 4 — Diferencial) | Sí | **`Datos Extra`** (4 campos adicionales exclusivos de consulta histórica). | `lblDistanciaMarcada` (`Distancia Marcada`), `lblUsaViasMetropolitanas` (`Usa vías metropolitanas`), `lblEnviadoBandejaContrata` (`Enviado a la bandeja de la contrata`), `lblDetallesTipoRedDiseno` (`Detalles Tipo red de diseño`). | ✅ Entregado |
| `btnCerrarDetalle` | Botón de Cierre | Sí | Rotulado **`"Cerrar"`** (`onClick`). | Cierra `mdlDetalleCotizacionAmpliado` sin alterar la tabla padre. | ✅ Entregado |
| `spnCargaDetalle` / `tstNotificacionAlerta` | Spinner y Toast | No | Feedback de carga y aviso ante error de lectura (`MSG-FIJ-856`). | Tolera atributos opcionales vacíos sin fallos de renderizado. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control RBAC e Inmutabilidad de 33 Campos | Exige scope de consulta autorizado y presenta las 4 secciones estrictamente en solo lectura. | Seguridad / Integridad |
| `RN-FIJ-017` | Aislamiento ABAC por Empresa Colaboradora | Impide a un usuario EECC consultar el detalle de códigos `CL` asignados a otra empresa colaboradora (`MSG-FIJ-852`). | Seguridad / ABAC |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Seguridad y Error:**
  * `MSG-FIJ-851`: `"Su sesión ha caducado. Ingrese nuevamente para consultar cotizaciones."`
  * `MSG-FIJ-852`: `"Acceso denegado: No cuenta con autorización para consultar esta cotización de Sisego."`
  * `MSG-FIJ-856`: `"Ocurrió un error al procesar la consulta o descarga solicitada. Intente nuevamente."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** El diseño funcional To-Be describe exhaustivamente cada componente, su función operativa y su interacción; la evidencia visual As-Is de referencia queda vinculada de forma relativa en la Sección 2.1 únicamente para respaldo de contraste de campos.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`mdlDetalleCotizacionAmpliado` (`pnlCentralOtroOperador`, `pnlDatosSisego`, `pnlDatosFormularioCotizacion`, `pnlDatosExtra`, `btnCerrarDetalle`):**
  * *Función Operativa:* Despliega en una ventana modal estructurada las 4 secciones de solo lectura (33 campos) incluyendo `Datos Extra`.
  * *Evento / Acción Disparadora:* `onClick` en `btnVerDetalleCotizacion` abre y carga el detalle; `onClick` en `btnCerrarDetalle` (`"Cerrar"`) cierra el diálogo.
  * *Validación y Reglas Asociadas:* Validación ABAC por `custom:eecc_id` y tolerancia de campos nulos en registros aún en `PDT COTIZACIÓN`.
  * *Feedback Visual al Usuario:* 4 tarjetas seccionales con scroll vertical interno limpio y cierre sin pérdida de estado en la grilla.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Diálogo modal (`MatDialog`) reutilizando el componente de 3 secciones de `HU-FIJ-297` extendido con el bloque `pnlDatosExtra` (4 campos) y botón `"Cerrar"`.
* **Manejo de Estado Reactivo:** Angular Signals para estado de carga (`spnCargaDetalle`) y presentación inmutable.
* **Flujo de Interacción:** El operador pulsa el botón de detalle sobre un código `CL`, inspecciona las 4 secciones incluyendo `Datos Extra` y pulsa `"Cerrar"` retornando a la grilla.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-309 @smoke @happy_path
Escenario: Visualización exitosa de las 4 secciones (33 campos con Datos Extra) en DETALLE COTIZACIÓN
  Dado que un Gestor TDP o usuario EECC visualiza el registro "CL-484223" en "CONSULTA SISEGO"
  Cuando pulsa "btnVerDetalleCotizacion" en la columna "ACCIÓN"
  Entonces se abre "mdlDetalleCotizacionAmpliado" en solo lectura con las 4 secciones ("CENTRAL OTRO OPERADOR", "DATOS SISEGO", "DATOS FORMULARIO COTIZACIÓN" y "Datos Extra")
  Y "Datos Extra" muestra "Distancia Marcada", "Usa vías metropolitanas", "Enviado a la bandeja de la contrata" y "Detalles Tipo red de diseño".

@HU-FIJ-309 @negative @validation
Escenario: Manejo controlado ante fallo de consulta del detalle técnico
  Dado que ocurre una incidencia de comunicación al solicitar el detalle del código "CL-484223"
  Cuando el usuario pulsa "btnVerDetalleCotizacion"
  Entonces el sistema notifica "MSG-FIJ-856" preservando intactos los filtros activos de la grilla.

@HU-FIJ-309 @negative @business_rule
Escenario: Bloqueo de lectura de detalle perteneciente a otra Empresa Colaboradora
  Dado que un usuario EECC intenta consultar el detalle de un código "CL" asignado a otra contrata
  Cuando el backend verifica "custom:eecc_id"
  Entonces rechaza la petición con HTTP 403 Forbidden y retorna "MSG-FIJ-852".

@HU-FIJ-309 @alternative @cancel
Escenario: Cierre del modal DETALLE COTIZACIÓN mediante Cerrar preservando la búsqueda activa
  Dado que el usuario tiene abierto "mdlDetalleCotizacionAmpliado"
  Cuando acciona "btnCerrarDetalle" ("Cerrar")
  Entonces el modal se cierra sin alteraciones manteniendo los 10 filtros y la página vigente de "CONSULTA SISEGO".
```

---

## 🔍 Checklist Poka-Yoke del Borrador Generado

- [x] NO se modificó ni tocó ningún archivo en `05_historias/`.
- [x] La microhistoria representa una única capacidad operativa independiente (INVEST).
- [x] Cero menciones a controladores PHP, métodos físicos o SQL en la narrativa funcional.
- [x] El rol `Como` proviene de los perfiles oficiales SSOT del dominio.
- [x] Se especificó el perfilamiento de seguridad mediante Scopes OAuth2 y atributos ABAC.
- [x] Todos los mensajes fueron verificados contra el catálogo SSOT para evitar duplicidades.
- [x] Evidencias visuales As-Is contrastadas y enlazadas de forma estrictamente relativa en la Sección 2.1; diseño funcional To-Be descrito exhaustivamente.
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`lbl`, `btn`, `mdl`, `pnl`, `spn`, `tst`).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@validation`, `@business_rule` y `@cancel`.
- [x] El flujo origen y la matriz `matriz_fija.csv` quedan sincronizados con `HU-FIJ-309` en estado `Draft`.
