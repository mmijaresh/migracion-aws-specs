---
id: "HU-FIJ-296"
title: "Visualización de Parámetros Técnicos de Trama Web Smart en Modal DATA COTIZACIÓN"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-GETCOTIZACIONPINSISEGO"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/planta_interna/cotizacion_pin_sisego.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-295"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-013"
  - "RN-FIJ-017"
status: "Validado_Funcional"
priority: "High"
technical_stack:
  frontend: "Angular 18+ (MatDialog / Signals)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Apache Kafka (AWS MSK)"
last_updated: "2026-12-16"
---

# HU-FIJ-296 — Visualización de Parámetros Técnicos de Trama Web Smart en Modal `DATA COTIZACIÓN`

> **Estado:** `Validado_Funcional`  
> **Dominio:** `fija` (Planta Interna — PIN) | **Épica:** `HL-133`  
> **Flujo Origen:** [`FL-FIJ-RT-GETCOTIZACIONPINSISEGO`](../../02_contexto/flujos/fija/despliegue_fija/planta_interna/cotizacion_pin_sisego.md)  
> **Prerrequisito:** [`HU-FIJ-295`](../HU-FIJ-295/HU-FIJ-295.md)  
> **Documentos Relacionados:** [HU-FIJ-296-funcional.md](HU-FIJ-296-funcional.md) | [HU-FIJ-296-tecnica.md](HU-FIJ-296-tecnica.md) | [Visor Funcional HTML](HU-FIJ-296-funcional.html) | [Visor Técnico HTML](HU-FIJ-296-tecnica.html)

---

## Sección 1: Historia de Usuario

| Atributo | Detalle |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-296` |
| **Módulo Funcional** | HubLean → Planta Interna (PIN) → `COTIZACIÓN SISEGO / PIN` → Modal `DATA COTIZACIÓN` |
| **Naturaleza Operativa** | Ventana modal informativa **estrictamente de solo lectura** |
| **Actores Autorizados** | Gestor de Integratel (TDP) (`DESPLIEGUE_REDES_GESTOR`, `DESPLIEGUE_REDES_JEFE`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) y Empresa Colaboradora (EECC) (`TERRITORIO_INGENIERIA_CONTRATAS`) |
| **Scopes OAuth2** | `fija:pin_sisego:read` (TDP) / `fija:eecc_pin_sisego:read` (EECC) |

### Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) o usuario de Empresa Colaboradora (EECC) autorizado en la Bandeja Cotización PIN - SISEGO,
* **Quiero:** Accionar el botón único de la columna `ACCIÓN` (`btnVerDataCotizacion`) sobre cualquier solicitud listada para desplegar la ventana modal de solo lectura `"DATA COTIZACIÓN"` con los **14 parámetros técnicos** remitidos desde Web Smart (`ACCESO CLIENTE`, `TENDIDO EXTERNO`, `DEPARTAMENTO`, `DISTRITO`, `INTERIOR`, `LONGITUD`, `NRO PISOS`, `TIPO CLIENTE`, `PROVINCIA`, `PISO`, `LATITUD`, `NOMBRE ESTUDIO`, `DESCRIPCIÓN` y `DIRECCIÓN`),
* **Para:** Auditar de forma clara, íntegra y en codificación UTF-8 limpia las condiciones técnicas de acometida, ubicación geográfica, coordenadas, estructura del predio y detalle técnico de requerimientos de equipos, gabinetes, puertos, espacio o fibra enviados desde Web Smart, sin salir de la bandeja ni perder los filtros activos.

---

## Sección 2: Reglas de Negocio Oficiales (SSOT)

| Código Regla | Categoría | Condición Lógica y Validación Algorítmica | Mensaje Asociado |
| :--- | :---: | :--- | :--- |
| `RN-GLO-001` | Integridad / Bloqueante | **Inmutabilidad de Datos de Origen:** Los 14 campos exhibidos en `mdlDataCotizacion` son estrictamente inmutables y de solo lectura; el usuario no puede editar ni sobrescribir la trama de Web Smart. | N/A |
| `RN-GLO-002` | Seguridad / Bloqueante | **Acceso Dual Controlado:** La consulta del detalle técnico requiere sesión JWT activa y scope `fija:pin_sisego:read` o `fija:eecc_pin_sisego:read`. | `MSG-FIJ-9210` / `MSG-FIJ-9211` |
| `RN-FIJ-001` | Negocio | **Disponibilidad Independiente de ItemPlan:** El detalle se resuelve por `CODIGO` (`CL-XXXXXX`), por lo que está disponible tanto en `PDT COTIZACIÓN` (sin `ITEMPLAN`) como en `PDT APROBACION`, `APROBADO` y `RECHAZADO`. | `MSG-FIJ-9213` |
| `RN-FIJ-013` | Integración | **Fidelidad de 14 Campos Web Smart y UTF-8:** Expone los 14 atributos exactos de la trama de origen, representa valores vacíos con `-` y garantiza decodificación UTF-8 estricta (corrigiendo mojibake legacy en tildes y ñ). | `MSG-FIJ-9213` |
| `RN-FIJ-017` | Seguridad / ABAC | **Prevención IDOR por Empresa Colaboradora:** Si `custom:tipo_actor == "EECC"`, el backend verifica que la solicitud pertenezca a `custom:eecc_id` antes de retornar el detalle técnico del cliente. | `MSG-FIJ-9211` |

### Mensajería Oficial Vinculada
* `MSG-FIJ-9210` [Seguridad]: `"Su sesión ha caducado. Ingrese nuevamente para consultar la bandeja."`
* `MSG-FIJ-9211` [Seguridad]: `"Acceso denegado: No cuenta con el permiso para consultar la Bandeja Cotización PIN - SISEGO."`
* `MSG-FIJ-9213` [Advertencia]: `"No fue posible cargar la información técnica de la cotización. Intente nuevamente."`

---

## Sección 3: Especificación Técnica (Cloud Target AWS)

### 3.1 Seguridad, Roles y Scopes OAuth2 / ABAC
* **Scopes OAuth2:** `fija:pin_sisego:read` (TDP) | `fija:eecc_pin_sisego:read` (EECC).
* **Validación Anti-IDOR (ABAC):** El endpoint valida la coincidencia de `cotizacion.id_empresa_colab == jwt.custom:eecc_id` cuando el actor es EECC; ante discrepancia retorna HTTP `403 Forbidden` (`MSG-FIJ-9211`) sin filtrar existencia del registro.

### 3.2 Endpoint REST OpenAPI 3.0
* `GET /api/v1/fija/planta-interna/cotizaciones-sisego/{codigo}/data-cotizacion`
  * **Path Param:** `codigo` (patrón `^CL-[0-9]{6}$`, ej. `CL-341582`).
  * **Response `200 OK`:** `DataCotizacionPinResponse` (14 atributos `camelCase` en UTF-8).

### 3.3 Persistencia e Integraciones
* **Tablas PostgreSQL Aurora (Lectura):** `fija.cotizacion_pin_sisego` y `fija.cotizacion_pin_sisego_detalle` (clave única `codigo_cl`, `@Transactional(readOnly = true)` en réplica Reader).
* **Eventos Kafka (AWS MSK):** Operación 100% de solo lectura; **no publica eventos de mutación**.

---

## Sección 4: Criterios de Aceptación BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-296 @smoke @happy_path
Característica: Visualización de Parámetros Técnicos de Trama Web Smart en Modal DATA COTIZACIÓN

  @smoke @happy_path
  Escenario: Visualización exitosa de los 14 parámetros técnicos de Web Smart en modal DATA COTIZACIÓN
    Dado que un usuario autorizado visualiza el registro "CL-341582" en la Bandeja Cotización PIN - SISEGO
    Cuando acciona el botón "btnVerDataCotizacion" de la columna "ACCIÓN"
    Entonces el sistema despliega la ventana modal de solo lectura "DATA COTIZACIÓN" ("mdlDataCotizacion")
    Y muestra los 14 parámetros técnicos: "ACCESO CLIENTE", "TENDIDO EXTERNO", "DEPARTAMENTO", "DISTRITO", "INTERIOR", "LONGITUD", "NRO PISOS", "TIPO CLIENTE", "PROVINCIA", "PISO", "LATITUD", "NOMBRE ESTUDIO", "DESCRIPCIÓN" y "DIRECCIÓN"
    Y muestra "-" en campos opcionales vacíos y caracteres acentuados correctamente codificados en UTF-8
    Y no habilita controles de edición ni guardado.

  @negative @validation
  Escenario: Manejo de falla temporal al recuperar los parámetros técnicos
    Dado que ocurre un error temporal en el backend al consultar el detalle de "CL-341582"
    Cuando el usuario pulsa "btnVerDataCotizacion"
    Entonces el sistema muestra la notificación "MSG-FIJ-9213"
    Y mantiene intacta la grilla principal subyacente.

  @negative @business_rule
  Escenario: Bloqueo anti-IDOR cuando una EECC solicita el detalle técnico de otra contrata
    Dado que un usuario de la EECC "COBRA" solicita el endpoint de detalle para "CL-169491" asignado a otra empresa colaboradora
    Cuando el backend verifica el claim ABAC "custom:eecc_id"
    Entonces rechaza la petición con HTTP 403 Forbidden y código "MSG-FIJ-9211".

  @alternative @cancel
  Escenario: Cierre del modal preservando filtros y paginación activa
    Dado que el usuario tiene abierto "mdlDataCotizacion"
    Cuando pulsa "btnCerrarModal", hace clic en el backdrop o presiona la tecla ESC
    Entonces cierra el modal sin realizar mutaciones y retorna a la grilla preservando filtros y página activa.
```

---

## Sección 5: Requisitos No Funcionales y Criterios DoR / DoD

### 5.1 Requisitos No Funcionales (NFRs)
* **Rendimiento:** Latencia p95 $\le$ `150 ms` mediante búsqueda directa por índice único `codigo_cl`.
* **Codificación e Integridad Textual:** Garantía UTF-8 punta a punta (PostgreSQL `UTF8` → Jackson `UTF-8` → Angular) eliminando definitivamente defectos de mojibake observados en legacy (`Calle Ã lvarez Thomas 213`).
* **Accesibilidad UX (WCAG 2.1 AA):** Foco atrapado dentro del modal (`MatDialog`), cierre por teclado (`ESC`) y botón explícito accesible `btnCerrarModal`.

### 5.2 Criterios DoR y DoD
* **DoR (Cumplido):** Flujo origen [`cotizacion_pin_sisego.md`](../../02_contexto/flujos/fija/despliegue_fija/planta_interna/cotizacion_pin_sisego.md) aprobado, evidencia [Data Cotización.png](assets/Data%20Cotización.png) auditada con sus 14 campos reales y prerrequisito `HU-FIJ-295` especificado.
* **DoD:** Implementación del modal Angular 18+ y endpoint Spring Boot 3 con pruebas unitarias e integración $\ge$ 80%, pruebas anti-IDOR para EECC y validación UTF-8 en caracteres acentuados.
